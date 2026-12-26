# DASCH v5 candidate dossier: ind_src_0135

- Star: APASS_J220410.6-543330 (field ind, src_0135, batch 2026-12-23-dimming-batch9)
- Position: RA 331.04421, Dec -54.55847; catalog mag 11.96, catalog color 0.91
- Baseline (median of series baselines): 11.614 mag; pooled sigma0 0.176

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 20.090; gated S1 = 20.090; T1 = 12.575
- Best series am, window 1902.50 to 1912.50 (W = 10 yr): 29 faint nights of 139 (f = 0.21), null rate p0 = 0.058
- Median anomalous-night residual: 0.62 mag
- Anomalous nights (decimal year, residual mag):
  - 1902.852, +0.54
  - 1902.855, +0.61
  - 1903.541, +0.53
  - 1903.669, +0.57
  - 1903.713, +0.62
  - 1903.724, +0.53
  - 1904.514, +0.65
  - 1904.558, +0.58
  - 1904.580, +0.53
  - 1904.828, +0.81
  - 1904.855, +0.59
  - 1905.434, +0.49
  - 1905.631, +0.78
  - 1906.866, +0.57
  - 1907.415, +0.61
  - 1907.436, +0.70
  - 1907.464, +0.54
  - 1907.500, +0.81
  - 1908.430, +0.52
  - 1908.839, +0.91
  - 1909.461, +0.74
  - 1909.633, +0.69
  - 1909.778, +0.56
  - 1909.806, +0.63
  - 1909.811, +0.91
  - 1909.847, +0.66
  - 1911.543, +0.71
  - 1911.623, +0.68
  - 1911.699, +0.72

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 20; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "NOT_RUN", "reason": "star absent from cached star-types Gaia cross-match"}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 29, "n_unique_platenums": 29, "top_platenum": 1677, "top_single_share": 0.034482758620689655, "top_run10_share": 0.06896551724137931, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 86, "n_neighbors": 10, "slope_mag_per_mag": -0.24141075109509078, "pred_resid_at_target_color": -0.04295504021574483, "target_resid_median": 0.6221094131469727, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 139 | 29 | +0.13 | +0.91 |
| ax | 0 | 0 | - | - |
| b | 28 | 0 | +0.04 | +0.37 |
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
