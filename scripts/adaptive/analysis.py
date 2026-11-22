"""Steps 1-3 on the rebuilt judge answers (no model calls).

python3 analysis.py d1 signals|replay|compare [policies.txt]
"""
from pathlib import Path as _P
REPO = str(_P(__file__).resolve().parents[2])

import csv
import itertools
import json
import math
import os
import random
import sys

import numpy as np
import pandas as pd

D = REPO + "/"
OUT = REPO + "/reports/adaptive/"
DS = {"d1": ("qwen25coder-d4j14-r1",
             ["runall-qwen25coder-csc-r1", "runall-qwen25coder-ca3-csc-r1", "runall-qwen25coder-ca3g-csc-r1"]),
      "d2": ("qwen25coder-d4j2new-r1",
             ["runall-qwen25coder-d4j2new-csc-r1", "runall-qwen25coder-ca3-d4j2new-csc-r1",
              "runall-qwen25coder-ca3g-d4j2new-csc-r1"])}
ROLES = ["plain", "always", "gated"]
OFFICIAL = {"d1": dict(plain=124, plain_j=157, always=133, always_j=170, gated=132, gated_j=160),
            "d2": dict(plain=104, plain_j=138, always=117, always_j=145, gated=111, gated_j=143)}


# ------------------------------------------------------------------ loading
def load(ds):
    arch, runs = DS[ds]
    data = {}
    for role, run in zip(ROLES, runs):
        rows = {f"{r['project']}-{r['bug_id']}": r for r in csv.DictReader(open(f"{D}{arch}/results/{run}/per_bug.csv"))}
        pairs = json.load(open(f"{OUT}pairs_{role}_{ds}.json"))
        data[role] = (rows, pairs)
    return data


class Asker:
    """Gives saved answers; every answer used counts as one model call."""

    def __init__(self, rec):
        self.ans, self.lpv = rec["ans"], rec["lp"]
        self.pair_calls = self.lp_calls = self.lp_missing = 0
        self._lp_seen = {}

    def ask(self, i, j):           # i shown first
        self.pair_calls += 1
        w = self.ans[f"{i}|{j}"]
        return w if isinstance(w, int) else None

    def match(self, i, j):
        a, b = self.ask(i, j), self.ask(j, i)
        return a if (a is not None and a == b) else None

    def lp(self, i):
        if i not in self._lp_seen:
            v = self.lpv.get(str(i))
            self._lp_seen[i] = v
            if v is None:
                self.lp_missing += 1
            else:
                self.lp_calls += 1
        return self._lp_seen[i]

    @property
    def calls(self):
        return self.pair_calls + self.lp_calls


def top_of(members, score, asker, use_lp=True):
    best = max(score[m] for m in members)
    top = [m for m in members if score[m] == best]
    if len(top) > 1 and use_lp:
        top.sort(key=lambda m: (-(asker.lp(m) if asker.lp(m) is not None else 0.0), m))
    return top[0]


def r_all(order, a, **_):
    score = {m: 0 for m in order}
    for i, j in itertools.combinations(order, 2):
        w = a.match(i, j)
        if w is not None:
            score[w] += 1
            score[j if w == i else i] -= 1
    return top_of(order, score, a)


def r_stop(order, a, margin=None, **_):
    score = {m: 0 for m in order}
    left = {m: len(order) - 1 for m in order}
    for i, j in itertools.combinations(order, 2):
        w = a.match(i, j)
        left[i] -= 1
        left[j] -= 1
        if w is not None:
            score[w] += 1
            score[j if w == i else i] -= 1
        lead = max(order, key=lambda m: (score[m], -order.index(m)))
        others = [m for m in order if m != lead]
        if margin is None:
            if all(score[m] + left[m] < score[lead] - left[lead] for m in others):
                return lead
        elif all(score[lead] - score[m] >= margin for m in others):
            return lead
    return top_of(order, score, a)


def r_one(order, a, seed=0, key="", **_):
    rng = random.Random(f"{seed}-{key}")
    score = {m: 0 for m in order}
    for i, j in itertools.combinations(order, 2):
        f, s = (i, j) if rng.random() < 0.5 else (j, i)
        w = a.ask(f, s)
        if w is not None:
            score[w] += 1
            score[j if w == i else i] -= 1
    return top_of(order, score, a)


def r_knock(order, a, **_):
    alive, seedpos = list(order), {m: k for k, m in enumerate(order)}
    while len(alive) > 1:
        nxt = []
        for k in range(0, len(alive) - 1, 2):
            i, j = alive[k], alive[k + 1]
            w = a.match(i, j)
            if w is None:
                li, lj = a.lp(i), a.lp(j)
                if li is not None and lj is not None and li != lj:
                    w = i if li > lj else j
                else:
                    w = i if seedpos[i] < seedpos[j] else j
            nxt.append(w)
        if len(alive) % 2:
            nxt.append(alive[-1])
        alive = nxt
    return alive[0]


def r_top(order, a, k=3, **_):
    return r_all(order[:k], a)


def s6_order(rec):
    n = len(rec["group"])
    return sorted(range(n), key=lambda i: tuple(-x for x in rec["s6"][i]) + (i,))


RULES = {
    "R0_all_pairs": (r_all, {}, "soapfl"),
    "R1_early_stop": (r_stop, {}, "soapfl"),
    "R1m2_margin2": (r_stop, {"margin": 2}, "soapfl"),
    "R2_one_order": (r_one, {}, "soapfl"),
    "R3_knockout_s6": (r_knock, {}, "s6"),
    "R3_knockout_soapfl": (r_knock, {}, "soapfl"),
    "R4_top3_s6": (r_top, {"k": 3}, "s6"),
    "R4_top2_s6": (r_top, {"k": 2}, "s6"),
    "S6_only": (None, {}, "s6"),
}


def apply(rec, rule, seed=0, key=""):
    fn, kw, seedby = RULES[rule]
    order = s6_order(rec) if seedby == "s6" else list(range(len(rec["group"])))
    a = Asker(rec)
    top = order[0] if fn is None else fn(order, a, seed=seed, key=key, **kw)
    return rec["group"][top] in set(rec["truth"]), a.calls, a.lp_missing


def bug_list(ds, data):
    return sorted(data["plain"][0])


def src_right(rows, bug):
    return (rows.get(bug) or {}).get("method_rank") == "1"


def fe_calls(rows, bug):
    try:
        return float((rows.get(bug) or {}).get("llm_calls") or 0)
    except ValueError:
        return 0.0


# ------------------------------------------------------------------ step 1
TIES, NCAND = {}, {}


def signals(ds):
    data = load(ds)
    arch, runs = DS[ds]
    pb = json.load(open(f"{D}{arch}/results/{runs[0]}/ties.json"))["per_bug"]
    TIES[ds] = {b["bug"]: b.get("top_group_size") or 0 for b in pb}
    NCAND[ds] = {b["bug"]: b.get("n_scored") or 0 for b in pb}
    bugs = bug_list(ds, data)
    out = []
    for bug in bugs:
        row = {"bug": bug, "project": bug.split("-")[0]}
        for role in ROLES:
            rows, pairs = data[role]
            rec = pairs.get(bug)
            right = src_right(rows, bug)
            if rec and "group" in rec:
                jr, jc, _ = apply(rec, "R0_all_pairs")
                ocalls = rec["official_calls"]
                otop = rec["official_top"] in set(rec["truth"])
            else:
                jr, jc, ocalls, otop = right, 0, 0, right
            row[f"{role}_right"] = right
            row[f"{role}_judge_right"] = jr
            row[f"{role}_official_judge_right"] = otop
            row[f"{role}_frontend_calls"] = fe_calls(rows, bug)
            row[f"{role}_judge_calls_r0"] = jc
            row[f"{role}_judge_calls_official"] = ocalls
        rows, pairs = data["plain"]
        rec = pairs.get(bug) or {}
        g = rec.get("group") or []
        tg = TIES[ds].get(bug)
        row["has_output"] = tg is not None
        row["n_tied_top"] = len(g) if g else (tg if tg else 0)
        row["n_candidates"] = NCAND[ds].get(bug, 0)
        if g:
            n = len(g)
            agree = sum(1 for i, j in itertools.combinations(range(n), 2)
                        if isinstance(rec["ans"][f"{i}|{j}"], int) and rec["ans"][f"{i}|{j}"] == rec["ans"][f"{j}|{i}"])
            row["order_agree_share"] = agree / (n * (n - 1) / 2)
            row["in_tie"] = bool(set(g) & set(rec["truth"]))
            row["top_in_stack"] = any(s[0] == 1 for s in rec["s6"])
            row["s6_separates"] = len({tuple(s) for s in rec["s6"]}) > 1
        else:
            row["order_agree_share"] = None
            row["in_tie"] = None
            row["top_in_stack"] = None
            row["s6_separates"] = None
        ca = (data["always"][1].get(bug) or {}).get("class_augment")
        row["class_agree"] = (all(s.get("agree") for s in ca) if isinstance(ca, list) and ca else
                              (ca.get("agree") if isinstance(ca, dict) else None))
        cg = (data["gated"][1].get(bug) or {}).get("class_augment")
        row["gated_escalated"] = (any(s.get("added") for s in cg) if isinstance(cg, list) else None)
        out.append(row)
    df = pd.DataFrame(out)
    df["judge_fix"] = ~df.plain_right & df.plain_judge_right
    df["judge_break"] = df.plain_right & ~df.plain_judge_right
    df["widen_fix"] = ~df.plain_right & df.always_right
    df["widen_break"] = df.plain_right & ~df.always_right
    df["widenj_fix"] = ~df.plain_judge_right & df.always_judge_right
    df["widenj_break"] = df.plain_judge_right & ~df.always_judge_right
    df.to_csv(f"{OUT}signals_{ds}.csv", index=False)
    # checks
    o = OFFICIAL[ds]
    got = {"plain": df.plain_right.sum(), "plain_j": df.plain_judge_right.sum(), "always": df.always_right.sum(),
           "always_j": df.always_judge_right.sum(), "gated": df.gated_right.sum(), "gated_j": df.gated_judge_right.sum()}
    lines = [f"# Checks ({ds}, {len(df)} bugs)", "", "| pipeline | Top-1 rebuilt here | official | match |", "|---|---:|---:|---|"]
    for k, v in got.items():
        lines.append(f"| {k} | {int(v)} | {o[k]} | {'yes' if int(v) == o[k] else 'NO'} |")
    for role in ROLES:
        same = (df[f"{role}_judge_right"] == df[f"{role}_official_judge_right"]).mean()
        lines.append(f"\n{role}: rule R0 gives the same right/wrong result as the saved judge on {same:.1%} of bugs; "
                     f"judge calls per bug: R0 {df[f'{role}_judge_calls_r0'].mean():.2f}, saved run "
                     f"{df[f'{role}_judge_calls_official'].mean():.2f}.")
    txt = "\n".join(lines) + "\n"
    open(f"{OUT}checks_{ds}.md", "w").write(txt)
    print(txt)
    return df


def group_table(df, col, labels=None):
    t = df.groupby(col, observed=True, dropna=False).agg(
        bugs=("bug", "count"), soapfl_right=("plain_right", "mean"), judge_fix=("judge_fix", "mean"),
        judge_break=("judge_break", "mean"), widen_fix=("widen_fix", "mean"), widen_break=("widen_break", "mean"),
        widen_after_judge_fix=("widenj_fix", "mean"), widen_after_judge_break=("widenj_break", "mean"),
        judge_calls=("plain_judge_calls_r0", "mean"))
    for c in t.columns:
        if c not in ("bugs", "judge_calls"):
            t[c] = (100 * t[c]).round(0).astype(int).astype(str) + "%"
    t["judge_calls"] = t.judge_calls.round(1)
    return t.reset_index()


def md(t):
    cols = [str(c) for c in t.columns]
    s = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in t.iterrows():
        s.append("| " + " | ".join("" if (isinstance(v, float) and v != v) else str(v) for v in r.tolist()) + " |")
    return "\n".join(s)


def summary(ds, df):
    d = df.copy()
    d["tied_group"] = pd.cut(d.n_tied_top, [-1, 0, 1, 2, 4, 1000], labels=["0 (no output)", "1", "2", "3-4", "5+"])
    d["order_agree"] = pd.cut(d.order_agree_share.astype(float), [-0.01, 0.0, 0.5, 0.999, 1.0],
                              labels=["0 (all pairs drawn)", "up to 1/2", "1/2 to <1", "all pairs agree"])
    parts = [f"# Signal summary ({ds}, {len(d)} bugs)",
             "Share of bugs in each group. fix = wrong before, right after; break = right before, wrong after. "
             "'widen' compares SoapFL with always-widening, 'widen after judge' compares both with the judge on. "
             "judge_calls = calls of rule R0 (all pairs, both orders)."]
    for col, title in [("class_agree", "Does SoapFL's class agree with the free class ranking?"),
                       ("tied_group", "How many methods share the top SoapFL score?"),
                       ("order_agree", "Share of judged pairs where both question orders agree"),
                       ("top_in_stack", "Is any tied method on a failing test's stack trace?"),
                       ("s6_separates", "Does the free stack/coverage key (S6) separate the tied methods?")]:
        parts.append(f"## {title} (`{col}`)\n\n" + md(group_table(d, col)))
    open(f"{OUT}signals_summary_{ds}.md", "w").write("\n\n".join(parts) + "\n")


# ------------------------------------------------------------------ step 2
def replay(ds, seeds=20):
    data = load(ds)
    bugs = bug_list(ds, data)
    rows_out = []
    for role in ("plain", "always"):
        rows, pairs = data[role]
        for rule in list(RULES) + ["none"]:
            for seed in (range(seeds) if rule == "R2_one_order" else [0]):
                for bug in bugs:
                    rec = pairs.get(bug)
                    if rule != "none" and rec and "group" in rec:
                        right, calls, lpm = apply(rec, rule, seed, bug)
                    else:
                        right, calls, lpm = src_right(rows, bug), 0, 0
                    rows_out.append((bug, role, rule, seed, right, calls, lpm, fe_calls(rows, bug)))
    df = pd.DataFrame(rows_out, columns=["bug", "run", "rule", "seed", "right", "judge_calls", "lp_missing", "frontend_calls"])
    df.to_csv(f"{OUT}replay_{ds}.csv", index=False)
    ps = df.groupby(["run", "rule", "seed"]).agg(top1=("right", "sum"), calls=("judge_calls", "mean"),
                                                lp_missing=("lp_missing", "sum")).reset_index()
    s = ps.groupby(["run", "rule"]).agg(top1=("top1", "mean"), top1_min=("top1", "min"), top1_max=("top1", "max"),
                                        judge_calls_per_bug=("calls", "mean"),
                                        unanswerable_logprob=("lp_missing", "mean")).reset_index()
    s["best_tradeoff"] = False
    for run, g in s.groupby("run"):
        for i, r in g.iterrows():
            beaten = ((g.top1 >= r.top1) & (g.judge_calls_per_bug <= r.judge_calls_per_bug)
                      & ((g.top1 > r.top1) | (g.judge_calls_per_bug < r.judge_calls_per_bug))).any()
            s.loc[i, "best_tradeoff"] = not beaten
    s = s.round({"top1": 1, "judge_calls_per_bug": 2, "unanswerable_logprob": 1})
    s = s.sort_values(["run", "judge_calls_per_bug"])
    txt = (f"# Replay of judge rules ({ds})\n\nTop-1 out of all bugs. R2 = mean of {seeds} random seeds (min-max). "
           "'none' = no judge. unanswerable_logprob = times a rule wanted a log-prob score that the saved run never "
           "asked for; the rule then falls back to the free order (a real run would ask the model).\n\n" + md(s) + "\n")
    open(f"{OUT}replay_summary_{ds}.md", "w").write(txt)
    plot(s, ds)
    print(txt)


def plot(s, ds):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    for ax, run in zip(axes, ["plain", "always"]):
        g = s[s.run == run]
        ax.scatter(g.judge_calls_per_bug, g.top1, color=["#c03030" if b else "#3060a0" for b in g.best_tradeoff])
        for _, r in g.iterrows():
            ax.annotate(r.rule, (r.judge_calls_per_bug, r.top1), fontsize=7, xytext=(3, 3), textcoords="offset points")
        ref = g[g.rule.isin(["none", "R0_all_pairs"])].sort_values("judge_calls_per_bug")
        ax.plot(ref.judge_calls_per_bug, ref.top1, "--", color="grey", lw=1)
        ax.set_title(f"{ds}: {'SoapFL' if run == 'plain' else 'always widening'} + judge rule (red = best trade-off)")
        ax.set_xlabel("judge calls per bug")
        ax.set_ylabel("Top-1 (bugs)")
        ax.grid(alpha=.3)
    fig.tight_layout()
    fig.savefig(f"{OUT}replay_{ds}.png", dpi=140)


# ------------------------------------------------------------------ step 3
def mask(sig, cond):
    if cond == "always":
        return pd.Series(True, index=sig.index)
    if cond == "never":
        return pd.Series(False, index=sig.index)
    return sig.eval(cond).fillna(False).astype(bool)


def evaluate(sig, rep, widen_if, rule, judge_if):
    w, j = mask(sig, widen_if), mask(sig, judge_if) & (rule != "none")
    r0 = rep[(rep.seed == 0)]
    look = {(b, ru, rl): (r, c, f) for b, ru, rl, r, c, f in r0[["bug", "run", "rule", "right", "judge_calls", "frontend_calls"]].itertuples(index=False)}
    res = []
    for k, bug in enumerate(sig.bug):
        role = "always" if w.iloc[k] else "plain"
        rl = rule if j.iloc[k] else "none"
        r, c, f = look[(bug, role, rl)]
        res.append((bug, bool(r), f + c, role == "always", c > 0))
    return pd.DataFrame(res, columns=["bug", "right", "cost", "widened", "judged"])


def gated(sig):
    return pd.DataFrame({"bug": sig.bug, "right": sig.gated_judge_right.astype(bool),
                         "cost": sig.gated_frontend_calls + sig.gated_judge_calls_r0,
                         "widened": sig.gated_escalated.fillna(False).astype(bool),
                         "judged": sig.gated_judge_calls_r0 > 0})


def random_budget(sig, rep, target, n=1000):
    r0 = rep[rep.seed == 0]
    base = {(b, ru): (r, f) for b, ru, r, f in r0[r0.rule == "none"][["bug", "run", "right", "frontend_calls"]].itertuples(index=False)}
    jud = {(b, ru): (r, c) for b, ru, r, c in r0[r0.rule == "R0_all_pairs"][["bug", "run", "right", "judge_calls"]].itertuples(index=False)}
    bugs = list(sig.bug)
    nw, budget = int(target.widened.sum()), target.cost.sum()
    tops = []
    for s in range(n):
        rng = random.Random(s)
        ws = set(rng.sample(bugs, nw))
        role = {b: "always" if b in ws else "plain" for b in bugs}
        right = {b: base[(b, role[b])][0] for b in bugs}
        spent = sum(base[(b, role[b])][1] for b in bugs)
        order = bugs[:]
        rng.shuffle(order)
        for b in order:
            r, c = jud[(b, role[b])]
            if c and spent + c <= budget:
                spent += c
                right[b] = r
        tops.append(sum(right.values()))
    return float(np.mean(tops)), float(np.percentile(tops, 2.5)), float(np.percentile(tops, 97.5))


def mcnemar(a, b):
    g, l = int((~a & b).sum()), int((a & ~b).sum())
    n = g + l
    if not n:
        return g, l, 1.0
    return g, l, min(1.0, 2 * sum(math.comb(n, i) for i in range(min(g, l) + 1)) / 2 ** n)


def boot(x, y, n=10000):
    d = np.asarray(x, float) - np.asarray(y, float)
    m = d[np.random.default_rng(0).integers(0, len(d), (n, len(d)))].mean(1)
    return d.mean(), np.percentile(m, 2.5), np.percentile(m, 97.5)


def holm(p):
    o = sorted(range(len(p)), key=lambda i: p[i])
    adj, run = [0.0] * len(p), 0.0
    for r, i in enumerate(o):
        run = max(run, min(1.0, (len(p) - r) * p[i]))
        adj[i] = run
    return adj


BASE = [("B1 SoapFL only", "never", "none", "never"),
        ("B2 SoapFL + judge", "never", "R0_all_pairs", "always"),
        ("B3 always widen + judge", "always", "R0_all_pairs", "always"),
        ("B4s gate simulated: widen if classes disagree + judge", "class_agree == False", "R0_all_pairs", "always")]


def compare(ds, policy_file):
    sig = pd.read_csv(f"{OUT}signals_{ds}.csv")
    rep = pd.read_csv(f"{OUT}replay_{ds}.csv")
    pols = []
    for line in open(policy_file):
        line = line.strip()
        if line and not line.startswith("#"):
            pols.append(tuple(p.strip() for p in line.split("|")))
    res = {n: evaluate(sig, rep, w, r, j) for n, w, r, j in BASE}
    res["B4 gated widen + judge"] = gated(sig)
    res["B5 SoapFL + S6 first, judge if S6 cannot separate"] = evaluate(sig, rep, "never", "R0_all_pairs", "s6_separates != True")
    tmp = evaluate(sig, rep, "never", "S6_only", "s6_separates == True")
    b5 = res["B5 SoapFL + S6 first, judge if S6 cannot separate"].copy()
    m = (sig.s6_separates == True).values  # noqa: E712
    b5.loc[m, "right"] = tmp.loc[m, "right"]
    res["B5 SoapFL + S6 first, judge if S6 cannot separate"] = b5
    for n, w, r, j in pols:
        res[n] = evaluate(sig, rep, w, r, j)
    main = pd.DataFrame([dict(policy=n, top1=int(r.right.sum()), calls_per_bug=round(r.cost.mean(), 1),
                              widened=f"{100 * r.widened.mean():.0f}%", judged=f"{100 * r.judged.mean():.0f}%")
                         for n, r in res.items()])
    rnd, tests = [], []
    for n, *_ in pols:
        r = res[n]
        mu, lo, hi = random_budget(sig, rep, r)
        rnd.append(dict(policy=n, top1=int(r.right.sum()), random_same_calls_mean=round(mu, 1),
                        random_95_range=f"{lo:.0f}-{hi:.0f}", above_random=bool(r.right.sum() > hi)))
        for b in ["B2 SoapFL + judge", "B3 always widen + judge", "B4 gated widen + judge",
                  "B4s gate simulated: widen if classes disagree + judge"]:
            g, l, p = mcnemar(res[b].right.values, r.right.values)
            dm, dlo, dhi = boot(r.cost, res[b].cost)
            tests.append(dict(policy=n, versus=b, gained=g, lost=l, p=p, calls_diff_per_bug=round(dm, 1),
                              calls_diff_95=f"{dlo:.1f} to {dhi:.1f}"))
    t = pd.DataFrame(tests)
    if len(t):
        t["p_holm"] = [round(x, 4) for x in holm(list(t.p))]
        t["p"] = t.p.round(4)
    txt = (f"# Fair comparison ({ds}, {len(sig)} bugs)\n\nCalls per bug = front-end calls + judge calls "
           "(judge calls counted as each rule uses them). Top-1 out of all bugs.\n\n## All policies\n\n" + md(main)
           + "\n\n## Adaptive policies against random spending of the same calls (1,000 draws)\n\n" + md(pd.DataFrame(rnd))
           + "\n\n## Paired tests: exact McNemar on Top-1, bootstrap on calls, Holm-adjusted p\n\n" + md(t) + "\n")
    open(f"{OUT}comparison_{ds}.md", "w").write(txt)
    print(txt)


if __name__ == "__main__":
    ds, step = sys.argv[1], sys.argv[2]
    if step == "signals":
        summary(ds, signals(ds))
    elif step == "replay":
        replay(ds)
    elif step == "compare":
        compare(ds, sys.argv[3])
