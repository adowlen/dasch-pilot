# Red giant survey, stage 1: incomplete

2026-12-23. Rules: plan version 2.

**The two samples are not built, so no light curves were fetched and there is no coverage to report.** Catalog access stopped at a browser approval. The check stars are identified, and the scripts for the rest are written and tested.

## Done

- **Check stars:** all nine have a DASCH entry within 0.5 arcsec, the only one within 5 arcsec (`check_ids.csv`).
- **Fade dates:** `check_dates.csv`, with sources, written before any light curve.
- **Scripts:** selection, matching, fetching, plate colors, measurement. Tested on a made-up catalog and on light curves saved by earlier work.
- **Both loader faults fixed.** Moving 30 test stars to RA 0 changed no counts. Adding 0.4 arcsec a year of motion changed them by 2 plates at most.
- **Requests:** 20 of 7,000.

## Check stars that need care

| Star | Problem |
|---|---|
| TYC 2505-672-1 | DASCH lists magnitude 16.38, its brightness in eclipse. Normal is about 13 |
| V3795 Sgr | Listed at 14.69 with color 4.41, against a published 12.07, so probably measured during a fade. A magnitude 12.19 star lies 32 arcsec away |
| V3795 Sgr, Z UMi | The paper gives the date of each minimum and a duration, not start and end |
| J0736 | Dates known only as 1930s to 1950s |
| J0830 | No fade dates published |
| KIC 4644922 | Decades only. Its source thinks it is a post-AGB star |
| YZ Cephei | A Sun-like star, not a giant |

If DASCH uses the listed color in its calibration, V3795 Sgr's magnitudes may be off.

Exact fade dates exist only for TYC 2505-672-1 and YZ Cephei; J0754 is good to about a year. The plan needs four testable stars, so whether approximate dates count as confirmed should be settled before the count.

## Useful finding

A plate's color term is the same from every sky position (13,406 plates checked). One shared plate table can replace most of the per-star plate queries, which take 8 to 28 seconds each.

## Possible bias between the samples

Not measured, since there are no samples yet.

- 2MASS and WISE observed years apart. A pulsating star caught faint in K and bright in W4 looks dusty when it isn't.
- Very bright stars have poor 2MASS magnitudes, and the error cut treats the two samples differently.
- Dusty giants vary more, so few plain stars may match them in amplitude. The 70% rule may bite.

## To finish

1. Allow the catalog sites in the browser.
2. Collect the dusty list, then the plain pool and Gaia columns.
3. Run the scripts in order: cuts, DASCH lookup, match and freeze, fetch, plate colors, measure.
