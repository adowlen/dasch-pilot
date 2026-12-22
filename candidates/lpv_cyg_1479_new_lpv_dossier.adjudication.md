# Adjudication: cyg 1479 (N033110015104) - candidate new LPV

Date: 2026-12-22. Critique: `lpv_cyg_1479_new_lpv_dossier.critique.md`
(Gemini Helium, xhigh; model_version verified gemini-helium, finish STOP;
verdict recommendation KILL).

## Ruling: **KILLED**

The candidate is closed. The critique's load-bearing claims were verified
against the cached light curve; the extremes are a single bad-plate family,
and the claimed period cannot survive them or without them.

## Claim-by-claim

1. **Finalist cut (bits 8/24) destroys the claim** (period 131.1 -> 1067.3 d,
   FAP 5.65e-03 -> 1.56e-02, amplitude 0.79 -> 0.37 mag). **Substantiated** -
   the campaign's own section-10 numbers.
2. **All 10 extreme survivors are j-series plates carrying
   BAD_PLATE_QUALITY** (plus UNCERTAIN_CATALOG_MAG, rms = nan).
   **Substantiated** - verified directly from the light curve: 10/10
   extremes are series j, 10/10 carry AFLAGS bit 8.
3. **Physically impossible short-timescale swings in Sep 1953**: j 4501 =
   14.10 at t = 1953.691, j 4520/4521 = 17.67/17.67 at t = 1953.694 (about
   one day later); same-night j 4500 = 14.15 vs j 4520 = 17.67.
   **Substantiated** - read directly from the light curve. A 131.1 d,
   0.79 mag LPV cannot drop 3.57 mag overnight and agree with itself to
   0.00 mag on twin bad plates while doing so.
4. **Extremes dominate the variance** (44.17 mag^2 of ~51 total claimed).
   **Substantiated** in substance - recomputed extremes sum of squares
   44.28 of 97.86 total (the critique's denominator estimate was rough;
   the extremes still supply ~45% of all variance and ~86% of the variance
   above the bulk scatter, and they are all flagged plates).
5. **Look-elsewhere correction erases the single-trial FAP**
   (5.65e-03 -> 16.1% over 31 cyg period-searched candidates).
   **Substantiated** as arithmetic; the trials counts are the slice's own.
6. **Deep-only LS (131.4 d, FAP 1.2e-03) does not rescue the claim**: the
   deep subset retains the flagged j plates (the finalist-clean subset is
   only 65 points total), was not demeaned, and its period sits on the
   130-131 d window cluster shared by several dead candidates in this
   field. **Substantiated** as far as the counts go; this supersedes the
   campaign's interim "unresolved (deep-only reproduces)" classification.
7. **Comparison-star outliers on the candidate's plates** (+0.32/+0.33 mag,
   ~3 sigma, on 2 of 10 plates). **Unverifiable** from the adjudicator's
   quick checks (the per-plate comp table is in the dossier as reported);
   not needed for the kill.
8. **Honest caveat in the critique** (twin-plate agreement suggests a
   batch-level calibration/emulsion switch or an unrelated rapid object,
   not dust): agreed as the plausible mechanism family; either way the LPV
   claim is dead, which is the only ruling required here.

## Disposition

cyg 1479 / N033110015104 is closed as a candidate new LPV. Any future claim
for this source must exclude the 1953 j-series bad-plate family and pass
the finalist rule at its stated period on deep plates.
