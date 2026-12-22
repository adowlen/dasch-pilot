# Candidate Dossier: T139508061 (local_id 184)

**Claims under critique** (faint_episode):
- faint episode: 2 points on 2 plates, max 1.88 mag below median, 1932.92-1932.92

## 1. Target identity
- Refcat text: T139508061; APASS ref number 5139508061; local_id 184 in the RY Cnc field session (field center V* RY Cnc; refcat extract 517 sources).
- Coordinates (APASS): RA 130.04770 deg, Dec 19.97128 deg.
- APASS stdmag 6.61, color 0.03.
- Data: DASCH DR7 via daschlab 1.1.2, fetched 2026-12-21, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 4512; measured detections (`magcal_magdep` finite): 4350; non-detection (limiting-mag) rows: 162.
- Time span of surviving detections: 1901.37 to 1987.06.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 4156 of 4350 detections rejected (95.5%).
- Separation > 15 arcsec from mean position: 31 rejected.
- SUSPECTED_DEFECT: 60 rejected.
- Surviving detections: 103 (detection rejection rate 97.6%). Meteor-series points among survivors: 49.

## 4. Post-cut statistics
- Median 8.117 mag; MAD 0.178; robust sigma 0.264; IQR 0.356; full range 7.55 to 9.99.
- Field noise model at this magnitude: expected sigma 0.109; excess scatter 2.41x.
- Chi-square vs constant: reduced chi2 1.5 on 44 error-bearing points (of 103 survivors).
- Stetson J 1.58, K 0.72 on 7 pairs <= 5 d apart.
- Not run (not a scatter candidate).
- Trends: all plates -0.08 mag/century; without meteor plates -0.30 mag/century (95% CI -0.56 to +0.03).

## 5. Deviant points
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1932.92 (1932-12-01) | 9.99 | nan | h 3971 | exp 6779 | class -- | 524416 | faint-episode point
| 1932.92 (1932-12-01) | 9.68 | nan | h 3972 | exp 6781 | class -- | 8913024 | faint-episode point

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1932.13 (1932-02-16) | 7.87 | 0.122 | ac 29913 | exp 6623 | class -- | 524288 |
| 1933.02 (1933-01-08) | 8.05 | 0.118 | ac 30884 | exp 6818 | class -- | 524288 |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every deviant plate is in the table above.

## 6. Plate cutouts
- Not attempted for this dossier in this run (cutouts were fetched for the top dossiers only); plate references are in the deviant-points table.

## 7. Comparison stars
- APASS_J083906.1+194037 (local_id 423): median 8.552, robust sigma 0.195; points on this candidate's deviant plates: 0; their deviations from their own median on those plates (mag, positive = brighter): [].
- T139526051 (local_id 353): median 8.424, robust sigma 0.215; points on this candidate's deviant plates: 0; their deviations from their own median on those plates (mag, positive = brighter): [].

## 8. Catalog cross-match
- VSX cross-match attempt failed: HTTPError('404 Client Error: Not Found for url: https://vizier.cds.unistra.fr/viz-bin/votable')
- Nearest refcat neighbor: N231222016742 at 44.5 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate color (APASS) 0.03; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Screen population: 517 refcat sources fetched; 119 with >= 20 surviving detections got statistics; 75 with >= 100 surviving detections were candidate-eligible.
- faint_episode: rank 1 of 1 candidates.

