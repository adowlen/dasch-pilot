# DASCH v5 candidate dossier: aps_src_0062

- Star: APASS_J165735.5-810619 (field aps, src_0062, batch 2026-12-23-dimming-batch16)
- Position: RA 254.39798, Dec -81.10520; catalog mag 11.67, catalog color 0.93
- Baseline (median of series baselines): 11.336 mag; pooled sigma0 0.115

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 23.472; gated S1 = 23.472; T1 = 12.575
- Best series mf, window 1918.75 to 1920.75 (W = 2 yr): 6 faint nights of 6 (f = 1.00), null rate p0 = 0.020
- Median anomalous-night residual: 0.47 mag
- Anomalous nights (decimal year, residual mag):
  - 1919.474, +0.57
  - 1919.502, +0.45
  - 1919.622, +0.49
  - 1919.644, +0.43
  - 1920.459, +0.42
  - 1920.596, +0.49

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 6; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.019, "gaia_source_id": "5775305122635431552", "phot_g_mean_mag": 10.52588, "bp_rp": 1.057825, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 6, "n_unique_platenums": 6, "top_platenum": 3905, "top_single_share": 0.16666666666666666, "top_run10_share": 0.16666666666666666, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 38, "n_neighbors": 10, "slope_mag_per_mag": 0.12410348439986146, "pred_resid_at_target_color": 0.04680041299945391, "target_resid_median": 0.47066783905029297, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ak | 0 | 0 | - | - |
| am | 5 | 0 | +0.00 | +0.05 |
| ax | 0 | 0 | - | - |
| b | 0 | 0 | - | - |
| mf | 6 | 6 | +0.47 | +0.57 |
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
