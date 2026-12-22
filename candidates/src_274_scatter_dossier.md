# Candidate Dossier: T139800271 (local_id 274)

**Claims under critique** (scatter):
- high scatter: robust sigma 0.224 mag = 2.05x the field noise model at this magnitude; chi2_red 3.1 on 166 error-bearing points; Stetson J 0.04

## 1. Target identity
- Refcat text: T139800271; APASS ref number 5139800271; local_id 274 in the RY Cnc field session (field center V* RY Cnc; refcat extract 517 sources).
- Coordinates (APASS): RA 130.02673 deg, Dec 20.00801 deg.
- APASS stdmag 7.62, color 1.14.
- Data: DASCH DR7 via daschlab 1.1.2, fetched 2026-12-21, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 4181; measured detections (`magcal_magdep` finite): 3132; non-detection (limiting-mag) rows: 1049.
- Time span of surviving detections: 1899.30 to 1989.34.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 2669 of 3132 detections rejected (85.2%).
- Separation > 15 arcsec from mean position: 15 rejected.
- SUSPECTED_DEFECT: 118 rejected.
- Surviving detections: 330 (detection rejection rate 89.5%). Meteor-series points among survivors: 161.

## 4. Post-cut statistics
- Median 8.507 mag; MAD 0.151; robust sigma 0.224; IQR 0.331; full range 7.80 to 9.89.
- Field noise model at this magnitude: expected sigma 0.109; excess scatter 2.05x.
- Chi-square vs constant: reduced chi2 3.1 on 166 error-bearing points (of 330 survivors).
- Stetson J 0.04, K 0.75 on 70 pairs <= 5 d apart.
- Lomb-Scargle on surviving points: strongest period 64.2 d (0.18 yr), power 0.074, analytic FAP 7.31e-03. (Periods searched: 30 d to ~82 yr.)
- Trends: all plates +0.10 mag/century; without meteor plates -0.21 mag/century (95% CI -0.41 to -0.03).

## 5. Deviant points
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1906.07 (1906-01-27) | 9.30 | nan | ac 7215 | exp 1382 | class -- | 8912896 | largest |residual| (scatter claim)
| 1908.94 (1908-12-09) | 9.35 | nan | ac 10017 | exp 1887 | class -- | 268959744 | largest |residual| (scatter claim)
| 1916.89 (1916-11-21) | 9.66 | nan | ac 18206 | exp 3418 | class -- | 524416 | largest |residual| (scatter claim)
| 1927.77 (1927-10-07) | 9.24 | 0.163 | ay 1700 | exp 5669 | class -- | 268959872 | largest |residual| (scatter claim)
| 1930.89 (1930-11-23) | 7.80 | nan | ai 28696 | exp 6312 | class -- | 524288 | largest |residual| (scatter claim)
| 1942.31 (1942-04-23) | 9.81 | nan | fa 6533 | exp -1 | class ? | 268959744 | largest |residual| (scatter claim)
| 1975.92 (1975-12-04) | 9.89 | 0.223 | dnr 732 | exp 13148 | class -- | 524416 | largest |residual| (scatter claim)
| 1976.18 (1976-03-08) | 9.46 | 0.209 | dnr 766 | exp 13159 | class -- | 67633280 | largest |residual| (scatter claim)

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |
|---|---|---|---|---|---|---|
| 1905.40 (1905-05-27) | 8.42 | nan | am 3563 | exp 1276 | class -- | 67633152 |
| 1906.16 (1906-03-01) | 8.60 | nan | ai 4807 | exp 1415 | class -- | 67633152 |
| 1908.32 (1908-04-26) | 8.33 | 0.117 | am 5410 | exp 1830 | class -- | 524288 |
| 1909.06 (1909-01-21) | 8.43 | 0.120 | ac 10167 | exp 1919 | class -- | 524288 |
| 1916.78 (1916-10-12) | 8.79 | nan | ac 18009 | exp 3396 | class -- | 524416 |
| 1916.89 (1916-11-22) | 8.43 | nan | ai 15358 | exp 3421 | class -- | 524288 |
| 1927.26 (1927-04-07) | 8.49 | 0.094 | ay 1423 | exp 5634 | class -- | 67633152 |
| 1927.81 (1927-10-25) | 8.35 | 0.142 | ay 1764 | exp 5681 | class -- | 336068608 |
| 1930.81 (1930-10-23) | 8.74 | nan | ac 28733 | exp 6294 | class -- | 524288 |
| 1930.92 (1930-12-02) | 8.69 | nan | ai 28721 | exp 6322 | class -- | 67633152 |
| 1942.27 (1942-04-10) | 8.39 | 0.122 | rb 11415 | exp 9660 | class -- | 524288 |
| 1943.98 (1943-12-22) | 8.67 | 0.155 | ax 4252 | exp 9957 | class -- | 67633152 |
| 1949.80 (1949-10-18) | 8.81 | 0.138 | ai 42282 | exp 11266 | class -- | 67633152 |
| 1976.00 (1976-01-02) | 8.22 | 0.131 | dnb 1226 | exp 13151 | class -- | 524288 |
| 1976.30 (1976-04-18) | 8.57 | 0.103 | dnb 1361 | exp 13162 | class -- | 524288 |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every deviant plate is in the table above.

## 6. Plate cutouts
- Not attempted for this dossier in this run (cutouts were fetched for the top dossiers only); plate references are in the deviant-points table.

## 7. Comparison stars
- APASS_J083909.1+193533 (local_id 493): median 9.194, robust sigma 0.095; points on this candidate's deviant plates: 7; their deviations from their own median on those plates (mag, positive = brighter): [-0.05, 0.06, -0.02, 0.04, -0.06, 0.1, 0.4].
- APASS_J084023.5+195006 (local_id 94): median 8.911, robust sigma 0.106; points on this candidate's deviant plates: 7; their deviations from their own median on those plates (mag, positive = brighter): [-0.19, -0.04, 0.08, 0.05, -0.61, -0.14, 0.1].

## 8. Catalog cross-match
- VSX cross-match attempt failed: HTTPError('404 Client Error: Not Found for url: https://vizier.cds.unistra.fr/viz-bin/votable')
- Nearest refcat neighbor: N231222016996 at 54.0 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate color (APASS) 1.14; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Screen population: 517 refcat sources fetched; 119 with >= 20 surviving detections got statistics; 75 with >= 100 surviving detections were candidate-eligible.
- scatter: rank 1 of 1 candidates.

