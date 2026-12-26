# DASCH v5 candidate dossier: aqr_src_0190

- Star: APASS_J210048.0-052740 (field aqr, src_0190, batch 2026-12-22-dimming-batch4)
- Position: RA 315.20003, Dec -5.46103; catalog mag 10.51, catalog color 0.68
- Baseline (median of series baselines): 10.525 mag; pooled sigma0 0.094

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 17.858; gated S1 = 13.834; T1 = 12.575
- Best series b, window 1936.75 to 1946.75 (W = 10 yr): 4 faint nights of 11 (f = 0.36), null rate p0 = 0.007
- Median anomalous-night residual: 0.56 mag
- Anomalous nights (decimal year, residual mag):
  - 1939.546, +0.51
  - 1939.849, +0.84
  - 1946.641, +0.48
  - 1946.748, +0.61

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 5; fraction plate-affected: 0.20
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 0.85, "gaia_source_id": "6910686496199931136", "phot_g_mean_mag": 9.682837, "bp_rp": 0.810465, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 4, "n_unique_platenums": 4, "top_platenum": 64587, "top_single_share": 0.25, "top_run10_share": 0.25, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 25, "n_neighbors": 10, "slope_mag_per_mag": 0.2148247568313538, "pred_resid_at_target_color": 0.013606748804838758, "target_resid_median": 0.5596013069152832, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 82 | 0 | +0.03 | +0.32 |
| am | 104 | 0 | +0.04 | +0.36 |
| ax | 35 | 0 | +0.04 | +0.32 |
| ay | 0 | 0 | - | - |
| b | 12 | 5 | +0.51 | +0.95 |
| i | 0 | 0 | - | - |
| rb | 86 | 0 | +0.02 | +0.27 |
| rh | 32 | 0 | -0.01 | +0.27 |
| rl | 21 | 0 | +0.00 | +0.14 |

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
