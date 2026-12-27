# DASCH v5 candidate dossier: lib_src_0118

- Star: APASS_J152121.3-153249 (field lib, src_0118, batch 2026-12-22-dimming-batch4)
- Position: RA 230.33873, Dec -15.54697; catalog mag 11.43, catalog color 0.48
- Baseline (median of series baselines): 11.478 mag; pooled sigma0 0.103

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 17.573; gated S1 = 17.573; T1 = 12.575
- Best series b, window 1939.25 to 1949.25 (W = 10 yr): 8 faint nights of 28 (f = 0.29), null rate p0 = 0.018
- Median anomalous-night residual: 0.64 mag
- Anomalous nights (decimal year, residual mag):
  - 1939.466, +0.43
  - 1940.274, +0.55
  - 1940.641, +0.92
  - 1940.658, +0.92
  - 1946.315, +0.48
  - 1947.520, +0.68
  - 1948.270, +0.63
  - 1949.164, +0.66

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 8; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.422, "gaia_source_id": "6259787118772494080", "phot_g_mean_mag": 10.845232, "bp_rp": 0.667482, "flag_HIGH_RUWE": true}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 8, "n_unique_platenums": 8, "top_platenum": 64502, "top_single_share": 0.125, "top_run10_share": 0.125, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "NOT_RUN", "reason": "insufficient neighbor-color points (38)"}
- Positive flags: ['HIGH_RUWE']
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| ac | 59 | 0 | +0.03 | +0.25 |
| am | 132 | 1 | +0.02 | +0.38 |
| ax | 25 | 1 | -0.00 | +0.84 |
| b | 28 | 8 | +0.31 | +0.92 |
| md | 0 | 0 | - | - |
| mf | 2 | 0 | +0.09 | +0.22 |
| rb | 59 | 0 | +0.05 | +0.30 |
| rh | 19 | 0 | +0.03 | +0.19 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: AMBIGUOUS_HOLD
unresolved after automated triage (see flags/labels).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.

## Stage 5.2 plate inspection (2026-12-26) - REJECTED_ARTIFACT (star normal on faint plates)

Cutouts (series b): faint 65222 (1940.274, shared with lib_src_0133),
65836 (1940.658), 73476 (1948.270); bracket 64107 (1939.235). Two
independent reductions give a faint-vs-bracket differential of
~0.0 mag on every faint night, and the faint-plate images match the
bracket image in size, darkness and shape. The shared plate 65222
shows BOTH lib stars at normal brightness (no field-wide dip). Star
at normal brightness on 3 of 3 faint nights. Disposition
REJECTED_ARTIFACT. Full record: runs/2026-12-26-stage52-top5/REPORT.md.
