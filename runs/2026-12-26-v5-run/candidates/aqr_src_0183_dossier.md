# DASCH v5 candidate dossier: aqr_src_0183

- Star: APASS_J210045.1-050442 (field aqr, src_0183, batch 2026-12-22-dimming-batch4)
- Position: RA 315.18782, Dec -5.07826; catalog mag 11.00, catalog color 0.54
- Baseline (median of series baselines): 10.986 mag; pooled sigma0 0.083

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 20.543; gated S1 = 16.599; T1 = 12.575
- Best series b, window 1937.50 to 1947.50 (W = 10 yr): 5 faint nights of 16 (f = 0.31), null rate p0 = 0.007
- Median anomalous-night residual: 0.69 mag
- Anomalous nights (decimal year, residual mag):
  - 1939.616, +0.53
  - 1941.657, +0.83
  - 1942.830, +0.69
  - 1946.748, +0.39
  - 1947.460, +1.07

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 6; fraction plate-affected: 0.17
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 0.92, "gaia_source_id": "6910750886349908992", "phot_g_mean_mag": 10.2873, "bp_rp": 0.731488, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 5, "n_unique_platenums": 5, "top_platenum": 64699, "top_single_share": 0.2, "top_run10_share": 0.2, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 28, "n_neighbors": 10, "slope_mag_per_mag": 0.04384241428713537, "pred_resid_at_target_color": 0.06718256838641024, "target_resid_median": 0.6920919418334961, "flag": false}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 89 | 1 | +0.02 | +0.38 |
| am | 110 | 1 | +0.00 | +0.42 |
| ax | 29 | 0 | -0.03 | +0.15 |
| ay | 0 | 0 | - | - |
| b | 16 | 5 | +0.38 | +1.07 |
| i | 0 | 0 | - | - |
| kd | 0 | 0 | - | - |
| mf | 6 | 0 | -0.08 | +0.27 |
| rb | 84 | 0 | -0.01 | +0.26 |
| rh | 38 | 1 | -0.00 | +0.54 |
| rl | 23 | 0 | -0.01 | +0.15 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
