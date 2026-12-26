# DASCH v5 candidate dossier: aqr_src_0129

- Star: APASS_J205936.7-053438 (field aqr, src_0129, batch 2026-12-22-dimming-batch4)
- Position: RA 314.90283, Dec -5.57717; catalog mag 12.41, catalog color 0.99
- Baseline (median of series baselines): 12.433 mag; pooled sigma0 0.085

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 15.519; gated S1 = 18.284; T1 = 12.575
- Best series b, window 1907.50 to 1912.50 (W = 5 yr): 5 faint nights of 12 (f = 0.42), null rate p0 = 0.007
- Median anomalous-night residual: 0.38 mag
- Anomalous nights (decimal year, residual mag):
  - 1907.650, +0.38
  - 1908.474, +0.36
  - 1909.494, +0.41
  - 1910.543, +0.36
  - 1910.620, +0.38

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 6; fraction plate-affected: 0.17
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.179, "gaia_source_id": "6910663784412906624", "phot_g_mean_mag": 11.176544, "bp_rp": 1.136672, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 5, "n_unique_platenums": 5, "top_platenum": 38038, "top_single_share": 0.2, "top_run10_share": 0.2, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (15)"}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 3 | 0 | -0.11 | -0.01 |
| am | 19 | 0 | +0.04 | +0.30 |
| ax | 0 | 0 | - | - |
| b | 12 | 5 | +0.05 | +0.41 |
| i | 1 | 1 | +0.38 | +0.38 |
| ir | 0 | 0 | - | - |
| mc | 5 | 0 | -0.01 | +0.07 |
| mf | 0 | 0 | - | - |
| rb | 0 | 0 | - | - |
| rh | 0 | 0 | - | - |
| rl | 0 | 0 | - | - |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
