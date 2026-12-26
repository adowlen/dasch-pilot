# DASCH v5 candidate dossier: crv_src_0006

- Star: APASS_J124911.2-143518 (field crv, src_0006, batch 2026-12-23-dimming-batch10)
- Position: RA 192.29671, Dec -14.58842; catalog mag 13.69, catalog color 0.50
- Baseline (median of series baselines): 13.688 mag; pooled sigma0 0.094

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 12.788; gated S1 = 12.788; T1 = 12.575
- Best series b, window 1933.50 to 1935.50 (W = 2 yr): 3 faint nights of 6 (f = 0.50), null rate p0 = 0.005
- Median anomalous-night residual: 0.47 mag
- Anomalous nights (decimal year, residual mag):
  - 1934.109, +0.46
  - 1934.542, +0.47
  - 1934.588, +0.63

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 3; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.007, "gaia_source_id": "3525516178276273792", "phot_g_mean_mag": 13.050135, "bp_rp": 0.65623, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 3, "n_unique_platenums": 3, "top_platenum": 57946, "top_single_share": 0.3333333333333333, "top_run10_share": 0.3333333333333333, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 29, "n_neighbors": 10, "slope_mag_per_mag": -0.40122394100715714, "pred_resid_at_target_color": 0.10654391813390142, "target_resid_median": 0.47057437896728516, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 2 | 0 | -0.06 | +0.15 |
| am | 3 | 0 | +0.02 | +0.05 |
| ax | 0 | 0 | - | - |
| b | 6 | 3 | +0.26 | +0.63 |
| mf | 1 | 0 | -0.00 | -0.00 |
| rb | 6 | 0 | +0.01 | +0.17 |
| rh | 5 | 0 | -0.03 | -0.00 |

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
