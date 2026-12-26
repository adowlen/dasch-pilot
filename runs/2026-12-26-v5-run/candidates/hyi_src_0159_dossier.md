# DASCH v5 candidate dossier: hyi_src_0159

- Star: T885016561 (field hyi, src_0159, batch 2026-12-23-dimming-batch14)
- Position: RA 23.48225, Dec -60.01053; catalog mag 10.13, catalog color 1.50
- Baseline (median of series baselines): 9.866 mag; pooled sigma0 0.152

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 16.070; gated S1 = 16.070; T1 = 12.575
- Best series ax, window 1930.75 to 1935.75 (W = 5 yr): 5 faint nights of 18 (f = 0.28), null rate p0 = 0.007
- Median anomalous-night residual: 0.46 mag
- Anomalous nights (decimal year, residual mag):
  - 1933.493, +0.57
  - 1933.647, +0.41
  - 1933.696, +0.36
  - 1935.524, +0.46
  - 1935.567, +0.83

## Neighbor gate
- Status: UNDERPOPULATED; tested anomalous nights: 0; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.137, "gaia_source_id": "4716242740936925952", "phot_g_mean_mag": 8.166136, "bp_rp": 1.349797, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 5, "n_unique_platenums": 5, "top_platenum": 3095, "top_single_share": 0.2, "top_run10_share": 0.4, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (8)"}
- Positive flags: none
- January queue priority: 3_UNDERPOPULATED

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ak | 0 | 0 | - | - |
| am | 20 | 0 | +0.02 | +0.22 |
| ax | 18 | 5 | +0.04 | +0.83 |
| b | 2 | 1 | +0.90 | +1.75 |
| mf | 0 | 0 | - | - |
| rb | 23 | 0 | +0.08 | +0.37 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: AMBIGUOUS_HOLD
unresolved after automated triage (see flags/labels).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.
