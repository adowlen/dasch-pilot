# DASCH v5 candidate dossier: aps_src_0240

- Star: APASS_J172039.5-811615 (field aps, src_0240, batch 2026-12-23-dimming-batch16)
- Position: RA 260.16446, Dec -81.27071; catalog mag 10.87, catalog color 0.50
- Baseline (median of series baselines): 10.872 mag; pooled sigma0 0.080

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 18.465; gated S1 = 18.465; T1 = 12.575
- Best series b, window 1939.75 to 1944.75 (W = 5 yr): 5 faint nights of 11 (f = 0.45), null rate p0 = 0.007
- Median anomalous-night residual: 0.45 mag
- Anomalous nights (decimal year, residual mag):
  - 1942.520, +0.45
  - 1944.224, +0.41
  - 1944.322, +0.46
  - 1944.393, +0.47
  - 1944.548, +0.42

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 5; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.057, "gaia_source_id": "5774514470695954688", "phot_g_mean_mag": 10.249933, "bp_rp": 0.673643, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 5, "n_unique_platenums": 5, "top_platenum": 67740, "top_single_share": 0.2, "top_run10_share": 0.2, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 26, "n_neighbors": 10, "slope_mag_per_mag": 0.04620818571503761, "pred_resid_at_target_color": -0.06454168084891071, "target_resid_median": 0.4498414993286133, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ak | 0 | 0 | - | - |
| am | 355 | 0 | +0.00 | +0.31 |
| ax | 3 | 0 | +0.08 | +0.28 |
| b | 11 | 5 | +0.34 | +0.47 |
| mf | 0 | 0 | - | - |
| rb | 96 | 0 | +0.02 | +0.38 |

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
