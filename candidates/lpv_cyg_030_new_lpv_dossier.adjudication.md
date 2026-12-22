# Adjudication: cyg 30 (N03311007179) - candidate new LPV

Date: 2026-12-22. Critique: `lpv_cyg_030_new_lpv_dossier.critique.md`
(Gemini Helium, xhigh; model_version verified gemini-helium; verdict
recommendation KILL).

## Ruling: **KILLED**

The candidate is closed. The decisive critique claims were checked against
the data and are substantiated; several were already visible in the
campaign's own upgrade section (the finalist-rule failure), and the critique
added two verified killers of its own: a brighter Gaia neighbor 4.1 arcsec
away that the APASS refcat does not contain, and a 2.81 mag spread across
three same-night plates.

## Claim-by-claim

1. **Finalist cut (bits 8/24) destroys the claim** (period 340.9 -> 226.9 d,
   FAP 2.03e-05 -> 0.957, amplitude 1.09 -> 0.28 mag). **Substantiated** -
   these are the campaign's own section-10 numbers, recomputed in this run.
2. **Brighter neighbor at 4.1 arcsec missed by the refcat** (Gaia DR3
   2061513765845917696, G = 13.89, BP-RP = 1.67, vs target G = 14.11 at
   0.1"). **Substantiated** - verified in the campaign's own Gaia cone data
   (the row was in dossier section 10; the dossier's all-neighbors check
   used the APASS refcat, which does not contain this source, so the check
   missed it). New screen lesson: neighbor checks must run against Gaia,
   not only the refcat.
3. **Same-night cliff 1953-08-07**: j 4386 = 13.89, j 4389 = 16.70,
   j 4392 = 16.55, all at t = 1953.598. **Substantiated** - read directly
   from the cached light curve. A 340.9 d LPV cannot do this.
4. **Series demeaning moves the period to 880.7 d** (FAP 8.78e-04).
   **Substantiated** - matches the slice summary's series_check exactly;
   the screen's "series-explained: False" label was a threshold artifact,
   as the critique says.
5. **Era periods sit on the 1-year sum alias** (1/(1/340.9 + 1/365.25) =
   176.33 d vs Era 2's 176.0 d). **Substantiated** as arithmetic; consistent
   with the alias reading.
6. **Extreme points dominate the variance** (10 extremes contribute
   39.88 mag^2). **Substantiated** - recomputed: 39.9 of 95.68 total.
7. **Deep-only LS does not rescue the claim**: at least 38 of the 106 deep
   points must carry bits 8/24 (since only 68 points total pass the cut),
   and the deep subset was never demeaned or deblended. **Substantiated**
   as a bound from the campaign's own counts. This supersedes the
   campaign's interim "unresolved (deep-only reproduces)" classification:
   the deep-only reproduction is itself built substantially from flagged
   plates, including the bad 1953 j cluster.
8. **chi2_nu = 29.6 decomposition** (the ~32.8-per-point average for the
   unlisted error-bearing points). **Unverifiable** in its precise form -
   it depends on assumptions about points not tabulated; the underlying
   facts it rests on (only 44/158 survivors carry finite rms; chi2_nu 29.6
   implies underestimated errors) are in the dossier and stand.
9. **Missing-evidence list** (joint clean+deep+demeaned rerun, full
   cutouts, modern-survey checks). Noted as the correct bar for any future
   claim on this source; not required to sustain this kill.

## Disposition

cyg 30 / N03311007179 is closed as a candidate new LPV. The aperture
contains a brighter red neighbor at 4.1" and the plate record is dominated
by flagged j-series plates; any future variability claim for either star in
this aperture must be built on deep, bit-8/24-clean plates with a Gaia-based
neighbor model.
