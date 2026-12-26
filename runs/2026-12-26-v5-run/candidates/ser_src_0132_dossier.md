# DASCH v5 candidate dossier: ser_src_0132

- Star: N131302060 (field ser, src_0132, batch 2026-12-23-dimming-batch9)
- Position: RA 228.47508, Dec 19.68182; catalog mag 13.36, catalog color 1.01
- Baseline (median of series baselines): 12.390 mag; pooled sigma0 0.132

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 12.791; gated S1 = 12.791; T1 = 12.575
- Best series rh, window 1927.50 to 1929.50 (W = 2 yr): 4 faint nights of 8 (f = 0.50), null rate p0 = 0.014
- Median anomalous-night residual: 0.64 mag
- Anomalous nights (decimal year, residual mag):
  - 1928.318, +0.46
  - 1928.399, +0.64
  - 1929.215, +0.68
  - 1929.258, +0.63

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 4; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.083, "gaia_source_id": "1212425978686726656", "phot_g_mean_mag": 12.641768, "bp_rp": 0.767068, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 4, "n_unique_platenums": 4, "top_platenum": 243, "top_single_share": 0.25, "top_run10_share": 0.25, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (14)"}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 2 | 1 | +0.40 | +0.46 |
| am | 0 | 0 | - | - |
| ax | 15 | 0 | +0.01 | +0.24 |
| ca | 0 | 0 | - | - |
| ir | 0 | 0 | - | - |
| md | 9 | 0 | +0.04 | +0.29 |
| rh | 8 | 4 | +0.37 | +0.68 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
