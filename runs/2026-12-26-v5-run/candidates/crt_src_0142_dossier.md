# DASCH v5 candidate dossier: crt_src_0142

- Star: APASS_J112151.4-145221 (field crt, src_0142, batch 2026-12-22-dimming-batch5)
- Position: RA 170.46433, Dec -14.87252; catalog mag 10.76, catalog color 0.41
- Baseline (median of series baselines): 10.797 mag; pooled sigma0 0.088

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 16.959; gated S1 = 14.692; T1 = 12.575
- Best series rb, window 1945.25 to 1955.25 (W = 10 yr): 9 faint nights of 30 (f = 0.30), null rate p0 = 0.034
- Median anomalous-night residual: 0.57 mag
- Anomalous nights (decimal year, residual mag):
  - 1945.372, +0.51
  - 1945.506, +0.44
  - 1946.183, +0.57
  - 1947.211, +0.57
  - 1947.386, +0.61
  - 1948.245, +0.56
  - 1948.499, +0.45
  - 1949.331, +0.71
  - 1950.509, +0.58

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 5; fraction plate-affected: 0.20
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.016, "gaia_source_id": "3561290781951775488", "phot_g_mean_mag": 10.298559, "bp_rp": 0.555808, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 9, "n_unique_platenums": 9, "top_platenum": 13606, "top_single_share": 0.1111111111111111, "top_run10_share": 0.1111111111111111, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 36, "n_neighbors": 10, "slope_mag_per_mag": 0.5382287950958036, "pred_resid_at_target_color": -0.1744743265369987, "target_resid_median": 0.5673551559448242, "flag": false}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 25 | 0 | +0.01 | +0.10 |
| am | 55 | 0 | -0.01 | +0.18 |
| ax | 15 | 0 | +0.03 | +0.15 |
| b | 3 | 3 | +0.90 | +1.05 |
| md | 0 | 0 | - | - |
| mf | 6 | 0 | +0.08 | +0.15 |
| rb | 31 | 10 | +0.08 | +0.71 |
| rh | 3 | 0 | +0.03 | +0.05 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
