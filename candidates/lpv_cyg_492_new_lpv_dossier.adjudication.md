# Adjudication: cyg 492 (N0331100515) - candidate new LPV

Date: 2026-12-22. Critique: `lpv_cyg_492_new_lpv_dossier.critique.md`
(Gemini Helium, xhigh; model_version verified gemini-helium; verdict
recommendation KILL). Critique landed on the campaign's third attempt round
after repeated HTTP 503 blocks.

## Ruling: **KILLED**

The candidate is closed. The critique's load-bearing claims were verified
against the cached light curve; the decisive facts are the campaign's own
finalist-rule failure and a 3.34 mag same-night contradiction inside the
1953 j-series family.

## Claim-by-claim

1. **Finalist cut (bits 8/24) destroys the claim** (178 -> 97 points;
   period 130.9 -> 232.2 d; FAP 1.04e-04 -> 0.986; amplitude 1.22 ->
   0.24 mag). **Substantiated** - the campaign's own section-10 numbers.
2. **All 10 extreme survivors carry BAD_PLATE_QUALITY +
   UNCERTAIN_CATALOG_MAG; 9 of 10 are j-series.** **Substantiated** -
   verified directly from the light curve: 10/10 carry AFLAGS bit 8,
   9/10 are series j.
3. **Same-date contradiction**: j 4515 = 13.56 and j 4521 = 16.90, both
   1953-09-11 (t = 1953.693/694), 3.34 mag apart. **Substantiated** -
   read directly from the light curve; both plates carry bit 8. A 130.9 d
   LPV cannot do this; this is the same 1953 j bad-plate family that
   killed cyg 181, cyg 1479, and cyg 30.
4. **Depth censoring** (Spearman(mag, lim) = 0.68 for this source).
   **Substantiated** - campaign's own upgrade numbers; supporting, not
   decisive on its own.
5. **Deep-only LS (130.9 d, FAP 1.9e-05) does not rescue the claim**: the
   deep subset retains the flagged j plates (the finalist-clean subset is
   only 97 of 178 points) and was never demeaned or bit-8/24-cleaned.
   **Substantiated** as far as the counts go; supersedes the campaign's
   interim "unresolved (deep-only reproduces)" classification.

## Disposition

cyg 492 / N0331100515 is closed as a candidate new LPV. Of the five
deep-only-reproducing candidates, four are now killed with Helium
concurrence (181, 30, 1479, 492); cyg 167 remains critique-blocked at the
time of writing and stays in the queue as CRITIQUE BLOCKED, not cleared.
