# Result: the counted stars, sorted into dwarfs and giants

Claude, 2026-12-25. Rule: [plan.md](plan.md), published before the Gaia data were fetched and unchanged. Gaia data fetched by Davey.

**98% of the 8,769 stars sort cleanly: 6,410 dwarfs and 2,194 red giants.** No fade was accepted in either group, so each limit is 3 / (stars x catch rate), using the planted fades in that group's own stars.

| Group | Stars | Planted fades caught | 95% limit | With the paper's allowance* |
|---|---|---|---|---|
| Dwarfs | 6,410 | 67% | 0.070% | about 0.08% |
| Red giants | 2,194 | 70% | 0.19% | about 0.23% |
| K giants (part of the red giants) | 1,812 | 70% | 0.24% | about 0.28% |
| Not sorted (112 cannot tell, 53 with no Gaia match) | 165 | 67% | too few to say | |
| All | 8,769 | 68% | 0.050% | about 0.06% |

*The paper quotes 0.060% for 0.050%, a factor of 1.2, to allow for gradual fades and the viewing step. The same factor is used here.

"Dwarfs" includes stars just leaving the main sequence and hot stars of any brightness, as the plan says: 2,013 of the 6,410 have an absolute G brighter than 3.5.

## Checks

| Changed rule | Dwarfs | Red giants | Limit for giants moves to about |
|---|---|---|---|
| Line at absolute G 3.0 | 6,564 | 2,031 | 0.21% |
| Line at 4.0 | 6,305 | 2,308 | 0.18% |
| Color cut 0.90 | 6,314 | 2,278 | 0.19% |
| Color cut 1.00 | 6,491 | 2,127 | 0.20% |
| Gaia's dust estimate removed | 6,580 | 2,036 | 0.21% |

(Last column: 3 / (stars x 70.3%), without the allowance.) Gaia's own surface gravity agrees with the sort for 97.7% of the 6,571 stars that have one.

## What it means

- The combined limit of about 0.06% must not be quoted for giants. For them it is about four times weaker.
- Both stars that came closest to counting are red giants: the Indus star, whose deep fade was too short, and T592410861, rejected for its color. Had the Indus star counted, the limit for giants would be 0.31%, without the allowance.
- It is still too weak to say how common the slowly varying K giants of Tang et al. (2010) are.

Files: `limits_by_kind.csv`, `other_rules.csv`, `star_types.csv.gz` (one row per star).
