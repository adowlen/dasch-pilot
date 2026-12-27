# DASCH v5 candidate dossier: tel_src_0189

- Star: APASS_J201215.0-545913 (field tel, src_0189, batch 2026-12-23-dimming-batch12)
- Position: RA 303.06240, Dec -54.98702; catalog mag 10.37, catalog color 0.54
- Baseline (median of series baselines): 10.368 mag; pooled sigma0 0.081

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 23.552; gated S1 = 23.552; T1 = 12.575
- Best series b, window 1937.00 to 1947.00 (W = 10 yr): 7 faint nights of 9 (f = 0.78), null rate p0 = 0.021
- Median anomalous-night residual: 0.97 mag
- Anomalous nights (decimal year, residual mag):
  - 1937.679, +0.92
  - 1938.556, +0.82
  - 1938.646, +1.13
  - 1938.720, +1.37
  - 1938.862, +1.46
  - 1940.432, +0.97
  - 1946.323, +0.74

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 4; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.067, "gaia_source_id": "6472193356303536896", "phot_g_mean_mag": 9.761267, "bp_rp": 0.714005, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 7, "n_unique_platenums": 7, "top_platenum": 62486, "top_single_share": 0.14285714285714285, "top_run10_share": 0.14285714285714285, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 39, "n_neighbors": 10, "slope_mag_per_mag": 0.007473033577951402, "pred_resid_at_target_color": -0.06632966120546438, "target_resid_median": 0.9737873077392578, "flag": false}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ak | 0 | 0 | - | - |
| am | 338 | 2 | -0.00 | +0.42 |
| ax | 24 | 0 | -0.06 | +0.14 |
| b | 9 | 7 | +0.92 | +1.46 |
| mf | 1 | 0 | +0.00 | +0.00 |
| rb | 169 | 0 | +0.00 | +0.25 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.

## Stage 5.2 plate inspection (2026-12-26) - REJECTED_ARTIFACT (star normal on faint plates)

Cutouts (series b): faint 63716 (1938.720), 63821 (1938.862), 65447
(1940.432); brackets 61482 (1936.808), 37704 (1907.499). Independent
aperture measurement against in-frame neighbours gives a faint-vs-
bracket differential of ~0.0 mag on all three faint nights, and by
eye the target is a large saturated image on every faint plate, the
same as on the brackets. The star is at normal brightness on 3 of 3
faint nights (dossier depths +1.37/+1.46/+0.97 are not in the
images); the b-series pipeline photometry was wrong. Disposition
REJECTED_ARTIFACT. Full record: runs/2026-12-26-stage52-top5/REPORT.md.
