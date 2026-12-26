# DASCH v5 candidate dossier: tuc_src_0105

- Star: APASS_J235822.4-601250 (field tuc, src_0105, batch 2026-12-23-dimming-batch14)
- Position: RA 359.59348, Dec -60.21386; catalog mag 10.44, catalog color 0.30
- Baseline (median of series baselines): 10.370 mag; pooled sigma0 0.083

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 13.418; gated S1 = 13.418; T1 = 12.575
- Best series b, window 1941.75 to 1951.75 (W = 10 yr): 4 faint nights of 8 (f = 0.50), null rate p0 = 0.012
- Median anomalous-night residual: 0.50 mag
- Anomalous nights (decimal year, residual mag):
  - 1942.471, +0.47
  - 1944.492, +0.55
  - 1944.549, +0.49
  - 1945.608, +0.51

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 4; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.119, "gaia_source_id": "6494196130162967424", "phot_g_mean_mag": 9.629937, "bp_rp": 0.585092, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 4, "n_unique_platenums": 4, "top_platenum": 67645, "top_single_share": 0.25, "top_run10_share": 0.25, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (32)"}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 331 | 0 | -0.01 | +0.22 |
| ax | 8 | 0 | -0.07 | +0.06 |
| b | 8 | 4 | +0.43 | +0.55 |
| mf | 6 | 0 | -0.02 | +0.20 |
| rb | 92 | 0 | -0.03 | +0.54 |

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
