# Candidate Dossier: N03311001122 (field cyg, local_id 439) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 86.2 d, folded amplitude 0.87 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N03311001122; APASS ref number 1103311001122; local_id 439 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 305.00362 deg, Dec 39.90084 deg.
- APASS stdmag 14.46, color 1.84 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 4997; measured detections (`magcal_magdep` finite): 226; non-detection (limiting-mag) rows: 4771.
- Time span of surviving detections: 1893.58 to 1953.93.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 71 of 226 detections rejected (31.4%).
- Separation > 15 arcsec from mean position: 2 rejected.
- SUSPECTED_DEFECT: 14 rejected.
- Surviving detections: 139 (detection rejection rate 38.5%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 13.974 mag; MAD 0.440; robust sigma 0.653; IQR 0.743; full range 12.18 to 17.54.
- Excess scatter vs the cyg field noise model: 2.23x; reduced chi-square 35.9 on 36 error-bearing points; Stetson J 1.11.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 86.2 +/- 0.7 d, power 0.165, Baluev FAP 5.65e-03; folded amplitude 0.87 mag (12-bin median range).
- Era split not possible (insufficient points or span in one era).
- Century trend (context, not the claim): +0.46 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 85.8 d, power 0.160, FAP 8.49e-03; series-explained verdict: False. Per-series medians: i: 13.87 (n=12); ir: 13.92 (n=5); j: 14.17 (n=72); mc: 14.07 (n=35); md: 13.95 (n=7).

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1931.85 (1931-11-08) | 12.78 | nan | rh 3592 | exp 8211 | class -- | UNCERTAIN_CATALOG_MAG |
| 1939.68 (1939-09-06) | 12.18 | 0.169 | rh 9066 | exp 10952 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | brightest survivor
| 1944.79 (1944-10-17) | 12.82 | 0.153 | rh 12778 | exp 13963 | class -- | UNCERTAIN_CATALOG_MAG |
| 1948.65 (1948-08-26) | 16.30 | nan | mc 36078 | exp 16262 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1949.67 (1949-09-02) | 17.54 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | faintest survivor
| 1953.60 (1953-08-06) | 16.12 | nan | j 4372 | exp 18176 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.60 (1953-08-06) | 16.12 | nan | j 4373 | exp 18177 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 16.18 | nan | j 4411 | exp 18224 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 12.80 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.83 (1953-11-01) | 12.85 | nan | j 4650 | exp 18306 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1929.76 (1929-10-05) | 13.87 | nan | ma 2450 | exp 7575 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1933.49 (1933-06-28) | 13.79 | nan | mc 26593 | exp 8633 | class -- | UNCERTAIN_CATALOG_MAG |
| 1939.53 (1939-07-13) | 13.97 | nan | md 30210 | exp 10695 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1939.85 (1939-11-09) | 13.76 | 0.127 | ir 3250 | exp 11302 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1942.82 (1942-10-28) | 14.07 | nan | mc 32593 | exp 13018 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1945.50 (1945-07-01) | 13.86 | nan | j 285 | exp 14102 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1947.62 (1947-08-15) | 13.98 | nan | j 1686 | exp 15652 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1949.80 (1949-10-21) | 14.08 | nan | mc 36625 | exp 16958 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1950.52 (1950-07-08) | 13.95 | 0.111 | j 3552 | exp 17165 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1953.69 (1953-09-09) | 13.80 | nan | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 13.71 | nan | j 4666 | exp 18330 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 10952, rh 9066, 1939-09-06, mag 12.18): cutout `cutouts/10952_rh09066m0s0.fits`, 835x835 px; central 11x11 median 2513.0, border median 2535.0, peak near center 2877.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 17.54): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 7; their deviations from their own median on those plates (mag, positive = brighter): [0.01, -0.04, 0.1, -0.12, 0.02, 0.33, -0.01].
- APASS_J202110.4+400205 (local_id 2059): median 14.460, robust sigma 0.122; points on this candidate's extreme plates: 7; their deviations from their own median on those plates (mag, positive = brighter): [0.08, -0.01, 0.07, -0.14, 0.08, -0.44, -0.31].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2061511944779732608 (type ROT, period 0.00 d) at 68 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N033110043011 at 10.0 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 1.84; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 139 vs the screen's recorded 139 (match: True).

- **bflags blend check**: of 139 survivors, BLEND 96, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 100; 96 survivors carry a blend-family bflag, including 7 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 50 points; LS rerun: period 96.1 d (shift 11.5% vs baseline 86.2 d), power 0.227, FAP 5.72e-01, folded amplitude 0.73 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=85, median 14.29; shallow: n=54, median 13.79; Spearman(mag, lim) = 0.62 (p = 3.7e-16); deep-only LS: period 91.1 d, FAP 8.05e-03, amplitude 2.03 mag on 85 points.
- **All-neighbors check (30 arcsec)**: N033110043011 at 10.0 arcsec (stdmag None); N03311001124 at 14.4 arcsec (stdmag 13.6, BRIGHTER than target).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 21 source(s) within 30 arcsec. Gaia DR3 2061511979139473536 at 0.1 arcsec, G 13.41, BP-RP 0.76, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061511979135535232 at 5.2 arcsec, G 19.26, BP-RP 2.14, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061511974830932352 at 9.8 arcsec, G 18.41, BP-RP 3.54, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061511979136067840 at 9.9 arcsec, G n/a, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

