# DASCH v5 candidate dossier: tel_src_0235

- Star: APASS_J201333.4-543529 (field tel, src_0235, batch 2026-12-23-dimming-batch12)
- Position: RA 303.38916, Dec -54.59142; catalog mag 10.51, catalog color 0.94
- Baseline (median of series baselines): 10.551 mag; pooled sigma0 0.086

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 21.895; gated S1 = 21.895; T1 = 12.575
- Best series b, window 1934.00 to 1939.00 (W = 5 yr): 6 faint nights of 13 (f = 0.46), null rate p0 = 0.008
- Median anomalous-night residual: 0.73 mag
- Anomalous nights (decimal year, residual mag):
  - 1935.737, +0.93
  - 1936.686, +0.71
  - 1937.846, +0.75
  - 1938.498, +0.55
  - 1938.862, +0.83
  - 1938.871, +0.61

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 6; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 0.854, "gaia_source_id": "6472226238573143680", "phot_g_mean_mag": 9.347901, "bp_rp": 1.190261, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 6, "n_unique_platenums": 6, "top_platenum": 60256, "top_single_share": 0.16666666666666666, "top_run10_share": 0.3333333333333333, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 42, "n_neighbors": 10, "slope_mag_per_mag": 0.11361115368814505, "pred_resid_at_target_color": 0.0113943639781988, "target_resid_median": 0.7288880348205566, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 111 | 0 | -0.03 | +0.22 |
| ax | 14 | 0 | +0.08 | +0.18 |
| b | 13 | 6 | +0.55 | +0.98 |
| mf | 3 | 0 | +0.00 | +0.25 |
| rb | 66 | 0 | +0.03 | +0.29 |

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
