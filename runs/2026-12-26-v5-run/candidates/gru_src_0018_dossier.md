# DASCH v5 candidate dossier: gru_src_0018

- Star: APASS_J223706.0-492519 (field gru, src_0018, batch 2026-12-23-dimming-batch7)
- Position: RA 339.27510, Dec -49.42197; catalog mag 12.74, catalog color 0.60
- Baseline (median of series baselines): 12.512 mag; pooled sigma0 0.155

## Channel 1 result (locked v5, T1 from thresholds_locked.json)
- Raw S1* = 63.237; gated S1 = 63.237; T1 = 12.575
- Best series am, window 1940.75 to 1950.75 (W = 10 yr): 26 faint nights of 109 (f = 0.24), null rate p0 = 0.010
- Median anomalous-night residual: 0.75 mag
- Anomalous nights (decimal year, residual mag):
  - 1941.425, +0.88
  - 1941.542, +0.80
  - 1941.553, +0.77
  - 1942.630, +0.68
  - 1943.406, +0.70
  - 1943.436, +0.72
  - 1943.576, +0.66
  - 1943.652, +0.90
  - 1944.467, +0.96
  - 1944.497, +0.66
  - 1944.606, +0.86
  - 1944.625, +0.66
  - 1944.639, +0.69
  - 1944.650, +0.84
  - 1944.688, +0.77
  - 1944.852, +0.84
  - 1944.926, +0.95
  - 1945.430, +0.70
  - 1945.660, +0.68
  - 1945.775, +0.72
  - 1945.778, +0.68
  - 1946.652, +0.92
  - 1947.602, +0.71
  - 1947.772, +0.76
  - 1948.383, +0.85
  - 1948.576, +0.73

## Neighbor gate
- Status: PASS (color tier +-0.25); tested anomalous nights: 26; fraction plate-affected: 0.00
- Cross-series label: CONFIRMED_MULTI

## Stage 5.1 triage (cache-only, 2026-12-26)
- ruwe: {"status": "RUN", "ruwe": 3.048, "gaia_source_id": "6516964400337837056", "phot_g_mean_mag": 11.9997, "bp_rp": 0.77445, "flag_HIGH_RUWE": true}
- blend: {"status": "RUN", "n_hits": 0, "hits": [], "flag_BLENDED_APERTURE": false, "note": "reference-catalog (APASS) neighbors, cache-only"}
- known_variable: {"status": "NOT_RUN", "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog at large; fetching out of scope (December)"}
- edge_batch: {"status": "RUN", "n_anom_plates": 26, "n_unique_platenums": 26, "top_platenum": 21721, "top_single_share": 0.038461538461538464, "top_run10_share": 0.07692307692307693, "flag": false}
- plate_radius: {"status": "NOT_RUN", "reason": "no plate geometry (centers/radii) in cache"}
- color_slope: {"status": "RUN", "n_points": 229, "n_neighbors": 10, "slope_mag_per_mag": -0.01899977042194862, "pred_resid_at_target_color": -0.006703054694689216, "target_resid_median": 0.747652530670166, "flag": false}
- Positive flags: ['HIGH_RUWE']
- January queue priority: 1_CONFIRMED_MULTI_PASS

## Cross-series corroboration matrix
| series | nights in window | faint | median resid | max resid |
|---|---|---|---|---|
| am | 109 | 26 | +0.04 | +0.96 |
| ax | 26 | 0 | -0.05 | +0.13 |
| b | 45 | 0 | +0.01 | +0.27 |
| mf | 7 | 1 | -0.08 | +0.36 |
| rb | 92 | 2 | -0.02 | +0.70 |

## Null hypotheses to kill in January (Stage 5.2/5.3)
- Emulsion / plate-series zero-point shift in the best series (plate-image blink vs color-matched neighbors).
- Aperture blend: a neighbor brightening/fading inside the plate aperture (blend check above is catalog-only).
- Known variable class (VSX/GCVS cross-match NOT_RUN in December; required before any claim).
- Plate defects concentrated in one platenum run (concentration check above; plate images decide).

## Disposition: AMBIGUOUS_HOLD
unresolved after automated triage (see flags/labels).

No discovery or confirmed-fade claim is made by this dossier. Plate-image inspection (Stage 5.2, January, <= 150 Starglass requests, separate approval) and independent Davey + Neon critique (Stage 5.3) come first; any claim requires Alex's explicit call.

## Stage 5.2 plate inspection (2026-12-26) - REJECTED_ARTIFACT (blend)

Cutouts (series am): faint 21721 (1941.425), 23844 (1944.467), 26404
(1947.602); brackets 21061 (1940.745), 28065 (1950.761). The image at
the catalog position is a merged pair on every usable plate: this
star (stdmag 12.7) and a stdmag 12.8 neighbour ~36 arcsec north,
images touching on the coarse am patrol plates; target axis ratio
~2.0-2.4 vs witness median 1.1-1.5. Aperture flux at the position
reads +0.4 to +1.0 mag fainter on faint plates vs brackets, i.e. the
merged pair's combined-light photometry moving on the one series
where the pair merges; series b (45 window nights, 0 faint) and ax
(26, 0 faint) show no fade, contradicting a star-level event.
Escalation bar (no blend) fails; disposition REJECTED_ARTIFACT.
Full record: runs/2026-12-26-stage52-top5/REPORT.md.
