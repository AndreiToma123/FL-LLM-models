"""Rebuild every saved judge answer per bug, using the repo's own judge code and the judge cache.

For each run and each bug with a tied top group: the group (shortlist, source order), the answer for every
pair in both orders, the log-prob expected score of every member when it is in the cache, the S6 key,
the truth, the class-agreement flag and the official Copeland scores (for checking).
Writes reports/adaptive/pairs_<role>_<ds>.json
"""
from pathlib import Path as _P
REPO = str(_P(__file__).resolve().parents[2])

import csv
import json
import os
import sys
import threading
from itertools import permutations

sys.path.insert(0, REPO)
from fl_tools.selection import evidence as ev  # noqa: E402
from fl_tools.selection import judges, prompts  # noqa: E402
from fl_tools.selection.llm import JudgeClient  # noqa: E402

D = REPO + "/"
OUT = REPO + "/reports/adaptive/"
DS = {"d1": ("qwen25coder-d4j14-r1", "d4j1.4.0",
             ["runall-qwen25coder-csc-r1", "runall-qwen25coder-ca3-csc-r1", "runall-qwen25coder-ca3g-csc-r1"]),
      "d2": ("qwen25coder-d4j2new-r1", "d4j2.0.0",
             ["runall-qwen25coder-d4j2new-csc-r1", "runall-qwen25coder-ca3-d4j2new-csc-r1",
              "runall-qwen25coder-ca3g-d4j2new-csc-r1"])}
ROLES = ["plain", "always", "gated"]


class CacheOnly(JudgeClient):
    def __init__(self, model, cache):
        self.model, self._cache, self._lock = model, {}, threading.Lock()
        for line in open(cache, encoding="utf-8"):
            d = json.loads(line)
            self._cache[d["key"]] = d["response"]
        self.miss = 0

    def chat(self, messages, max_tokens=4, temperature=0.0, seed=0, logprobs=False, top_logprobs=0, tools=None):
        payload = {"model": self.model, "messages": messages, "max_tokens": max_tokens,
                   "temperature": temperature, "seed": seed}
        if logprobs:
            payload["logprobs"], payload["top_logprobs"] = True, top_logprobs
        r = self._cache.get(self._key(payload))
        if r is None:
            self.miss += 1
            return {"text": "", "top_logprobs": [], "prompt_tokens": 0, "completion_tokens": 0, "cached": True,
                    "missing": True}
        return dict(r, cached=True)


def main(ds):
    arch, pre, runs = DS[ds]
    os.makedirs(OUT, exist_ok=True)
    ctx_cache = {}
    for role, run in zip(ROLES, runs):
        client = CacheOnly("qwen25coder", f"{D}{arch}/judge-cache/{run}.jsonl")
        sel = judges.REGISTRY["S8a+S2"]
        sel.configure(client)
        ties = json.load(open(f"{D}{arch}/results/{run}/ties.json"))["per_bug"]
        out, miss_pairs, miss_lp, bad_cop = {}, 0, 0, 0
        for t in ties:
            bug = t["bug"]
            bdir = f"{D}{arch}/judge-vllm/{run}-sel-S8a+S2/bugs/{pre}-{bug}"
            if not os.path.exists(bdir + "/result.json"):
                continue
            res = json.load(open(bdir + "/result.json"))
            ca = res.get("class_augment")
            rec = {"class_augment": ca}
            s = res.get("selection") or {}
            short = s.get("shortlist") or []
            if len(short) >= 2:
                gt = json.load(open(f"{D}{arch}/judge-vllm/{runs[0]}-sel-S8a+S2/bugs/{pre}-{bug}/ground_truth.json"))
                if bug not in ctx_cache:
                    p = f"{D}reports/_failure_context/{pre}-{bug}.json"
                    ctx_cache[bug] = json.load(open(p)) if os.path.exists(p) else None
                ctx = ctx_cache[bug]
                byname = {m["method_name"]: m for m in res["buggy_methods"]}
                sub = [byname[n] for n in short]
                failure = ev.failure_block(ctx, prompts.failure_text(sub))
                ans = {}
                for i, j in permutations(range(len(sub)), 2):
                    m0 = client.miss
                    r = client.chat(prompts.pairwise(failure, sub[i], sub[j], sel._ev(ctx, sub[i]), sel._ev(ctx, sub[j])),
                                    max_tokens=2, seed=0)
                    if client.miss > m0:
                        miss_pairs += 1
                        ans[f"{i}|{j}"] = "missing"
                        continue
                    c = prompts.parse_choice(r["text"])
                    ans[f"{i}|{j}"] = {"A": i, "B": j}.get(c)
                lp = {}
                for i, c in enumerate(sub):
                    m0 = client.miss
                    try:
                        v = sel._expected(failure, c, 0, {}, ctx)
                    except Exception:
                        v = None
                    if client.miss > m0:
                        v = None
                        miss_lp += 1
                    lp[i] = v
                # check against the official Copeland scores
                cop = {i: 0 for i in range(len(sub))}
                for i in range(len(sub)):
                    for j in range(i + 1, len(sub)):
                        w1, w2 = ans.get(f"{i}|{j}"), ans.get(f"{j}|{i}")
                        if isinstance(w1, int) and w1 == w2:
                            cop[w1] += 1
                            cop[j if w1 == i else i] -= 1
                official = s.get("copeland") or {}
                if any(official.get(short[i]) != cop[i] for i in range(len(sub))):
                    bad_cop += 1
                rec.update(group=short, ans=ans, lp=lp, truth=gt.get("buggy_methods") or [],
                           s6=[list(ev.stack_key(ctx, n)) for n in short],
                           official_top=res["buggy_methods"][0]["method_name"],
                           official_calls=(s.get("calls", 0) or 0) + (s.get("cached_calls", 0) or 0))
            out[bug] = rec
        json.dump(out, open(f"{OUT}pairs_{role}_{ds}.json", "w"))
        judged = sum(1 for r in out.values() if "group" in r)
        print(f"{ds} {role}: bugs {len(out)}, judged {judged}, missing pair answers {miss_pairs}, "
              f"missing log-prob (only asked when needed) {miss_lp}, Copeland mismatches {bad_cop}")


if __name__ == "__main__":
    main(sys.argv[1])
