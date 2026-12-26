# DASCH v5 candidate dossier: psa_src_0065

- Star: APASS_J225638.2-353606 (field psa, src_0065, batch 2026-12-23-dimming-batch8)
- Position: RA 344.15915, Dec -35.60175; catalog mag 12.81, catalog color 1.28
- Baseline (median of series baselines): 12.943 mag; pooled sigma0 0.692

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 14.403; gated S1 = 14.403; T1 = 12.575
- Best series am, window 1946.75 to 1951.75 (W = 5 yr): 8 faint nights of 25 (f = 0.32), null rate p0 = 0.031
- Median anomalous-night residual: 1.44 mag
- Anomalous nights (decimal year, residual mag):
  - 1946.879, +2.06
  - 1947.455, +2.35
  - 1947.488, +1.49
  - 1948.680, +1.26
  - 1948.683, +1.38
  - 1949.343, +1.61
  - 1950.542, +1.19
  - 1950.545, +1.19

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 8; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 0.734, "gaia_source_id": "6554207646604841472", "phot_g_mean_mag": 10.769095, "bp_rp": 4.728014, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 8, "n_unique_platenums": 8, "top_platenum": 25979, "top_single_share": 0.125, "top_run10_share": 0.25, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (63)"}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 25 | 8 | +0.48 | +2.35 |
| ax | 4 | 0 | +0.71 | +1.59 |
| b | 15 | 0 | -0.03 | +2.03 |
| rb | 18 | 0 | +0.04 | +1.65 |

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
