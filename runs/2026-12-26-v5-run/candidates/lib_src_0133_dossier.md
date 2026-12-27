# DASCH v5 candidate dossier: lib_src_0133

- Star: APASS_J152159.6-150456 (field lib, src_0133, batch 2026-12-22-dimming-batch4)
- Position: RA 230.49824, Dec -15.08225; catalog mag 10.59, catalog color 1.00
- Baseline (median of series baselines): 10.683 mag; pooled sigma0 0.115

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 27.083; gated S1 = 23.680; T1 = 12.575
- Best series b, window 1934.50 to 1944.50 (W = 10 yr): 8 faint nights of 13 (f = 0.62), null rate p0 = 0.021
- Median anomalous-night residual: 0.76 mag
- Anomalous nights (decimal year, residual mag):
  - 1935.272, +0.59
  - 1935.649, +0.80
  - 1938.643, +0.85
  - 1939.364, +0.68
  - 1940.274, +0.86
  - 1940.641, +1.11
  - 1941.255, +0.72
  - 1941.397, +0.65

## Neighbor gate
- Status: PASS (color tier +-1.0); tested anomalous nights: 9; fraction plate-affected: 0.11
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.066, "gaia_source_id": "6259945620245668864", "phot_g_mean_mag": 8.839628, "bp_rp": 1.50736, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 8, "n_unique_platenums": 8, "top_platenum": 59642, "top_single_share": 0.125, "top_run10_share": 0.125, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 24, "n_neighbors": 10, "slope_mag_per_mag": -0.041668564215807787, "pred_resid_at_target_color": -0.024785971846883973, "target_resid_median": 0.7592005729675293, "flag": false}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 79 | 0 | -0.01 | +0.25 |
| am | 133 | 1 | -0.02 | +0.37 |
| ax | 27 | 1 | +0.03 | +0.41 |
| b | 14 | 9 | +0.67 | +1.11 |
| md | 0 | 0 | - | - |
| mf | 8 | 0 | -0.20 | +0.02 |
| rb | 63 | 1 | +0.04 | +0.63 |
| rh | 17 | 0 | +0.00 | +0.20 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.

## Stage 5.2 plate inspection (2026-12-26) - REJECTED_ARTIFACT (star normal on faint plates)

Cutouts (series b): faint 65793 (1940.641, shared with lib_src_0118),
66356 (1941.255), 65222 (1940.274, shared; substituted for 63581 /
1938.643, whose cutout the service does not return); bracket 58487
(1934.364). Measured faint-vs-bracket differential +0.15 mag against
dossier depths of 0.72-1.11 mag; by eye the target is a large
saturated image on all three faint plates, as on the bracket. Star
at normal brightness on 3 of 3 faint nights; on the shared plate
65793 the image is trailed but at full brightness, so the shared
night is not a plate-level dip. Disposition REJECTED_ARTIFACT.
Full record: runs/2026-12-26-stage52-top5/REPORT.md.
