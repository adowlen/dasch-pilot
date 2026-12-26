# DASCH v5 candidate dossier: aps_src_0106

- Star: APASS_J170240.1-812004 (field aps, src_0106, batch 2026-12-23-dimming-batch16)
- Position: RA 255.66716, Dec -81.33444; catalog mag 10.86, catalog color 0.55
- Baseline (median of series baselines): 10.878 mag; pooled sigma0 0.084

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 19.368; gated S1 = 16.333; T1 = 12.575
- Best series mf, window 1936.50 to 1941.50 (W = 5 yr): 7 faint nights of 33 (f = 0.21), null rate p0 = 0.011
- Median anomalous-night residual: 0.59 mag
- Anomalous nights (decimal year, residual mag):
  - 1936.540, +0.58
  - 1936.554, +0.59
  - 1936.606, +0.77
  - 1937.575, +0.50
  - 1937.577, +0.61
  - 1938.263, +0.66
  - 1938.572, +0.48

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 8; fraction plate-affected: 0.12
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 0.959, "gaia_source_id": "5774176061633087104", "phot_g_mean_mag": 10.074895, "bp_rp": 0.840338, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 12, "n_unique_platenums": 12, "top_platenum": 22032, "top_single_share": 0.08333333333333333, "top_run10_share": 0.25, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 65, "n_neighbors": 10, "slope_mag_per_mag": -0.10799237039435516, "pred_resid_at_target_color": 0.13175623784884508, "target_resid_median": 0.5918183326721191, "flag": false}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ak | 0 | 0 | - | - |
| am | 414 | 2 | +0.00 | +0.74 |
| ax | 1 | 0 | +0.08 | +0.08 |
| b | 3 | 0 | +0.09 | +0.32 |
| mf | 34 | 8 | -0.03 | +0.77 |
| rb | 125 | 1 | +0.02 | +0.41 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
