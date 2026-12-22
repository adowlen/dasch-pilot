# Candidate dossier for adversarial critique

Dossier file: src_052_eruption_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: APASS_J084013.4+194644 (local_id 52)

**Claims under critique** (eruption):
- eruption: 2 points on 2 plates, max +3.85 mag above median, 1934.05-1934.33

## 1. Target identity
- Refcat text: APASS_J084013.4+194644; APASS ref number 408401341194644; local_id 52 in the RY Cnc field session (field center V* RY Cnc; refcat extract 517 sources).
- Coordinates (APASS): RA 130.05604 deg, Dec 19.77882 deg.
- APASS stdmag 14.32, color 1.12.
- Data: DASCH DR7 via daschlab 1.1.2, fetched 2026-12-21, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 3632; measured detections (`magcal_magdep` finite): 529; non-detection (limiting-mag) rows: 3103.
- Time span of surviving detections: 1894.15 to 1986.17.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 230 of 529 detections rejected (43.5%).
- Separation > 15 arcsec from mean position: 4 rejected.
- SUSPECTED_DEFECT: 24 rejected.
- Surviving detections: 271 (detection rejection rate 48.8%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics
- Median 14.315 mag; MAD 0.073; robust sigma 0.109; IQR 0.143; full range 9.45 to 14.76.
- Field noise model at this magnitude: expected sigma 0.114; excess scatter 0.95x.
- Chi-square vs constant: reduced chi2 1.6 on 43 error-bearing points (of 271 survivors).
- Stetson J 0.06, K 0.34 on 102 pairs <= 5 d apart.
- Not run (not a scatter candidate).
- Trends: all plates -0.01 mag/century; without meteor plates -0.01 mag/century (95% CI -0.09 to +0.05).

## 5. Deviant points
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1934.05 (1934-01-18) | 13.25 | nan | i 52616 | exp 7025 | class -- | 8388736 | eruption group point
| 1934.33 (1934-05-02) | 10.46 | nan | i 52738 | exp 7234 | class -- | 8388736 | eruption group point

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1934.05 (1934-01-18) | 14.47 | nan | ma 3430 | exp 7019 | class -- | 268451840 |
| 1934.05 (1934-01-18) | 14.25 | nan | i 52617 | exp 7030 | class -- | 128 |
| 1934.20 (1934-03-16) | 14.35 | nan | rh 5820 | exp 7178 | class -- | 0 |
| 1935.03 (1935-01-13) | 14.59 | nan | rh 6408 | exp 7308 | class -- | 0 |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every deviant plate is in the table above.

## 6. Plate cutouts
- exp 7025 (i 52616, 1934-01-18): cutout `cutouts/07025_i52616m0s0.fits`, 835x835 px; central 11x11 median 5443.0, border median 4154.0, peak near center 6018.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- exp 7234 (i 52738, 1934-05-02): cutout `cutouts/07234_i52738m1s0.fits`, 835x835 px; central 11x11 median 4713.0, border median 4649.0, peak near center 4923.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J084006.1+195015 (local_id 20): median 14.881, robust sigma 0.098; points on this candidate's deviant plates: 0; their deviations from their own median on those plates (mag, positive = brighter): [].
- APASS_J083919.4+195959 (local_id 388): median 14.507, robust sigma 0.104; points on this candidate's deviant plates: 0; their deviations from their own median on those plates (mag, positive = brighter): [].

## 8. Catalog cross-match
- VSX cross-match attempt failed: HTTPError('404 Client Error: Not Found for url: https://vizier.cds.unistra.fr/viz-bin/votable')
- Nearest refcat neighbor: N231222016494 at 49.6 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate color (APASS) 1.12; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Screen population: 517 refcat sources fetched; 119 with >= 20 surviving detections got statistics; 75 with >= 100 surviving detections were candidate-eligible.
- eruption: rank 1 of 4 candidates.

