# Replay of judge rules (d1)

Top-1 out of all bugs. R2 = mean of 20 random seeds (min-max). 'none' = no judge. unanswerable_logprob = times a rule wanted a log-prob score that the saved run never asked for; the rule then falls back to the free order (a real run would ask the model).

| run | rule | top1 | top1_min | top1_max | judge_calls_per_bug | unanswerable_logprob | best_tradeoff |
|---|---|---|---|---|---|---|---|
| always | S6_only | 135.0 | 135 | 135 | 0.0 | 0.0 | True |
| always | none | 133.0 | 133 | 133 | 0.0 | 0.0 | False |
| always | R4_top2_s6 | 150.0 | 150 | 150 | 2.07 | 81.0 | True |
| always | R4_top3_s6 | 157.0 | 157 | 157 | 4.28 | 46.0 | True |
| always | R3_knockout_soapfl | 161.0 | 161 | 161 | 6.7 | 259.0 | True |
| always | R3_knockout_s6 | 160.0 | 160 | 160 | 6.72 | 266.0 | False |
| always | R2_one_order | 155.6 | 147 | 166 | 7.93 | 48.5 | False |
| always | R1m2_margin2 | 165.0 | 165 | 165 | 9.46 | 0.0 | True |
| always | R1_early_stop | 170.0 | 170 | 170 | 13.77 | 0.0 | True |
| always | R0_all_pairs | 170.0 | 170 | 170 | 16.33 | 0.0 | False |
| plain | S6_only | 138.0 | 138 | 138 | 0.0 | 0.0 | True |
| plain | none | 124.0 | 124 | 124 | 0.0 | 0.0 | False |
| plain | R4_top2_s6 | 151.0 | 151 | 151 | 1.79 | 35.0 | True |
| plain | R4_top3_s6 | 156.0 | 156 | 156 | 3.25 | 20.0 | True |
| plain | R2_one_order | 147.0 | 142 | 154 | 3.55 | 25.2 | False |
| plain | R3_knockout_s6 | 156.0 | 156 | 156 | 3.99 | 104.0 | False |
| plain | R3_knockout_soapfl | 155.0 | 155 | 155 | 3.99 | 104.0 | False |
| plain | R1m2_margin2 | 158.0 | 158 | 158 | 5.93 | 0.0 | True |
| plain | R1_early_stop | 157.0 | 157 | 157 | 7.22 | 0.0 | False |
| plain | R0_all_pairs | 157.0 | 157 | 157 | 7.61 | 0.0 | False |
