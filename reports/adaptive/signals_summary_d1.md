# Signal summary (d1, 388 bugs)

Share of bugs in each group. fix = wrong before, right after; break = right before, wrong after. 'widen' compares SoapFL with always-widening, 'widen after judge' compares both with the judge on. judge_calls = calls of rule R0 (all pairs, both orders).

## Does SoapFL's class agree with the free class ranking? (`class_agree`)

| class_agree | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| False | 121 | 21% | 8% | 2% | 7% | 3% | 17% | 6% | 9.8 |
| True | 240 | 41% | 13% | 3% | 5% | 3% | 6% | 6% | 7.1 |
|  | 27 | 0% | 4% | 0% | 0% | 0% | 0% | 4% | 2.5 |

## How many methods share the top SoapFL score? (`tied_group`)

| tied_group | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| 0 (no output) | 37 | 0% | 0% | 0% | 8% | 0% | 14% | 0% | 0.0 |
| 1 | 122 | 55% | 0% | 0% | 2% | 4% | 11% | 3% | 0.0 |
| 2 | 101 | 36% | 13% | 6% | 8% | 6% | 9% | 4% | 3.1 |
| 3-4 | 80 | 18% | 28% | 2% | 6% | 0% | 8% | 12% | 9.7 |
| 5+ | 48 | 15% | 17% | 4% | 4% | 2% | 4% | 8% | 38.7 |

## Share of judged pairs where both question orders agree (`order_agree`)

| order_agree | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| 0 (all pairs drawn) | 92 | 29% | 10% | 7% | 9% | 4% | 9% | 9% | 8.4 |
| up to 1/2 | 57 | 11% | 25% | 4% | 9% | 0% | 4% | 9% | 25.0 |
| 1/2 to <1 | 33 | 27% | 24% | 3% | 0% | 3% | 6% | 12% | 19.4 |
| all pairs agree | 47 | 32% | 26% | 2% | 4% | 4% | 11% | 2% | 2.3 |
|  | 159 | 42% | 0% | 0% | 4% | 3% | 11% | 3% | 0.0 |

## Is any tied method on a failing test's stack trace? (`top_in_stack`)

| top_in_stack | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| False | 173 | 25% | 17% | 5% | 8% | 3% | 9% | 8% | 13.7 |
|  | 159 | 42% | 0% | 0% | 4% | 3% | 11% | 3% | 0.0 |
| True | 56 | 25% | 23% | 4% | 4% | 2% | 4% | 7% | 10.5 |

## Does the free stack/coverage key (S6) separate the tied methods? (`s6_separates`)

| s6_separates | bugs | soapfl_right | judge_fix | judge_break | widen_fix | widen_break | widen_after_judge_fix | widen_after_judge_break | judge_calls |
|---|---|---|---|---|---|---|---|---|---|
| False | 145 | 22% | 17% | 4% | 8% | 3% | 9% | 7% | 12.2 |
|  | 159 | 42% | 0% | 0% | 4% | 3% | 11% | 3% | 0.0 |
| True | 84 | 30% | 23% | 5% | 4% | 2% | 5% | 10% | 14.1 |
