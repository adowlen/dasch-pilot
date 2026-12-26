# DASCH v5 candidate dossier: aqr_src_0147

- Star: APASS_J205957.5-043533 (field aqr, src_0147, batch 2026-12-22-dimming-batch4)
- Position: RA 314.98972, Dec -4.59239; catalog mag 10.40, catalog color 0.62
- Baseline (median of series baselines): 10.436 mag; pooled sigma0 0.087

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 15.514; gated S1 = 15.514; T1 = 12.575
- Best series b, window 1942.50 to 1952.50 (W = 10 yr): 5 faint nights of 18 (f = 0.28), null rate p0 = 0.007
- Median anomalous-night residual: 0.82 mag
- Anomalous nights (decimal year, residual mag):
  - 1942.523, +0.65
  - 1942.830, +0.76
  - 1948.590, +0.82
  - 1948.652, +0.89
  - 1949.337, +1.58

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 3; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": NaN, "gaia_source_id": "6915284138432440576", "phot_g_mean_mag": 10.089396, "bp_rp": 0.852263, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 5, "n_unique_platenums": 5, "top_platenum": 67757, "top_single_share": 0.2, "top_run10_share": 0.2, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 26, "n_neighbors": 10, "slope_mag_per_mag": 0.00409970838137431, "pred_resid_at_target_color": -0.021877811075373763, "target_resid_median": 0.8202123641967773, "flag": false}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 89 | 1 | +0.03 | +0.41 |
| am | 94 | 1 | +0.02 | +0.38 |
| ax | 8 | 0 | +0.00 | +0.10 |
| ay | 0 | 0 | - | - |
| b | 18 | 5 | +0.48 | +1.58 |
| i | 0 | 0 | - | - |
| ir | 3 | 0 | +0.01 | +0.03 |
| kd | 15 | 0 | -0.01 | +0.05 |
| mf | 0 | 0 | - | - |
| rb | 62 | 0 | -0.01 | +0.42 |
| rh | 16 | 0 | +0.01 | +0.33 |
| rl | 2 | 0 | -0.10 | -0.03 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
