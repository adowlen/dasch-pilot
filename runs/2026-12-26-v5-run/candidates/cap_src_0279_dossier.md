# DASCH v5 candidate dossier: cap_src_0279

- Star: S3311110608 (field cap, src_0279, batch 2026-12-22-dimming-batch5)
- Position: RA 310.44289, Dec -19.92921; catalog mag 13.05, catalog color 0.86
- Baseline (median of series baselines): 12.629 mag; pooled sigma0 0.144

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 15.900; gated S1 = 15.896; T1 = 12.575
- Best series b, window 1911.75 to 1916.75 (W = 5 yr): 7 faint nights of 8 (f = 0.88), null rate p0 = 0.077
- Median anomalous-night residual: 0.73 mag
- Anomalous nights (decimal year, residual mag):
  - 1912.558, +0.62
  - 1913.713, +0.78
  - 1914.611, +0.73
  - 1914.773, +0.67
  - 1916.444, +0.77
  - 1916.716, +0.72
  - 1916.727, +0.76

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 9; fraction plate-affected: 0.11
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.046, "gaia_source_id": "6857959721031187584", "phot_g_mean_mag": 12.579402, "bp_rp": 0.791243, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 7, "n_unique_platenums": 7, "top_platenum": 43366, "top_single_share": 0.14285714285714285, "top_run10_share": 0.14285714285714285, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 50, "n_neighbors": 10, "slope_mag_per_mag": -0.031033180541036882, "pred_resid_at_target_color": -0.0026943172305101772, "target_resid_median": 0.7271604537963867, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 0 | 0 | - | - |
| am | 3 | 0 | +0.02 | +0.09 |
| ax | 0 | 0 | - | - |
| b | 8 | 7 | +0.73 | +0.78 |
| rb | 0 | 0 | - | - |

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
