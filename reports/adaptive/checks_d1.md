# Checks (d1, 388 bugs)

| pipeline | Top-1 rebuilt here | official | match |
|---|---:|---:|---|
| plain | 124 | 124 | yes |
| plain_j | 157 | 157 | yes |
| always | 133 | 133 | yes |
| always_j | 170 | 170 | yes |
| gated | 132 | 132 | yes |
| gated_j | 160 | 160 | yes |

plain: rule R0 gives the same right/wrong result as the saved judge on 100.0% of bugs; judge calls per bug: R0 7.61, saved run 8.08.

always: rule R0 gives the same right/wrong result as the saved judge on 100.0% of bugs; judge calls per bug: R0 16.33, saved run 17.35.

gated: rule R0 gives the same right/wrong result as the saved judge on 100.0% of bugs; judge calls per bug: R0 11.32, saved run 12.00.
