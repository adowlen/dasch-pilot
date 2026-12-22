# Candidate Dossier: N0331100417 (field cyg, local_id 1499) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 163.8 d, folded amplitude 0.73 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N0331100417; APASS ref number 110331100417; local_id 1499 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.97459 deg, Dec 40.19142 deg.
- APASS stdmag 14.95, color 2.15 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 4979; measured detections (`magcal_magdep` finite): 331; non-detection (limiting-mag) rows: 4648.
- Time span of surviving detections: 1893.58 to 1987.52.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 152 of 331 detections rejected (45.9%).
- Separation > 15 arcsec from mean position: 1 rejected.
- SUSPECTED_DEFECT: 17 rejected.
- Surviving detections: 161 (detection rejection rate 51.4%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.610 mag; MAD 0.222; robust sigma 0.330; IQR 0.475; full range 13.50 to 17.59.
- Excess scatter vs the cyg field noise model: 1.02x; reduced chi-square 16.4 on 43 error-bearing points; Stetson J 1.68.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 163.8 +/- 1.7 d, power 0.207, Baluev FAP 1.12e-05; folded amplitude 0.73 mag (12-bin median range).
- Era split at 1945.6: era 1 period 285.3 +/- 3.6 d (n=81, 52 yr); era 2 period 198.5 +/- 6.7 d (n=80, 41 yr); delta 86.8 d = 35.9% at 11.4 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): FIRES.
- Century trend (context, not the claim): -0.02 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 163.8 d, power 0.194, FAP 3.87e-05; series-explained verdict: False. Per-series medians: i: 14.67 (n=9); ir: 14.70 (n=15); j: 14.62 (n=60); mc: 14.63 (n=32); md: 14.64 (n=8); rh: 14.41 (n=15); rl: 14.46 (n=13).
- Era split on the demeaned curve: era 1 125.1 d (FAP 1.3e-01), era 2 198.5 d (FAP 9.7e-04); changer verdict on demeaned data: False.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1946.54 (1946-07-16) | 17.59 | nan | mc 34672 | exp 14941 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | faintest survivor
| 1948.51 (1948-07-04) | 13.67 | 0.118 | rh 14526 | exp 16191 | class -- | UNCERTAIN_CATALOG_MAG |
| 1949.67 (1949-09-02) | 17.44 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1951.64 (1951-08-23) | 13.50 | nan | rh 15722 | exp 17747 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_DRAD+LARGE_SMOOTHING_CORRECTION | brightest survivor
| 1953.60 (1953-08-06) | 16.84 | 0.118 | j 4372 | exp 18176 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.60 (1953-08-06) | 16.97 | nan | j 4373 | exp 18177 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 17.02 | nan | j 4420 | exp 18229 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.53 | nan | j 4557 | exp 18272 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.63 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.76 (1953-10-04) | 13.60 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1945.60 (1945-08-09) | 14.64 | nan | j 409 | exp 14387 | class -- | UNCERTAIN_CATALOG_MAG |
| 1946.88 (1946-11-19) | 14.60 | 0.103 | ir 9441 | exp 15397 | class -- | UNCERTAIN_CATALOG_MAG |
| 1947.79 (1947-10-16) | 14.57 | 0.130 | ir 10311 | exp 15941 | class -- | UNCERTAIN_CATALOG_MAG |
| 1948.52 (1948-07-10) | 14.41 | nan | rh 14535 | exp 16200 | class -- | UNCERTAIN_CATALOG_MAG |
| 1948.57 (1948-07-25) | 14.42 | 0.104 | ir 10609 | exp 16215 | class -- | UNCERTAIN_DATE+UNCERTAIN_CATALOG_MAG |
| 1950.52 (1950-07-08) | 14.31 | nan | j 3552 | exp 17165 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION |
| 1951.52 (1951-07-08) | 14.71 | nan | mc 37079 | exp 17616 | class -- | UNCERTAIN_CATALOG_MAG |
| 1951.64 (1951-08-24) | 14.39 | nan | mc 37113 | exp 17749 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1952.62 (1952-08-15) | 14.81 | nan | mc 37338 | exp 17961 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 14.40 | nan | j 4664 | exp 18328 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 17747, rh 15722, 1951-08-23, mag 13.50): cutout `cutouts/17747_rh15722m0s0.fits`, 835x835 px; central 11x11 median 2440.0, border median 2362.0, peak near center 3022.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 14941, mc 34672, 1946-07-16, mag 17.59): cutout `cutouts/14941_mc34672m0s0.fits`, 835x835 px; central 11x11 median 4292.0, border median 4276.0, peak near center 5039.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 8; their deviations from their own median on those plates (mag, positive = brighter): [-0.11, -0.04, 0.1, -0.12, -0.08, 0.03, 0.33, -0.02].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, 0.0, 0.06, 0.01, -0.02].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2062272463215240320 (type L, period 0.00 d) at 31 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N033110015418 at 18.4 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.15; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 161 vs the screen's recorded 161 (match: True).

- **bflags blend check**: of 161 survivors, BLEND 51, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 39; 51 survivors carry a blend-family bflag, including 3 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 85 points; LS rerun: period 1191.0 d (shift 627.0% vs baseline 163.8 d), power 0.215, FAP 1.99e-02, folded amplitude 0.98 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=116, median 14.69; shallow: n=45, median 14.41; Spearman(mag, lim) = 0.58 (p = 7.2e-16); deep-only LS: period 131.2 d, FAP 1.46e-04, amplitude 1.46 mag on 116 points.
- **All-neighbors check (30 arcsec)**: N033110015418 at 18.4 arcsec (stdmag 18.72); N033110052351 at 20.4 arcsec (stdmag None); N033110052764 at 24.7 arcsec (stdmag None); N033110015017 at 26.3 arcsec (stdmag 14.75, BRIGHTER than target).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 13 source(s) within 30 arcsec. Gaia DR3 2062272458920582016 at 0.1 arcsec, G 13.70, BP-RP 0.99, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463215240704 at 2.6 arcsec, G 19.32, BP-RP 1.33, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463225562752 at 18.1 arcsec, G 20.29, BP-RP 2.06, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463225561984 at 18.4 arcsec, G 16.15, BP-RP 2.09, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

