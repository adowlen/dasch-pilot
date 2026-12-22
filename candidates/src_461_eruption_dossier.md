# Candidate Dossier: APASS_J083920.2+193552 (local_id 461)

**Claims under critique** (eruption):
- eruption: 2 points on 2 plates, max +2.86 mag above median, 1934.03-1934.06

## 1. Target identity
- Refcat text: APASS_J083920.2+193552; APASS ref number 408392021193552; local_id 461 in the RY Cnc field session (field center V* RY Cnc; refcat extract 517 sources).
- Coordinates (APASS): RA 129.83415 deg, Dec 19.59784 deg.
- APASS stdmag 15.10, color 0.20.
- Data: DASCH DR7 via daschlab 1.1.2, fetched 2026-12-21, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 3624; measured detections (`magcal_magdep` finite): 292; non-detection (limiting-mag) rows: 3332.
- Time span of surviving detections: 1894.08 to 1978.27.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 154 of 292 detections rejected (52.7%).
- Separation > 15 arcsec from mean position: 0 rejected.
- SUSPECTED_DEFECT: 15 rejected.
- Surviving detections: 123 (detection rejection rate 57.9%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics
- Median 15.097 mag; MAD 0.072; robust sigma 0.106; IQR 0.147; full range 12.24 to 15.52.
- Field noise model at this magnitude: expected sigma 0.118; excess scatter 0.90x.
- Chi-square vs constant: reduced chi2 50.3 on 27 error-bearing points (of 123 survivors).
- Stetson J 0.31, K 0.41 on 27 pairs <= 5 d apart.
- Not run (not a scatter candidate).
- Trends: all plates +0.13 mag/century; without meteor plates +0.13 mag/century (95% CI +0.00 to +0.30).

## 5. Deviant points
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1934.03 (1934-01-12) | 12.94 | 0.115 | i 52582 | exp 7000 | class -- | 8388736 | eruption group point
| 1934.06 (1934-01-22) | 12.24 | 0.093 | i 52654 | exp 7053 | class -- | 8388736 | eruption group point

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1933.88 (1933-11-16) | 15.07 | 0.072 | ma 3326 | exp 6955 | class -- | 0 |
| 1934.05 (1934-01-18) | 14.98 | 0.104 | ma 3430 | exp 7019 | class -- | 0 |
| 1934.11 (1934-02-10) | 15.17 | 0.088 | ma 3539 | exp 7111 | class -- | 0 |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every deviant plate is in the table above.

## 6. Plate cutouts
- Not attempted for this dossier in this run (cutouts were fetched for the top dossiers only); plate references are in the deviant-points table.

## 7. Comparison stars
- APASS_J084011.5+195217 (local_id 50): median 15.078, robust sigma 0.095; points on this candidate's deviant plates: 0; their deviations from their own median on those plates (mag, positive = brighter): [].
- APASS_J084006.1+195015 (local_id 20): median 14.881, robust sigma 0.098; points on this candidate's deviant plates: 0; their deviations from their own median on those plates (mag, positive = brighter): [].

## 8. Catalog cross-match
- VSX cross-match attempt failed: HTTPError('404 Client Error: Not Found for url: https://vizier.cds.unistra.fr/viz-bin/votable')
- Nearest refcat neighbor: N23122205308 at 44.9 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate color (APASS) 0.20; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Screen population: 517 refcat sources fetched; 119 with >= 20 surviving detections got statistics; 75 with >= 100 surviving detections were candidate-eligible.
- eruption: rank 3 of 4 candidates.

