# Candidate dossier for adversarial critique

Dossier file: lpv_cyg_1714_period_changer_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: N033300071466 (field cyg, local_id 1714) - LPV period_changer

**Claim under critique:** secular period change: era-split Lomb-Scargle periods 91.0 d (era 1) vs 80.2 d (era 2), a 12.6% change at 21.0 sigma (era split on the series-demeaned curve: changer verdict survives).

## 1. Target identity
- Refcat text: N033300071466; APASS ref number 11033300071466; local_id 1714 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.82023 deg, Dec 39.84690 deg.
- APASS stdmag 15.47, color 2.97 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5024; measured detections (`magcal_magdep` finite): 271; non-detection (limiting-mag) rows: 4753.
- Time span of surviving detections: 1902.49 to 1973.58.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 179 of 271 detections rejected (66.1%).
- Separation > 15 arcsec from mean position: 5 rejected.
- SUSPECTED_DEFECT: 6 rejected.
- Surviving detections: 81 (detection rejection rate 70.1%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.600 mag; MAD 0.506; robust sigma 0.750; IQR 1.349; full range 10.85 to 15.48.
- Excess scatter vs the cyg field noise model: 2.33x; reduced chi-square 37.9 on 19 error-bearing points; Stetson J 1.17.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 91.1 +/- 0.3 d, power 0.326, Baluev FAP 1.14e-04; folded amplitude 2.32 mag (12-bin median range).
- Era split at 1948.7: era 1 period 91.0 +/- 0.4 d (n=41, 46 yr); era 2 period 80.2 +/- 0.3 d (n=40, 24 yr); delta 10.8 d = 12.6% at 21.0 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): FIRES.
- Century trend (context, not the claim): -1.88 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 91.1 d, power 0.274, FAP 1.78e-03; series-explained verdict: False. Per-series medians: dny: 13.54 (n=8); i: 14.61 (n=5); ir: 14.54 (n=14); j: 14.48 (n=31); mc: 14.75 (n=14).
- Era split on the demeaned curve: era 1 91.0 d (FAP 6.0e-03), era 2 80.7 d (FAP 2.5e-02); changer verdict on demeaned data: True.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1924.44 (1924-06-11) | 11.51 | nan | i 43623 | exp 6104 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1932.69 (1932-09-10) | 10.85 | nan | i 51341 | exp 8476 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD | brightest survivor
| 1945.85 (1945-11-07) | 12.50 | nan | ir 8209 | exp 14806 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 15.24 | nan | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.69 (1953-09-10) | 15.31 | nan | j 4500 | exp 18257 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 15.41 | nan | j 4514 | exp 18262 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 12.76 | nan | j 4519 | exp 18266 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 15.48 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | faintest survivor
| 1953.76 (1953-10-04) | 15.36 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1973.58 (1973-07-31) | 12.63 | nan | dny 332 | exp 18670 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1902.84 (1902-11-02) | 14.61 | 0.142 | i 29486 | exp 573 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1927.60 (1927-08-06) | 14.85 | nan | mc 22626 | exp 6895 | class -- | UNCERTAIN_CATALOG_MAG |
| 1928.86 (1928-11-09) | 14.62 | 0.151 | md 23800 | exp 7284 | class -- | UNCERTAIN_CATALOG_MAG |
| 1934.51 (1934-07-05) | 14.83 | 0.182 | rl 203 | exp 8878 | class -- | UNCERTAIN_CATALOG_MAG |
| 1945.60 (1945-08-09) | 14.60 | nan | j 409 | exp 14387 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION |
| 1947.61 (1947-08-12) | 14.56 | nan | j 1659 | exp 15607 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.67 (1953-09-02) | 14.41 | nan | j 4465 | exp 18246 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.69 (1953-09-10) | 14.46 | nan | j 4499 | exp 18256 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.93 (1953-12-07) | 14.82 | nan | j 4700 | exp 18351 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1963.47 (1963-06-20) | 14.41 | 0.088 | mc 38833 | exp 18579 | class -- | UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 8476, i 51341, 1932-09-10, mag 10.85): cutout `cutouts/08476_i51341m0s0.fits`, 835x835 px; central 11x11 median 2558.0, border median 2565.0, peak near center 2849.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 18273): no cutout available.

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [-0.26, 0.03, -0.18, 0.33, -0.02].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 2; their deviations from their own median on those plates (mag, positive = brighter): [0.3, 0.58].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: ZTF J201917.52+395127.6 (type SR, period 39.35 d) at 40 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N0333000108261 at 30.0 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.97; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 36 variable candidates period-searched; 29 with FAP < 0.01; this source's classification: candidate_new_lpv, period changer.

