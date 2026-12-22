# Candidate Dossier: N033300071482 (field cyg, local_id 985) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 160.0 d, folded amplitude 0.79 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N033300071482; APASS ref number 11033300071482; local_id 985 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 305.03332 deg, Dec 39.84968 deg.
- APASS stdmag 15.08, color 2.30 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5020; measured detections (`magcal_magdep` finite): 371; non-detection (limiting-mag) rows: 4649.
- Time span of surviving detections: 1902.37 to 1963.47.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 172 of 371 detections rejected (46.4%).
- Separation > 15 arcsec from mean position: 27 rejected.
- SUSPECTED_DEFECT: 24 rejected.
- Surviving detections: 148 (detection rejection rate 60.1%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.615 mag; MAD 0.258; robust sigma 0.383; IQR 0.611; full range 13.43 to 18.55.
- Excess scatter vs the cyg field noise model: 1.19x; reduced chi-square 31.3 on 44 error-bearing points; Stetson J 1.37.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 160.0 +/- 1.7 d, power 0.173, Baluev FAP 1.28e-03; folded amplitude 0.79 mag (12-bin median range).
- Era split at 1946.5: era 1 period 502.6 +/- 5.5 d (n=74, 44 yr); era 2 period 199.8 +/- 8.7 d (n=74, 17 yr); delta 302.8 d = 86.2% at 29.4 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.99 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 160.0 d, power 0.170, FAP 1.70e-03; series-explained verdict: False. Per-series medians: i: 14.26 (n=12); ir: 14.65 (n=14); j: 14.84 (n=58); mc: 14.70 (n=33); md: 14.52 (n=7); rh: 14.40 (n=9); rl: 14.57 (n=11).
- Era split on the demeaned curve: era 1 298.6 d (FAP 5.7e-02), era 2 129.6 d (FAP 1.3e-01); changer verdict on demeaned data: False.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1907.79 (1907-10-16) | 13.62 | nan | a 8522 | exp 1931 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1935.43 (1935-06-08) | 13.69 | nan | rl 467 | exp 9175 | class -- | UNCERTAIN_CATALOG_MAG |
| 1948.65 (1948-08-26) | 17.18 | nan | mc 36078 | exp 16262 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1949.67 (1949-09-02) | 18.55 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | faintest survivor
| 1953.60 (1953-08-07) | 13.60 | nan | j 4386 | exp 18189 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 17.10 | nan | j 4420 | exp 18229 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 17.24 | nan | j 4441 | exp 18236 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 17.26 | nan | j 4442 | exp 18237 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.43 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | brightest survivor
| 1953.76 (1953-10-04) | 13.69 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1905.77 (1905-10-08) | 14.58 | nan | i 33492 | exp 1484 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1916.72 (1916-09-22) | 14.45 | 0.132 | mc 11229 | exp 4000 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1935.40 (1935-05-27) | 14.68 | nan | rh 6601 | exp 9160 | class -- | UNCERTAIN_CATALOG_MAG |
| 1935.50 (1935-07-01) | 14.49 | nan | mc 27775 | exp 9209 | class -- | UNCERTAIN_CATALOG_MAG |
| 1948.57 (1948-07-25) | 14.61 | 0.101 | ir 10609 | exp 16215 | class -- | UNCERTAIN_DATE+UNCERTAIN_CATALOG_MAG |
| 1949.80 (1949-10-21) | 14.70 | nan | mc 36625 | exp 16958 | class -- | UNCERTAIN_CATALOG_MAG |
| 1951.64 (1951-08-24) | 14.46 | 0.080 | mc 37113 | exp 17749 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 14.41 | nan | j 4664 | exp 18328 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 18273, j 4558, 1953-10-02, mag 13.43): cutout `cutouts/18273_j04558m0s0.fits`, 835x835 px; central 11x11 median 2252.0, border median 2282.0, peak near center 2792.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 18.55): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 8; their deviations from their own median on those plates (mag, positive = brighter): [0.01, -0.04, 0.25, -0.08, -0.05, 0.04, 0.33, -0.02].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [-0.09, 0.0, -0.02, 0.04, -0.06].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2061508680604553984 (type ROT, period 0.00 d) at 30 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N0333000108437 at 12.7 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.30; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 148 vs the screen's recorded 148 (match: True).

- **bflags blend check**: of 148 survivors, BLEND 34, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 35; 34 survivors carry a blend-family bflag, including 1 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 71 points; LS rerun: period 90.5 d (shift 43.5% vs baseline 160.0 d), power 0.156, FAP 7.18e-01, folded amplitude 0.49 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=102, median 14.76; shallow: n=46, median 14.38; Spearman(mag, lim) = 0.71 (p = 8.1e-24); deep-only LS: period 130.2 d, FAP 2.80e-04, amplitude 1.49 mag on 102 points.
- **All-neighbors check (30 arcsec)**: N0333000108437 at 12.7 arcsec (stdmag None); N033300071261 at 23.0 arcsec (stdmag 18.21); N0333000108664 at 27.1 arcsec (stdmag None); N033300071641 at 27.5 arcsec (stdmag 18.7); N033300071259 at 29.8 arcsec (stdmag 18.11).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 23 source(s) within 30 arcsec. Gaia DR3 2061508852403251712 at 0.2 arcsec, G 13.72, BP-RP 1.06, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508852399726592 at 6.2 arcsec, G 20.54, BP-RP 1.77, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508646240829696 at 8.1 arcsec, G 19.62, BP-RP 2.33, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508852404620288 at 9.7 arcsec, G 20.99, BP-RP 1.73, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

