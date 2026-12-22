# Candidate Dossier: N0331100528 (field cyg, local_id 242) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 1233.9 d, folded amplitude 0.62 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N0331100528; APASS ref number 110331100528; local_id 242 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.92771 deg, Dec 39.95837 deg.
- APASS stdmag 14.31, color 2.05 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5033; measured detections (`magcal_magdep` finite): 806; non-detection (limiting-mag) rows: 4227.
- Time span of surviving detections: 1893.58 to 1988.83.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 303 of 806 detections rejected (37.6%).
- Separation > 15 arcsec from mean position: 7 rejected.
- SUSPECTED_DEFECT: 104 rejected.
- Surviving detections: 392 (detection rejection rate 51.4%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 13.963 mag; MAD 0.197; robust sigma 0.292; IQR 0.387; full range 12.59 to 17.09.
- Excess scatter vs the cyg field noise model: 1.00x; reduced chi-square 22.4 on 114 error-bearing points; Stetson J 1.01.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 1233.9 +/- 148.8 d, power 0.095, Baluev FAP 1.25e-05; folded amplitude 0.62 mag (12-bin median range).
- Era split at 1946.7: era 1 period 84.5 +/- 0.3 d (n=196, 53 yr); era 2 period 207.3 +/- 4.6 d (n=196, 42 yr); delta 122.8 d = 84.2% at 26.6 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.07 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 86.4 d, power 0.082, FAP 1.85e-04; series-explained verdict: False. Per-series medians: ac: 13.62 (n=35); dnb: 13.97 (n=62); i: 14.00 (n=38); ir: 14.08 (n=27); j: 14.18 (n=79); mc: 13.99 (n=46); md: 13.96 (n=15); rh: 13.86 (n=47); rl: 13.94 (n=30).
- Era split on the demeaned curve: era 1 234.7 d (FAP 3.8e-02), era 2 207.3 d (FAP 1.8e-04); changer verdict on demeaned data: True.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.095; shuffle best-power mean 0.041, max 0.054; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1936.49 (1936-06-28) | 12.59 | nan | ac 33212 | exp 9492 | class -- | UNCERTAIN_CATALOG_MAG | brightest survivor
| 1949.67 (1949-09-02) | 17.09 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | faintest survivor
| 1953.60 (1953-08-06) | 15.80 | nan | j 4372 | exp 18176 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 15.82 | nan | j 4419 | exp 18228 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 15.84 | nan | j 4420 | exp 18229 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 15.81 | nan | j 4487 | exp 18252 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.15 | nan | j 4557 | exp 18272 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.18 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-03) | 13.21 | nan | j 4574 | exp 18281 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.76 (1953-10-04) | 13.30 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1935.77 (1935-10-08) | 14.13 | nan | rh 6823 | exp 9354 | class -- | UNCERTAIN_CATALOG_MAG |
| 1936.50 (1936-07-01) | 13.74 | 0.110 | ir 1078 | exp 9495 | class -- | UNCERTAIN_CATALOG_MAG |
| 1949.56 (1949-07-24) | 13.89 | nan | ac 41219 | exp 16705 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1949.80 (1949-10-21) | 13.96 | nan | mc 36625 | exp 16958 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.52 (1953-07-11) | 13.69 | nan | j 4321 | exp 18117 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.60 (1953-08-07) | 14.18 | nan | j 4384 | exp 18187 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 13.85 | 0.199 | j 4410 | exp 18223 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 14.26 | nan | j 4424 | exp 18234 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 13.81 | nan | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 13.72 | nan | j 4514 | exp 18262 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 13.95 | 0.223 | j 4664 | exp 18328 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 9492, ac 33212, 1936-06-28, mag 12.59): cutout `cutouts/09492_ac33212m1s0.fits`, 835x835 px; central 11x11 median 4034.0, border median 3992.0, peak near center 4258.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 17.09): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 9; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, 0.1, 0.08, -0.08, 0.12, 0.03, 0.33, 0.06, -0.02].
- APASS_J202110.4+400205 (local_id 2059): median 14.460, robust sigma 0.122; points on this candidate's extreme plates: 9; their deviations from their own median on those plates (mag, positive = brighter): [-0.01, 0.07, 0.18, 0.14, -0.07, -0.32, -0.44, -0.57, -0.42].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2062263942010391168 (type ROT, period 0.00 d) at 52 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N0331100521 at 29.3 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.05; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv, period changer.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 392 vs the screen's recorded 392 (match: True).

- **bflags blend check**: of 392 survivors, BLEND 139, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 91; 139 survivors carry a blend-family bflag, including 1 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 237 points; LS rerun: period 107.7 d (shift 91.3% vs baseline 1233.9 d), power 0.065, FAP 3.67e-01, folded amplitude 0.35 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=134, median 14.09; shallow: n=258, median 13.88; Spearman(mag, lim) = 0.50 (p = 3.4e-26); deep-only LS: period 103.9 d, FAP 1.01e-04, amplitude 1.64 mag on 134 points.
- **All-neighbors check (30 arcsec)**: N0331100521 at 29.3 arcsec (stdmag 15.63).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 18 source(s) within 30 arcsec. Gaia DR3 2061513319169324160 at 0.2 arcsec, G 12.85, BP-RP 1.10, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513319165998464 at 7.6 arcsec, G 20.89, BP-RP 1.67, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513314860915456 at 9.7 arcsec, G 19.97, BP-RP 2.74, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513314868789632 at 15.1 arcsec, G 20.76, BP-RP 1.82, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

