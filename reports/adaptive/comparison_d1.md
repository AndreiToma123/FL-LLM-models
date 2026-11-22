# Fair comparison (d1, 388 bugs)

Calls per bug = front-end calls + judge calls (judge calls counted as each rule uses them). Top-1 out of all bugs.

## All policies

| policy | top1 | calls_per_bug | widened | judged |
|---|---|---|---|---|
| B1 SoapFL only | 124 | 10.7 | 0% | 0% |
| B2 SoapFL + judge | 157 | 18.4 | 0% | 59% |
| B3 always widen + judge | 170 | 46.2 | 100% | 69% |
| B4s gate simulated: widen if classes disagree + judge | 170 | 32.0 | 31% | 63% |
| B4 gated widen + judge | 160 | 29.9 | 29% | 64% |
| B5 SoapFL + S6 first, judge if S6 cannot separate | 156 | 15.3 | 0% | 37% |
| A1 widen if classes disagree + exact early stop | 170 | 30.6 | 31% | 63% |
| A2 widen if classes disagree + top-3 focus (S6 order) | 161 | 23.7 | 31% | 63% |
| A3 always widen + stop at 2-win lead | 165 | 39.4 | 100% | 69% |
| A4 never widen + top-3 focus (S6 order) | 156 | 14.0 | 0% | 59% |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | 170 | 27.6 | 31% | 63% |
| A6 always widen + exact early stop | 170 | 43.7 | 100% | 69% |

## Adaptive policies against random spending of the same calls (1,000 draws)

| policy | top1 | random_same_calls_mean | random_95_range | above_random |
|---|---|---|---|---|
| A1 widen if classes disagree + exact early stop | 170 | 161.1 | 154-168 | True |
| A2 widen if classes disagree + top-3 focus (S6 order) | 161 | 150.3 | 140-160 | True |
| A3 always widen + stop at 2-win lead | 165 | 154.8 | 147-163 | True |
| A4 never widen + top-3 focus (S6 order) | 156 | 138.3 | 131-145 | True |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | 170 | 160.8 | 154-168 | True |
| A6 always widen + exact early stop | 170 | 164.5 | 159-170 | False |

## Paired tests: exact McNemar on Top-1, bootstrap on calls, Holm-adjusted p

| policy | versus | gained | lost | p | calls_diff_per_bug | calls_diff_95 | p_holm |
|---|---|---|---|---|---|---|---|
| A1 widen if classes disagree + exact early stop | B2 SoapFL + judge | 20 | 7 | 0.0192 | 12.2 | 9.7 to 15.0 | 0.4598 |
| A1 widen if classes disagree + exact early stop | B3 always widen + judge | 15 | 15 | 1.0 | -15.7 | -18.2 to -13.2 | 1.0 |
| A1 widen if classes disagree + exact early stop | B4 gated widen + judge | 28 | 18 | 0.1839 | 0.7 | -1.7 to 3.1 | 1.0 |
| A1 widen if classes disagree + exact early stop | B4s gate simulated: widen if classes disagree + judge | 0 | 0 | 1.0 | -1.4 | -2.1 to -0.9 | 1.0 |
| A2 widen if classes disagree + top-3 focus (S6 order) | B2 SoapFL + judge | 20 | 16 | 0.6177 | 5.3 | 3.1 to 7.8 | 1.0 |
| A2 widen if classes disagree + top-3 focus (S6 order) | B3 always widen + judge | 18 | 27 | 0.2327 | -22.6 | -25.5 to -19.7 | 1.0 |
| A2 widen if classes disagree + top-3 focus (S6 order) | B4 gated widen + judge | 27 | 26 | 1.0 | -6.2 | -8.5 to -4.0 | 1.0 |
| A2 widen if classes disagree + top-3 focus (S6 order) | B4s gate simulated: widen if classes disagree + judge | 7 | 16 | 0.0931 | -8.3 | -10.0 to -6.8 | 1.0 |
| A3 always widen + stop at 2-win lead | B2 SoapFL + judge | 33 | 25 | 0.3581 | 21.0 | 18.4 to 23.8 | 1.0 |
| A3 always widen + stop at 2-win lead | B3 always widen + judge | 1 | 6 | 0.125 | -6.9 | -8.3 to -5.5 | 1.0 |
| A3 always widen + stop at 2-win lead | B4 gated widen + judge | 24 | 19 | 0.5424 | 9.5 | 6.6 to 12.3 | 1.0 |
| A3 always widen + stop at 2-win lead | B4s gate simulated: widen if classes disagree + judge | 13 | 18 | 0.4731 | 7.4 | 4.9 to 9.8 | 1.0 |
| A4 never widen + top-3 focus (S6 order) | B2 SoapFL + judge | 6 | 7 | 1.0 | -4.4 | -5.6 to -3.2 | 1.0 |
| A4 never widen + top-3 focus (S6 order) | B3 always widen + judge | 24 | 38 | 0.098 | -32.2 | -35.8 to -28.7 | 1.0 |
| A4 never widen + top-3 focus (S6 order) | B4 gated widen + judge | 29 | 33 | 0.7035 | -15.9 | -18.9 to -13.1 | 1.0 |
| A4 never widen + top-3 focus (S6 order) | B4s gate simulated: widen if classes disagree + judge | 13 | 27 | 0.0385 | -18.0 | -21.2 to -15.0 | 0.8465 |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | B2 SoapFL + judge | 21 | 8 | 0.0241 | 9.3 | 6.9 to 11.8 | 0.5547 |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | B3 always widen + judge | 16 | 16 | 1.0 | -18.6 | -21.4 to -16.0 | 1.0 |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | B4 gated widen + judge | 28 | 18 | 0.1839 | -2.3 | -4.6 to 0.1 | 1.0 |
| A5 widen if classes disagree + stop at 2-win lead (PRIMARY) | B4s gate simulated: widen if classes disagree + judge | 1 | 1 | 1.0 | -4.4 | -5.6 to -3.3 | 1.0 |
| A6 always widen + exact early stop | B2 SoapFL + judge | 35 | 22 | 0.1112 | 25.3 | 22.3 to 28.4 | 1.0 |
| A6 always widen + exact early stop | B3 always widen + judge | 0 | 0 | 1.0 | -2.6 | -3.3 to -1.8 | 1.0 |
| A6 always widen + exact early stop | B4 gated widen + judge | 28 | 18 | 0.1839 | 13.8 | 10.8 to 16.8 | 1.0 |
| A6 always widen + exact early stop | B4s gate simulated: widen if classes disagree + judge | 15 | 15 | 1.0 | 11.7 | 9.2 to 14.1 | 1.0 |
