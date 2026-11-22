# Replay of judge rules (d2)

Top-1 out of all bugs. R2 = mean of 20 random seeds (min-max). 'none' = no judge. unanswerable_logprob = times a rule wanted a log-prob score that the saved run never asked for; the rule then falls back to the free order (a real run would ask the model).

| run | rule | top1 | top1_min | top1_max | judge_calls_per_bug | unanswerable_logprob | best_tradeoff |
|---|---|---|---|---|---|---|---|
| always | S6_only | 128.0 | 128 | 128 | 0.0 | 0.0 | True |
| always | none | 117.0 | 117 | 117 | 0.0 | 0.0 | False |
| always | R4_top2_s6 | 132.0 | 132 | 132 | 2.19 | 107.0 | True |
| always | R4_top3_s6 | 138.0 | 138 | 138 | 4.71 | 60.0 | True |
| always | R3_knockout_soapfl | 139.0 | 139 | 139 | 7.46 | 345.0 | True |
| always | R3_knockout_s6 | 142.0 | 142 | 142 | 7.51 | 350.0 | True |
| always | R2_one_order | 135.4 | 125 | 143 | 9.02 | 58.4 | False |
| always | R1m2_margin2 | 143.0 | 143 | 143 | 10.44 | 0.0 | True |
| always | R1_early_stop | 145.0 | 145 | 145 | 15.85 | 0.0 | True |
| always | R0_all_pairs | 145.0 | 145 | 145 | 18.55 | 0.0 | False |
| plain | S6_only | 116.0 | 116 | 116 | 0.0 | 0.0 | True |
| plain | none | 104.0 | 104 | 104 | 0.0 | 0.0 | False |
| plain | R4_top2_s6 | 128.0 | 128 | 128 | 1.68 | 41.0 | True |
| plain | R4_top3_s6 | 134.0 | 134 | 134 | 2.95 | 19.0 | True |
| plain | R2_one_order | 126.6 | 118 | 132 | 3.14 | 24.7 | False |
| plain | R3_knockout_soapfl | 136.0 | 136 | 136 | 3.55 | 116.0 | True |
| plain | R3_knockout_s6 | 138.0 | 138 | 138 | 3.57 | 117.0 | True |
| plain | R1m2_margin2 | 133.0 | 133 | 133 | 4.6 | 0.0 | False |
| plain | R1_early_stop | 138.0 | 138 | 138 | 6.15 | 0.0 | False |
| plain | R0_all_pairs | 138.0 | 138 | 138 | 6.79 | 0.0 | False |
