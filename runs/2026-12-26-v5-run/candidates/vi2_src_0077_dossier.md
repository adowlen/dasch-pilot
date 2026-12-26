# DASCH v5 candidate dossier: vi2_src_0077

- Star: APASS_J134138.2+073621 (field vi2, src_0077, batch 2026-12-22-dimming-batch4)
- Position: RA 205.40915, Dec 7.60594; catalog mag 10.49, catalog color 0.56
- Baseline (median of series baselines): 9.804 mag; pooled sigma0 0.174

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 17.628; gated S1 = 17.628; T1 = 12.575
- Best series rh, window 1927.50 to 1932.50 (W = 5 yr): 7 faint nights of 16 (f = 0.44), null rate p0 = 0.022
- Median anomalous-night residual: 0.81 mag
- Anomalous nights (decimal year, residual mag):
  - 1928.173, +0.81
  - 1929.105, +0.56
  - 1930.272, +0.78
  - 1931.532, +0.84
  - 1931.990, +0.86
  - 1932.328, +1.03
  - 1932.427, +0.77

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 7; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 6.49, "gaia_source_id": "3724505930109996800", "phot_g_mean_mag": 9.80551, "bp_rp": 0.739866, "flag_HIGH_RUWE": true}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 7, "n_unique_platenums": 7, "top_platenum": 115, "top_single_share": 0.14285714285714285, "top_run10_share": 0.14285714285714285, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (20)"}
- Positive flags: ['HIGH_RUWE']
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 6 | 0 | -0.00 | +0.08 |
| am | 0 | 0 | - | - |
| ax | 6 | 1 | +0.15 | +0.98 |
| b | 0 | 0 | - | - |
| bm | 0 | 0 | - | - |
| i | 2 | 0 | -0.04 | -0.01 |
| rb | 11 | 0 | +0.04 | +0.23 |
| rh | 16 | 7 | +0.37 | +1.03 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: AMBIGUOUS_HOLD
unresolved after automated triage (see flags/labels).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
