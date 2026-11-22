# Checks (d2, 444 bugs)

| pipeline | Top-1 rebuilt here | official | match |
|---|---:|---:|---|
| plain | 104 | 104 | yes |
| plain_j | 138 | 138 | yes |
| always | 117 | 117 | yes |
| always_j | 145 | 145 | yes |
| gated | 111 | 111 | yes |
| gated_j | 143 | 143 | yes |

plain: rule R0 gives the same right/wrong result as the saved judge on 100.0% of bugs; judge calls per bug: R0 6.79, saved run 7.16.

always: rule R0 gives the same right/wrong result as the saved judge on 100.0% of bugs; judge calls per bug: R0 18.55, saved run 19.74.

gated: rule R0 gives the same right/wrong result as the saved judge on 100.0% of bugs; judge calls per bug: R0 13.83, saved run 14.67.
