# DASCH v5 candidate dossier: crv_src_0012

- Star: APASS_J124923.3-143545 (field crv, src_0012, batch 2026-12-23-dimming-batch10)
- Position: RA 192.34689, Dec -14.59572; catalog mag 13.50, catalog color 0.60
- Baseline (median of series baselines): 13.508 mag; pooled sigma0 0.090

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 13.275; gated S1 = 13.275; T1 = 12.575
- Best series b, window 1932.50 to 1937.50 (W = 5 yr): 4 faint nights of 16 (f = 0.25), null rate p0 = 0.006
- Median anomalous-night residual: 0.60 mag
- Anomalous nights (decimal year, residual mag):
  - 1934.542, +0.63
  - 1934.588, +0.45
  - 1935.241, +0.73
  - 1937.284, +0.57

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 4; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.035, "gaia_source_id": "3525513081604650496", "phot_g_mean_mag": 12.749486, "bp_rp": 0.752282, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 4, "n_unique_platenums": 4, "top_platenum": 58938, "top_single_share": 0.25, "top_run10_share": 0.25, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 38, "n_neighbors": 10, "slope_mag_per_mag": -0.27054654301242165, "pred_resid_at_target_color": 0.027544048057853716, "target_resid_median": 0.598846435546875, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 3 | 0 | +0.07 | +0.17 |
| am | 11 | 0 | +0.03 | +0.18 |
| ax | 0 | 0 | - | - |
| b | 16 | 4 | +0.03 | +0.73 |
| mf | 2 | 0 | -0.03 | -0.02 |
| rb | 17 | 0 | +0.00 | +0.11 |
| rh | 7 | 0 | -0.02 | +0.16 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: REJECTED_ARTIFACT
cross-series label CONTRADICTED_MULTI: another series covers the window with normal brightness.

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.


## Triage note (post-run addendum, 2026-12-26)

The CONTRADICTED_MULTI label, as implemented in the locked
v5_gate.cross_series_label, fires when exactly one series contributes
faint nights in the window and at least one other series has >= 3
nights of coverage in the window without a faint night. It does NOT
verify that the other series recorded normal brightness on the
anomalous nights themselves (the stronger wording in the design
spec's cross-series rule). Read REJECTED_ARTIFACT for this star as
"single-series signal; sparse non-confirming coverage elsewhere",
not as a demonstrated plate artifact. The label played no part in
calibration scoring, so T1, the false-alarm rate, and R_net are
unaffected. A final rejection of any specific star requires the
January plate-image stage.
