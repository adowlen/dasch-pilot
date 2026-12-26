# DASCH v5 candidate dossier: ind_src_0100

- Star: APASS_J220044.7-542312 (field ind, src_0100, batch 2026-12-23-dimming-batch9)
- Position: RA 330.18625, Dec -54.38671; catalog mag 13.09, catalog color 1.53
- Baseline (median of series baselines): 13.115 mag; pooled sigma0 0.213

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 22.411; gated S1 = 22.411; T1 = 12.575
- Best series b, window 1901.50 to 1911.50 (W = 10 yr): 7 faint nights of 31 (f = 0.23), null rate p0 = 0.005
- Median anomalous-night residual: 0.63 mag
- Anomalous nights (decimal year, residual mag):
  - 1901.641, +0.62
  - 1904.424, +0.55
  - 1905.390, +1.29
  - 1907.612, +0.74
  - 1907.625, +0.79
  - 1907.650, +0.60
  - 1909.497, +0.63

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 6; fraction plate-affected: 0.00
- Cross-series label: CONTRADICTED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 0.937, "gaia_source_id": "6509201371504803840", "phot_g_mean_mag": 11.032475, "bp_rp": 1.660209, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 7, "n_unique_platenums": 7, "top_platenum": 28265, "top_single_share": 0.14285714285714285, "top_run10_share": 0.14285714285714285, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 63, "n_neighbors": 10, "slope_mag_per_mag": -0.1453653026298765, "pred_resid_at_target_color": -0.06797511584039713, "target_resid_median": 0.630615234375, "flag": false}
- Positive flags: none
- January queue priority: HOLD

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 3 | 0 | +0.05 | +0.31 |
| ax | 0 | 0 | - | - |
| b | 31 | 7 | +0.15 | +1.29 |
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

Star-specific: this is APASS_J220044.7-542312, the project's standing
open Indus candidate (blind-verified 1905-06 fade; see
candidates/dim_ind_J220044_dossier.md). Its anomalous nights here
include 1905.390 at +1.29 mag, and the gate passed with zero
plate-affected nights. The v5 label does not supersede that dossier;
this star's status remains Alex's call on its own track.
