# DASCH v5 candidate dossier: ind_src_0028

- Star: APASS_J215654.0-544643 (field ind, src_0028, batch 2026-12-23-dimming-batch9)
- Position: RA 329.22517, Dec -54.77870; catalog mag 13.89, catalog color 0.66
- Baseline (median of series baselines): 13.864 mag; pooled sigma0 0.103

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 23.775; gated S1 = 15.913; T1 = 12.575
- Best series b, window 1901.50 to 1911.50 (W = 10 yr): 5 faint nights of 24 (f = 0.21), null rate p0 = 0.005
- Median anomalous-night residual: 0.41 mag
- Anomalous nights (decimal year, residual mag):
  - 1901.696, +0.39
  - 1903.382, +0.41
  - 1905.527, +0.71
  - 1908.683, +0.36
  - 1909.497, +0.89

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 7; fraction plate-affected: 0.29
- Cross-series label: SINGLE_SERIES_HOLD

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.53, "gaia_source_id": "6461125706617456384", "phot_g_mean_mag": 13.187262, "bp_rp": 0.935513, "flag_HIGH_RUWE": true}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 5, "n_unique_platenums": 5, "top_platenum": 28516, "top_single_share": 0.2, "top_run10_share": 0.2, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 39, "n_neighbors": 10, "slope_mag_per_mag": 0.048940389351339715, "pred_resid_at_target_color": 0.035357374003523886, "target_resid_median": 0.4104328155517578, "flag": false}
- Positive flags: ['HIGH_RUWE']
- January queue priority: 2_SINGLE_SERIES_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 1 | 0 | -0.38 | -0.38 |
| ax | 0 | 0 | - | - |
| b | 26 | 7 | +0.14 | +0.89 |
| mf | 0 | 0 | - | - |
| rb | 0 | 0 | - | - |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: AMBIGUOUS_HOLD
unresolved after automated triage (see flags/labels).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.

## Stage 5.2 pilot note (2026-12-26, Davey)

Plate pilot run under Alex's "Indus cluster first" choice; full record
in runs/2026-12-26-stage52-indus-pilot/report.md. Four cutouts
(b 28516, b 36406, b 40557 faint; b 29777 bracket). Aperture
photometry vs magnitude-matched neighbors: bracket measures -0.00
(catalog -0.00); faint nights measure +0.33 (1905.527) and +0.47
(1909.497), roughly half the pipeline depths; 1901.696 (b 28516) is
undecidable (bloated images plate-wide, neighbor scatter ~0.97 mag).
No defect on the star, no field-wide dip (color-matched neighbor
medians -0.04 to +0.01), no resolved blend. No kill rule fires;
escalation is not earned (needs >= 3 faint nights at dossier depth).
Disposition unchanged: AMBIGUOUS_HOLD.

## Stage 5.2 plate inspection (2026-12-26) - AMBIGUOUS_HOLD (unchanged; cluster pilot inconclusive)

Cutouts (series b): faint 36406 (1905.527), 40557 (1909.497, shared
with ind_src_0162), 28516 (1901.696); bracket 27537 (1901.409). The
star is genuinely weak on the 1905 and 1909 plates but the measured
differential is +0.22 to +0.42 mag, about half the dossier depth,
against witness scatter of 0.18-0.49 mag; the 1901.696 image is a
diffuse defect-suspect patch. Neither the death rules nor the
escalation bar (>= 3 nights at dossier depth, clean plates) is met.
Disposition stays AMBIGUOUS_HOLD. As the ind cluster pilot it neither
convicts nor clears the early-1900s era, so ind_src_0162 is neither
promoted nor demoted. Full record:
runs/2026-12-26-stage52-top5/REPORT.md.
