# DASCH v5 candidate dossier: ind_src_0162

- Star: S3111211100 (field ind, src_0162, batch 2026-12-23-dimming-batch9)
- Position: RA 330.57558, Dec -54.97614; catalog mag 13.65, catalog color 1.19
- Baseline (median of series baselines): 13.897 mag; pooled sigma0 0.110

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 13.223; gated S1 = 13.223; T1 = 12.575
- Best series b, window 1902.50 to 1912.50 (W = 10 yr): 4 faint nights of 18 (f = 0.22), null rate p0 = 0.005
- Median anomalous-night residual: 0.42 mag
- Anomalous nights (decimal year, residual mag):
  - 1902.522, +0.52
  - 1903.513, +0.37
  - 1905.762, +0.47
  - 1909.497, +0.36

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 4; fraction plate-affected: 0.00
- Cross-series label: SINGLE_SERIES_HOLD

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.054, "gaia_source_id": "6413045574963173760", "phot_g_mean_mag": 12.801533, "bp_rp": 1.037601, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 4, "n_unique_platenums": 4, "top_platenum": 30324, "top_single_share": 0.25, "top_run10_share": 0.25, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 39, "n_neighbors": 10, "slope_mag_per_mag": 0.10247774565669422, "pred_resid_at_target_color": 0.10477729044182786, "target_resid_median": 0.4173707962036133, "flag": false}
- Positive flags: none
- January queue priority: 2_SINGLE_SERIES_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 0 | 0 | - | - |
| ax | 0 | 0 | - | - |
| b | 18 | 4 | +0.02 | +0.52 |
| rb | 0 | 0 | - | - |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: AMBIGUOUS_HOLD
unresolved after automated triage (see flags/labels).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.

## Stage 5.2 pilot consequence (2026-12-26, Davey)

The ind_src_0028 cluster pilot (runs/2026-12-26-stage52-indus-pilot/
report.md) found the early-1900s series-b plates clean of the era
systematics it was testing for: bracket plate clean, neighbors steady
on every faint plate, no defect on the pilot star, and the shared
1909.497 plate (b 40557) is sound and shows a genuine, shallower
deficit. Per the prep pack's cluster rule this candidate is PROMOTED:
it earns its full prep-pack set (1902.522, 1905.762, 1909.497 at its
own position; 3 cutouts) in the next Stage 5.2 batch. Not yet
inspected. Caution from the pilot: aperture depths ran at roughly
half the pipeline depths, so this candidate's 0.36-0.52 mag signal
may measure ~0.2 mag, near the visual floor. Disposition unchanged
until its own plates are read: AMBIGUOUS_HOLD, promoted in queue.

## Stage 5.2 cluster-pilot consequence (2026-12-26) - AMBIGUOUS_HOLD (unchanged)

This candidate was not itself inspected. Its cluster pilot,
ind_src_0028 (rank 5), came back inconclusive: star weak but below
dossier depth on its two deep faint plates, one defect-suspect
plate. Per the prep pack's pilot design, that neither promotes this
candidate nor demotes it to a single shared-plate check. The shared
plate b 40557 (1909.497) was inspected at ind_src_0028's position
only. Disposition stays AMBIGUOUS_HOLD. Full record:
runs/2026-12-26-stage52-top5/REPORT.md.
