# DASCH v5 candidate dossier: lep_src_0072

- Star: APASS_J052651.6-192425 (field lep, src_0072, batch 2026-12-22-dimming-batch5)
- Position: RA 81.71480, Dec -19.40708; catalog mag 11.25, catalog color 0.55
- Baseline (median of series baselines): 11.244 mag; pooled sigma0 0.113

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 13.735; gated S1 = 13.735; T1 = 12.575
- Best series am, window 1946.25 to 1951.25 (W = 5 yr): 4 faint nights of 16 (f = 0.25), null rate p0 = 0.005
- Median anomalous-night residual: 0.43 mag
- Anomalous nights (decimal year, residual mag):
  - 1946.978, +0.70
  - 1947.767, +0.43
  - 1948.000, +0.37
  - 1950.644, +0.44

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 4; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 0.929, "gaia_source_id": "2968812378614995968", "phot_g_mean_mag": 10.598387, "bp_rp": 0.707987, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 4, "n_unique_platenums": 4, "top_platenum": 26008, "top_single_share": 0.25, "top_run10_share": 0.25, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (26)"}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 7 | 1 | +0.17 | +0.44 |
| am | 16 | 4 | +0.22 | +0.70 |
| b | 0 | 0 | - | - |
| mf | 2 | 0 | -0.25 | -0.22 |
| rb | 30 | 0 | -0.00 | +0.29 |
| rh | 2 | 0 | +0.05 | +0.18 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
