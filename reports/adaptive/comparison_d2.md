# Fair comparison (d2, 444 bugs)

Calls per bug = front-end calls + judge calls (judge calls counted as each rule uses them). Top-1 out of all bugs.

## All policies

| policy | top1 | calls_per_bug | widened | judged |
|---|---|---|---|---|
| B1 SoapFL only | 104 | 11.1 | 0% | 0% |
| B2 SoapFL + judge | 138 | 17.9 | 0% | 55% |
| B3 always widen + judge | 145 | 51.6 | 100% | 74% |
| B4s gate simulated: widen if classes disagree + judge | 148 | 42.1 | 52% | 68% |
| B4 gated widen + judge | 143 | 40.3 | 54% | 70% |
| B5 SoapFL + S6 first, judge if S6 cannot separate | 137 | 15.2 | 0% | 35% |
| A1 widen if classes disagree + exact early stop | 148 | 40.3 | 52% | 68% |
| A2 widen if classes disagree + top-3 focus (S6 order) | 145 | 31.1 | 52% | 68% |
| A3 always widen + stop at 2-win lead | 143 | 43.5 | 100% | 74% |
| A4 never widen + top-3 focus (S6 order) | 134 | 14.0 | 0% | 55% |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | 148 | 35.9 | 52% | 68% |
| A6 always widen + exact early stop | 145 | 48.9 | 100% | 74% |

## Adaptive policies against random spending of the same calls (1,000 draws)

| policy | top1 | random_same_calls_mean | random_95_range | above_random |
|---|---|---|---|---|
| A1 widen if classes disagree + exact early stop | 148 | 141.8 | 134-150 | False |
| A2 widen if classes disagree + top-3 focus (S6 order) | 145 | 131.8 | 121-143 | True |
| A3 always widen + stop at 2-win lead | 143 | 133.0 | 126-141 | True |
| A4 never widen + top-3 focus (S6 order) | 134 | 119.0 | 112-126 | True |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | 148 | 141.4 | 133-150 | False |
| A6 always widen + exact early stop | 145 | 141.2 | 135-146 | False |

## Paired tests: exact McNemar on Top-1, bootstrap on calls, Holm-adjusted p

| policy | versus | gained | lost | p | calls_diff_per_bug | calls_diff_95 | p_holm |
|---|---|---|---|---|---|---|---|
| A1 widen if classes disagree + exact early stop | B2 SoapFL + judge | 25 | 15 | 0.1539 | 22.5 | 19.0 to 26.2 | 1.0 |
| A1 widen if classes disagree + exact early stop | B3 always widen + judge | 14 | 11 | 0.69 | -11.2 | -13.2 to -9.3 | 1.0 |
| A1 widen if classes disagree + exact early stop | B4 gated widen + judge | 26 | 21 | 0.5601 | -0.0 | -2.4 to 2.5 | 1.0 |
| A1 widen if classes disagree + exact early stop | B4s gate simulated: widen if classes disagree + judge | 0 | 0 | 1.0 | -1.7 | -2.3 to -1.2 | 1.0 |
| A2 widen if classes disagree + top-3 focus (S6 order) | B2 SoapFL + judge | 23 | 16 | 0.3368 | 13.2 | 10.4 to 16.3 | 1.0 |
| A2 widen if classes disagree + top-3 focus (S6 order) | B3 always widen + judge | 20 | 20 | 1.0 | -20.5 | -22.7 to -18.3 | 1.0 |
| A2 widen if classes disagree + top-3 focus (S6 order) | B4 gated widen + judge | 25 | 23 | 0.8854 | -9.2 | -11.5 to -7.0 | 1.0 |
| A2 widen if classes disagree + top-3 focus (S6 order) | B4s gate simulated: widen if classes disagree + judge | 6 | 9 | 0.6072 | -11.0 | -12.7 to -9.3 | 1.0 |
| A3 always widen + stop at 2-win lead | B2 SoapFL + judge | 38 | 33 | 0.6353 | 25.6 | 22.3 to 29.0 | 1.0 |
| A3 always widen + stop at 2-win lead | B3 always widen + judge | 5 | 7 | 0.7744 | -8.1 | -9.5 to -6.7 | 1.0 |
| A3 always widen + stop at 2-win lead | B4 gated widen + judge | 28 | 28 | 1.0 | 3.1 | 0.6 to 5.8 | 1.0 |
| A3 always widen + stop at 2-win lead | B4s gate simulated: widen if classes disagree + judge | 15 | 20 | 0.4996 | 1.4 | -0.8 to 3.6 | 1.0 |
| A4 never widen + top-3 focus (S6 order) | B2 SoapFL + judge | 1 | 5 | 0.2188 | -3.8 | -4.9 to -2.8 | 1.0 |
| A4 never widen + top-3 focus (S6 order) | B3 always widen + judge | 28 | 39 | 0.2215 | -37.5 | -41.4 to -33.8 | 1.0 |
| A4 never widen + top-3 focus (S6 order) | B4 gated widen + judge | 21 | 30 | 0.2624 | -26.3 | -30.1 to -22.7 | 1.0 |
| A4 never widen + top-3 focus (S6 order) | B4s gate simulated: widen if classes disagree + judge | 14 | 28 | 0.0436 | -28.0 | -32.1 to -24.2 | 1.0 |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | B2 SoapFL + judge | 27 | 17 | 0.1742 | 18.1 | 14.8 to 21.6 | 1.0 |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | B3 always widen + judge | 18 | 15 | 0.7283 | -15.6 | -17.7 to -13.6 | 1.0 |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | B4 gated widen + judge | 27 | 22 | 0.5682 | -4.4 | -6.7 to -2.0 | 1.0 |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | B4s gate simulated: widen if classes disagree + judge | 4 | 4 | 1.0 | -6.1 | -7.5 to -4.9 | 1.0 |
| A6 always widen + exact early stop | B2 SoapFL + judge | 36 | 29 | 0.457 | 31.0 | 27.6 to 34.6 | 1.0 |
| A6 always widen + exact early stop | B3 always widen + judge | 0 | 0 | 1.0 | -2.7 | -3.4 to -2.1 | 1.0 |
| A6 always widen + exact early stop | B4 gated widen + judge | 28 | 26 | 0.8919 | 8.5 | 6.0 to 11.2 | 1.0 |
| A6 always widen + exact early stop | B4s gate simulated: widen if classes disagree + judge | 11 | 14 | 0.69 | 6.8 | 4.9 to 8.7 | 1.0 |
