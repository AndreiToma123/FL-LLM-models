# Signal summary (d2, 444 bugs)

Share of bugs in each group. fix = wrong before, right after; break = right before, wrong after. 'widen' compares SoapFL with always-widening, 'widen after judge' compares both with the judge on. judge_calls = calls of rule R0 (all pairs, both orders).

## Does SoapFL's class agree with the free class ranking? (`class_agree`)

| class_agree | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| False | 232 | 13% | 6% | 1% | 8% | 3% | 11% | 6% | 8.2 |
| True | 196 | 38% | 14% | 3% | 6% | 5% | 6% | 7% | 5.4 |
|  | 16 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 2.6 |

## How many methods share the top SoapFL score? (`tied_group`)

| tied_group | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| 0 (no output) | 32 | 0% | 0% | 0% | 9% | 0% | 12% | 0% | 0.0 |
| 1 | 167 | 38% | 0% | 0% | 7% | 4% | 7% | 4% | 0.0 |
| 2 | 113 | 22% | 16% | 4% | 9% | 3% | 14% | 11% | 3.2 |
| 3-4 | 85 | 14% | 20% | 5% | 5% | 8% | 2% | 8% | 9.5 |
| 5+ | 47 | 6% | 15% | 0% | 4% | 0% | 6% | 9% | 39.2 |

## Share of judged pairs where both question orders agree (`order_agree`)

| order_agree | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| 0 (all pairs drawn) | 97 | 14% | 13% | 3% | 5% | 4% | 9% | 11% | 6.7 |
| up to 1/2 | 48 | 12% | 19% | 2% | 6% | 2% | 2% | 8% | 25.3 |
| 1/2 to <1 | 50 | 12% | 16% | 2% | 6% | 6% | 8% | 6% | 20.4 |
| all pairs agree | 50 | 28% | 24% | 6% | 10% | 4% | 14% | 10% | 2.5 |
|  | 199 | 32% | 0% | 0% | 7% | 4% | 8% | 3% | 0.0 |

## Is any tied method on a failing test's stack trace? (`top_in_stack`)

| top_in_stack | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| False | 169 | 10% | 17% | 2% | 7% | 4% | 10% | 10% | 14.1 |
|  | 199 | 32% | 0% | 0% | 7% | 4% | 8% | 3% | 0.0 |
| True | 76 | 30% | 17% | 5% | 5% | 5% | 5% | 8% | 8.3 |

## Does the free stack/coverage key (S6) separate the tied methods? (`s6_separates`)

| s6_separates | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| False | 154 | 11% | 16% | 3% | 6% | 4% | 8% | 10% | 11.7 |
|  | 199 | 32% | 0% | 0% | 7% | 4% | 8% | 3% | 0.0 |
| True | 91 | 25% | 19% | 4% | 8% | 4% | 9% | 9% | 13.3 |
