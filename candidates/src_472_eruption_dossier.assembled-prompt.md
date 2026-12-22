# Candidate dossier for adversarial critique

Dossier file: src_472_eruption_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: APASS_J083919.7+200311 (local_id 472)

**Claims under critique** (eruption):
- eruption: 6 points on 6 plates, max +1.23 mag above median, 1971.00-1972.19

## 1. Target identity
- Refcat text: APASS_J083919.7+200311; APASS ref number 408391971200311; local_id 472 in the RY Cnc field session (field center V* RY Cnc; refcat extract 517 sources).
- Coordinates (APASS): RA 129.83219 deg, Dec 20.05298 deg.
- APASS stdmag 10.15, color -89.84.
- Data: DASCH DR7 via daschlab 1.1.2, fetched 2026-12-21, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 3981; measured detections (`magcal_magdep` finite): 3437; non-detection (limiting-mag) rows: 544.
- Time span of surviving detections: 1886.06 to 1989.92.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 980 of 3437 detections rejected (28.5%).
- Separation > 15 arcsec from mean position: 110 rejected.
- SUSPECTED_DEFECT: 147 rejected.
- Surviving detections: 2200 (detection rejection rate 36.0%). Meteor-series points among survivors: 452.

## 4. Post-cut statistics
- Median 10.243 mag; MAD 0.098; robust sigma 0.145; IQR 0.195; full range 8.98 to 10.92.
- Field noise model at this magnitude: expected sigma 0.109; excess scatter 1.33x.
- Chi-square vs constant: reduced chi2 1.9 on 1212 error-bearing points (of 2200 survivors).
- Stetson J 0.31, K 0.66 on 1353 pairs <= 5 d apart.
- Not run (not a scatter candidate).
- Trends: all plates -0.14 mag/century; without meteor plates -0.12 mag/century (95% CI -0.16 to -0.09).

## 5. Deviant points
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1971.00 (1970-12-31) | 9.14 | nan | dnr 263 | exp 13060 | class -- | 524416 | eruption group point
| 1971.98 (1971-12-23) | 9.24 | nan | dnr 306 | exp 13069 | class -- | 524416 | eruption group point
| 1972.03 (1972-01-13) | 9.01 | nan | dnr 308 | exp 13072 | class -- | 524416 | eruption group point
| 1972.10 (1972-02-06) | 9.14 | nan | dnr 311 | exp 13081 | class -- | 524416 | eruption group point
| 1972.12 (1972-02-12) | 9.21 | nan | dnr 319 | exp 13086 | class -- | 524416 | eruption group point
| 1972.19 (1972-03-09) | 9.03 | 0.233 | dnr 320 | exp 13093 | class -- | 524416 | eruption group point

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1971.00 (1970-12-31) | 10.16 | nan | dnb 352 | exp 13061 | class -- | 524288 |
| 1971.04 (1971-01-16) | 10.41 | 0.129 | ir 12503 | exp 13062 | class -- | 524288 |
| 1971.04 (1971-01-16) | 10.32 | 0.129 | ir 12505 | exp 13064 | class -- | 524288 |
| 1972.03 (1972-01-13) | 10.11 | 0.122 | dnb 397 | exp 13073 | class -- | 524416 |
| 1972.10 (1972-02-05) | 10.31 | 0.187 | ir 12513 | exp 13079 | class -- | 524288 |
| 1972.10 (1972-02-06) | 10.10 | 0.161 | dnb 400 | exp 13082 | class -- | 524288 |
| 1972.10 (1972-02-07) | 10.26 | 0.213 | ir 12514 | exp 13084 | class -- | 524288 |
| 1972.12 (1972-02-12) | 10.24 | 0.108 | dnb 409 | exp 13087 | class -- | 524288 |
| 1972.19 (1972-03-09) | 10.15 | 0.199 | dnb 410 | exp 13091 | class -- | 524288 |
| 1972.80 (1972-10-18) | 10.43 | nan | ir 12545 | exp 13096 | class -- | 524288 |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every deviant plate is in the table above.

## 6. Plate cutouts
- exp 13060 (dnr 263, 1970-12-31): cutout `cutouts/13060_dnr00263m0s0.fits`, 835x835 px; central 11x11 median 5593.0, border median 4671.0, peak near center 6108.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- exp 13069 (dnr 306, 1971-12-23): cutout `cutouts/13069_dnr00306m0s0.fits`, 835x835 px; central 11x11 median 4508.0, border median 4433.0, peak near center 4891.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- N231222017076 (local_id 323): median 9.728, robust sigma 0.084; points on this candidate's deviant plates: 1; their deviations from their own median on those plates (mag, positive = brighter): [0.38].
- APASS_J083959.1+194008 (local_id 154): median 10.196, robust sigma 0.091; points on this candidate's deviant plates: 6; their deviations from their own median on those plates (mag, positive = brighter): [0.04, -0.09, -0.04, -0.09, -0.0, -0.07].

## 8. Catalog cross-match
- VSX cross-match attempt failed: HTTPError('404 Client Error: Not Found for url: https://vizier.cds.unistra.fr/viz-bin/votable')
- Nearest refcat neighbor: N231222011343 at 15.9 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate color (APASS) -89.84; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Screen population: 517 refcat sources fetched; 119 with >= 20 surviving detections got statistics; 75 with >= 100 surviving detections were candidate-eligible.
- eruption: rank 4 of 4 candidates.

