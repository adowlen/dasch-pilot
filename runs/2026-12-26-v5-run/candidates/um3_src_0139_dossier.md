# DASCH v5 candidate dossier: um3_src_0139

- Star: APASS_J132552.9+644518 (field um3, src_0139, batch 2026-12-22-dimming-batch4)
- Position: RA 201.47060, Dec 64.75511; catalog mag 11.79, catalog color 1.09
- Baseline (median of series baselines): 11.869 mag; pooled sigma0 0.134

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 14.719; gated S1 = 14.719; T1 = 12.575
- Best series rh, window 1929.25 to 1931.25 (W = 2 yr): 6 faint nights of 29 (f = 0.21), null rate p0 = 0.010
- Median anomalous-night residual: 0.44 mag
- Anomalous nights (decimal year, residual mag):
  - 1929.338, +0.64
  - 1929.400, +0.37
  - 1930.094, +0.45
  - 1930.420, +0.54
  - 1930.458, +0.38
  - 1931.212, +0.43

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 6; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.105, "gaia_source_id": "1665763552055145600", "phot_g_mean_mag": 10.569243, "bp_rp": 1.196793, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 6, "n_unique_platenums": 6, "top_platenum": 1142, "top_single_share": 0.16666666666666666, "top_run10_share": 0.16666666666666666, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (15)"}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 38 | 1 | +0.02 | +0.42 |
| ay | 0 | 0 | - | - |
| bm | 0 | 0 | - | - |
| er | 0 | 0 | - | - |
| i | 0 | 0 | - | - |
| rh | 29 | 6 | +0.07 | +0.64 |
| rl | 0 | 0 | - | - |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
