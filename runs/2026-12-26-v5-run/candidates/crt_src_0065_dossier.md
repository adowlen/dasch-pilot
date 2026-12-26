# DASCH v5 candidate dossier: crt_src_0065

- Star: APASS_J111942.1-150210 (field crt, src_0065, batch 2026-12-22-dimming-batch5)
- Position: RA 169.92523, Dec -15.03622; catalog mag 10.80, catalog color 0.65
- Baseline (median of series baselines): 10.839 mag; pooled sigma0 0.082

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 19.298; gated S1 = 19.298; T1 = 12.575
- Best series b, window 1935.50 to 1945.50 (W = 10 yr): 7 faint nights of 29 (f = 0.24), null rate p0 = 0.008
- Median anomalous-night residual: 0.67 mag
- Anomalous nights (decimal year, residual mag):
  - 1936.057, +0.67
  - 1938.391, +0.63
  - 1940.333, +1.05
  - 1943.252, +0.49
  - 1943.405, +0.64
  - 1943.476, +0.71
  - 1945.492, +0.92

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 7; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.296, "gaia_source_id": "3561308339778341504", "phot_g_mean_mag": 10.024394, "bp_rp": 0.826082, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 7, "n_unique_platenums": 7, "top_platenum": 60512, "top_single_share": 0.14285714285714285, "top_run10_share": 0.14285714285714285, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (48)"}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 74 | 0 | +0.01 | +0.17 |
| am | 123 | 0 | +0.01 | +0.32 |
| ax | 22 | 0 | +0.02 | +0.26 |
| b | 29 | 7 | +0.25 | +1.05 |
| md | 0 | 0 | - | - |
| mf | 4 | 0 | +0.02 | +0.11 |
| rb | 37 | 1 | -0.02 | +0.38 |
| rh | 11 | 0 | +0.01 | +0.08 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
