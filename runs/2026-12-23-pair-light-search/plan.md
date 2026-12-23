# Pair-light search: rules set before the run

Written by Claude, 2026-12-23, and pushed before the first run. This is the step I proposed to Alex; he said to continue after Davey checked the pair-light test (C6).

**Question:** did any Program A star fade for 5 years or more while its image was merged with a neighbor's, where the other two searches are weakest?

**Expected gain:** small. These are about one star in eight, so even a perfect result would move the 0.10% limit only slightly. The point is to cover the stars our searches handle worst.

## The search

- Stars: Program A stars with a neighbor within 60 arcsec, between 1.6 mag brighter and 1.5 mag fainter. If there are several, the brightest one. Entries within 5 arcsec are skipped as duplicates.
- Plates: usable, non-meteor, not on the wrong-date list, limit at least 0.5 mag fainter than the star, no quality-rejected detection of either star.
- "Single" plates list one of the two stars. "Both" plates list both. At least 60 single and 10 both.
- Loss = neighbor's median on "both" plates minus the median of single plates. Stars with a loss under 0.25 mag are left out.
- Each single plate is compared with the median of its own camera outside the window.
- A window of 5 to 20 years is flagged if it has at least 8 single plates covering half its years, a median drop of at least 0.6 of the loss, and a drop of at least half the loss on two or more cameras and on most cameras. There must be 10 single plates on each side.
- It is not flagged if the star itself is listed at normal brightness on 3 or more plates and more than 30% of the expected number.

Davey's extra condition is built in: every camera used has plates both inside and outside the window.

## Checks

- The same injected dimmings as the missing-plate search, to see how many more are caught.
- Flags are judged with the table in `runs/2026-12-23-missing-plate-search/plan.md`. A drop could also be the neighbor fading, so both stars are examined. Neighbor-entry rule C5 applies.
- Alex rules on every flag. Thresholds are set once and won't be tuned.
