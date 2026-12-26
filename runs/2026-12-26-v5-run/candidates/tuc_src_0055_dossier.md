# DASCH v5 candidate dossier: tuc_src_0055

- Star: APASS_J000502.5-594251 (field tuc, src_0055, batch 2026-12-23-dimming-batch14)
- Position: RA 1.26052, Dec -59.71421; catalog mag 10.48, catalog color 0.67
- Baseline (median of series baselines): 10.413 mag; pooled sigma0 0.080

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 13.600; gated S1 = 13.600; T1 = 12.575
- Best series ax, window 1935.00 to 1937.00 (W = 2 yr): 3 faint nights of 5 (f = 0.60), null rate p0 = 0.005
- Median anomalous-night residual: 0.46 mag
- Anomalous nights (decimal year, residual mag):
  - 1935.567, +0.38
  - 1935.586, +0.46
  - 1936.457, +0.55

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 3; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 0.959, "gaia_source_id": "4917988521745362432", "phot_g_mean_mag": 9.556267, "bp_rp": 0.734231, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 3, "n_unique_platenums": 3, "top_platenum": 3451, "top_single_share": 0.3333333333333333, "top_run10_share": 0.6666666666666666, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (9)"}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 71 | 0 | -0.01 | +0.22 |
| ax | 5 | 3 | +0.38 | +0.55 |
| b | 1 | 0 | +0.00 | +0.00 |
| mf | 1 | 0 | +0.16 | +0.16 |
| rb | 16 | 0 | +0.13 | +0.26 |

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
