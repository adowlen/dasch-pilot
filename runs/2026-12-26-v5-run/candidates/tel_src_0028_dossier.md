# DASCH v5 candidate dossier: tel_src_0028

- Star: APASS_J200644.8-544918 (field tel, src_0028, batch 2026-12-23-dimming-batch12)
- Position: RA 301.68686, Dec -54.82173; catalog mag 13.94, catalog color 1.60
- Baseline (median of series baselines): 13.775 mag; pooled sigma0 0.174

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 19.317; gated S1 = 19.317; T1 = 12.575
- Best series rb, window 1946.25 to 1951.25 (W = 5 yr): 6 faint nights of 22 (f = 0.27), null rate p0 = 0.006
- Median anomalous-night residual: 0.43 mag
- Anomalous nights (decimal year, residual mag):
  - 1946.403, +0.37
  - 1949.269, +0.45
  - 1949.334, +0.41
  - 1949.638, +0.44
  - 1950.679, +0.39
  - 1950.764, +0.64

## Neighbor gate
- Status: PASS (color tier +-0.5); tested anomalous nights: 6; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 1.282, "gaia_source_id": "6472911990231556096", "phot_g_mean_mag": 11.156301, "bp_rp": 2.478305, "flag_HIGH_RUWE": false}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 6, "n_unique_platenums": 6, "top_platenum": 14410, "top_single_share": 0.16666666666666666, "top_run10_share": 0.16666666666666666, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 51, "n_neighbors": 10, "slope_mag_per_mag": 0.16056634932449407, "pred_resid_at_target_color": 0.13975257054257645, "target_resid_median": 0.4274625778198242, "flag": false}
- Positive flags: none
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 54 | 4 | +0.07 | +0.64 |
| ax | 3 | 0 | +0.23 | +0.30 |
| b | 8 | 0 | -0.12 | +0.06 |
| mf | 21 | 0 | +0.01 | +0.22 |
| rb | 22 | 6 | +0.10 | +0.64 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: ESCALATE_TO_ALEX
gate PASS, CONFIRMED_MULTI, no positive triage flag (NOT_RUN checks noted; January plate inspection is the next gate).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.

## Cross-match note (2026-12-26, Davey)

Known-variable cross-match (VSX / GCVS / SIMBAD cone search on the dossier position; full table in runs/2026-12-26-v5-run/crossmatch_known_variables.md): this star is a catalogued variable. VSX lists ASASSN-V J200644.86-544918.3 at 0.16 arcsec, type L (slow irregular variable), range 11.91 (max) to 12.56 (min) mag in V, no period given. SIMBAD lists the same object as 2MASS J20064486-5449183 with object type LP* (long-period variable) at 0.01 arcsec. GCVS has no entry. Verdict: KNOWN_VARIABLE. This annotation does not change the disposition above; it is recorded for the January Stage 5.2/5.3 review.
