# DASCH v5 candidate dossier: ind_src_0001

- Star: APASS_J215544.3-550823 (field ind, src_0001, batch 2026-12-23-dimming-batch9)
- Position: RA 328.93453, Dec -55.13977; catalog mag 13.36, catalog color 0.80
- Baseline (median of series baselines): 13.426 mag; pooled sigma0 0.098

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 16.143; gated S1 = 16.143; T1 = 12.575
- Best series b, window 1900.00 to 1905.00 (W = 5 yr): 5 faint nights of 23 (f = 0.22), null rate p0 = 0.005
- Median anomalous-night residual: 0.46 mag
- Anomalous nights (decimal year, residual mag):
  - 1900.724, +0.90
  - 1901.546, +0.46
  - 1901.560, +0.37
  - 1902.527, +0.53
  - 1903.475, +0.39

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 5; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 0.954, "gaia_source_id": "6461020290940130048", "phot_g_mean_mag": 12.367042, "bp_rp": 1.007221, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 5, "n_unique_platenums": 5, "top_platenum": 26267, "top_single_share": 0.2, "top_run10_share": 0.2, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 33, "n_neighbors": 10, "slope_mag_per_mag": -0.1691666470603436, "pred_resid_at_target_color": -0.008441018986325753, "target_resid_median": 0.4625883102416992, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 5 | 0 | -0.15 | +0.10 |
| ax | 0 | 0 | - | - |
| b | 23 | 5 | +0.01 | +0.90 |
| mf | 0 | 0 | - | - |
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
