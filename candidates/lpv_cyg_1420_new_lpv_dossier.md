# Candidate Dossier: N033110015017 (field cyg, local_id 1420) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 1235.1 d, folded amplitude 1.00 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N033110015017; APASS ref number 11033110015017; local_id 1420 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.98136 deg, Dec 40.18626 deg.
- APASS stdmag 14.75, color 2.12 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 4998; measured detections (`magcal_magdep` finite): 696; non-detection (limiting-mag) rows: 4302.
- Time span of surviving detections: 1893.58 to 1986.42.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 277 of 696 detections rejected (39.8%).
- Separation > 15 arcsec from mean position: 52 rejected.
- SUSPECTED_DEFECT: 88 rejected.
- Surviving detections: 279 (detection rejection rate 59.9%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.233 mag; MAD 0.250; robust sigma 0.371; IQR 0.504; full range 12.51 to 17.28.
- Excess scatter vs the cyg field noise model: 1.30x; reduced chi-square 25.4 on 91 error-bearing points; Stetson J 1.18.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 1235.1 +/- 121.5 d, power 0.110, Baluev FAP 2.13e-04; folded amplitude 1.00 mag (12-bin median range).
- Era split at 1946.7: era 1 period 296.3 +/- 2.3 d (n=140, 53 yr); era 2 period 498.9 +/- 34.4 d (n=139, 40 yr); delta 202.6 d = 51.0% at 5.9 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): -0.31 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 163.5 d, power 0.093, FAP 2.69e-03; series-explained verdict: False. Per-series medians: ac: 13.70 (n=23); dnb: 13.99 (n=35); dny: 15.28 (n=6); i: 14.37 (n=20); ir: 14.44 (n=18); j: 14.36 (n=72); mc: 14.42 (n=31); md: 14.44 (n=11); rh: 14.12 (n=31); rl: 14.23 (n=24).
- Era split on the demeaned curve: era 1 176.9 d (FAP 9.2e-01), era 2 497.1 d (FAP 1.7e-02); changer verdict on demeaned data: False.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.110; shuffle best-power mean 0.051, max 0.082; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1904.69 (1904-09-09) | 12.51 | nan | am 3023 | exp 1138 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+CASE_B_BLEND | brightest survivor
| 1906.45 (1906-06-15) | 12.61 | nan | ac 7614 | exp 1623 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1917.70 (1917-09-12) | 13.24 | nan | mf 924 | exp 4300 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD+SXT_BLEND |
| 1946.54 (1946-07-16) | 17.28 | nan | mc 34672 | exp 14941 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | faintest survivor
| 1949.67 (1949-09-02) | 17.17 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1951.65 (1951-08-27) | 12.83 | 0.238 | ac 42097 | exp 17752 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_DATE+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1953.60 (1953-08-06) | 16.67 | nan | j 4373 | exp 18177 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 16.67 | nan | j 4421 | exp 18230 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 16.66 | 0.094 | j 4521 | exp 18268 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.83 (1953-11-01) | 13.19 | nan | j 4650 | exp 18306 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1903.95 (1903-12-15) | 14.48 | nan | i 31271 | exp 962 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1905.33 (1905-05-01) | 14.36 | nan | i 33028 | exp 1319 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1905.77 (1905-10-08) | 14.37 | nan | i 33492 | exp 1484 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1915.23 (1915-03-27) | 14.22 | 0.170 | md 8314 | exp 3596 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1916.72 (1916-09-22) | 14.32 | nan | mc 11229 | exp 4000 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1921.43 (1921-06-05) | 14.47 | 0.204 | mc 17529 | exp 5427 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG |
| 1945.74 (1945-09-27) | 14.25 | nan | rh 13321 | exp 14699 | class -- | UNCERTAIN_CATALOG_MAG |
| 1946.58 (1946-07-30) | 14.04 | nan | md 34720 | exp 14970 | class -- | UNCERTAIN_CATALOG_MAG |
| 1948.61 (1948-08-10) | 14.00 | 0.209 | mc 36063 | exp 16224 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION |
| 1950.43 (1950-06-08) | 14.24 | nan | rh 15336 | exp 17060 | class -- | UNCERTAIN_CATALOG_MAG |
| 1951.64 (1951-08-24) | 14.17 | nan | mc 37113 | exp 17749 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1951.69 (1951-09-10) | 14.11 | nan | rh 15749 | exp 17801 | class -- | UNCERTAIN_CATALOG_MAG |
| 1952.55 (1952-07-19) | 14.32 | nan | ir 11964 | exp 17909 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 14.01 | nan | j 4410 | exp 18223 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 14.17 | nan | j 4489 | exp -1 | class ? | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION |
| 1953.85 (1953-11-09) | 14.22 | 0.185 | j 4664 | exp 18328 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 1138, am 3023, 1904-09-09, mag 12.51): cutout `cutouts/01138_am03023m0s0.fits`, 835x835 px; central 11x11 median 3900.0, border median 3973.0, peak near center 4157.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 14941, mc 34672, 1946-07-16, mag 17.28): cutout `cutouts/14941_mc34672m0s0.fits`, 835x835 px; central 11x11 median 4292.0, border median 4276.0, peak near center 5039.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 6; their deviations from their own median on those plates (mag, positive = brighter): [-0.11, -0.04, -0.12, 0.1, 0.12, -0.01].
- APASS_J202110.4+400205 (local_id 2059): median 14.460, robust sigma 0.122; points on this candidate's extreme plates: 6; their deviations from their own median on those plates (mag, positive = brighter): [-0.11, -0.01, -0.14, 0.07, -0.05, -0.31].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2062272463215240320 (type L, period 0.00 d) at 46 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N0331100417 at 26.3 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.12; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 279 vs the screen's recorded 279 (match: True).

- **bflags blend check**: of 279 survivors, BLEND 116, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 101; 116 survivors carry a blend-family bflag, including 5 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 144 points; LS rerun: period 294.9 d (shift 76.1% vs baseline 1235.1 d), power 0.119, FAP 9.26e-02, folded amplitude 0.45 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=124, median 14.45; shallow: n=155, median 14.06; Spearman(mag, lim) = 0.69 (p = 1.5e-40); deep-only LS: period 107.9 d, FAP 5.34e-03, amplitude 1.23 mag on 124 points.
- **All-neighbors check (30 arcsec)**: N0331100417 at 26.3 arcsec (stdmag 14.95); N033110052351 at 27.3 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 13 source(s) within 30 arcsec. Gaia DR3 2062272463225558272 at 0.1 arcsec, G 13.59, BP-RP 0.92, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463215224064 at 0.9 arcsec, G 16.36, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463224035200 at 7.2 arcsec, G 20.93, BP-RP 1.78, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463219360128 at 12.4 arcsec, G 20.95, BP-RP 1.88, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

