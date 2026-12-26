# DASCH v5 candidate dossier: hya2_src_0110

- Star: APASS_J124542.2-243210 (field hya2, src_0110, batch 2026-12-23-dimming-batch13)
- Position: RA 191.42575, Dec -24.53597; catalog mag 10.10, catalog color 0.72
- Baseline (median of series baselines): 9.945 mag; pooled sigma0 0.132

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 21.243; gated S1 = 21.243; T1 = 12.575
- Best series rb, window 1946.25 to 1951.25 (W = 5 yr): 7 faint nights of 28 (f = 0.25), null rate p0 = 0.007
- Median anomalous-night residual: 0.75 mag
- Anomalous nights (decimal year, residual mag):
  - 1946.490, +0.72
  - 1948.322, +1.11
  - 1949.101, +0.68
  - 1949.258, +0.76
  - 1949.315, +0.82
  - 1949.460, +0.75
  - 1950.298, +0.71

## Neighbor gate
- Status: PASS (color tier +-1.0); tested anomalous nights: 7; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.069, "gaia_source_id": "3498548697100159488", "phot_g_mean_mag": 8.189169, "bp_rp": 1.462618, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 7, "n_unique_platenums": 7, "top_platenum": 14493, "top_single_share": 0.14285714285714285, "top_run10_share": 0.14285714285714285, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 49, "n_neighbors": 10, "slope_mag_per_mag": 0.01997371996788077, "pred_resid_at_target_color": 0.0029708748010481437, "target_resid_median": 0.7541122436523438, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 1 | 0 | +0.04 | +0.04 |
| am | 17 | 0 | +0.03 | +0.23 |
| ax | 3 | 0 | -0.02 | +0.41 |
| b | 1 | 0 | -0.25 | -0.25 |
| mf | 0 | 0 | - | - |
| rb | 28 | 7 | +0.09 | +1.11 |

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
