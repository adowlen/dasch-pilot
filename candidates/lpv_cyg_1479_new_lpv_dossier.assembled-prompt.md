# Candidate dossier for adversarial critique

Dossier file: lpv_cyg_1479_new_lpv_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: N033110015104 (field cyg, local_id 1479) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 131.1 d, folded amplitude 0.79 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N033110015104; APASS ref number 11033110015104; local_id 1479 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 305.03519 deg, Dec 40.18892 deg.
- APASS stdmag 15.42, color 2.37 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 4971; measured detections (`magcal_magdep` finite): 229; non-detection (limiting-mag) rows: 4742.
- Time span of surviving detections: 1897.71 to 1984.71.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 108 of 229 detections rejected (47.2%).
- Separation > 15 arcsec from mean position: 1 rejected.
- SUSPECTED_DEFECT: 10 rejected.
- Surviving detections: 110 (detection rejection rate 52.0%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.986 mag; MAD 0.179; robust sigma 0.266; IQR 0.399; full range 13.82 to 18.17.
- Excess scatter vs the cyg field noise model: 0.82x; reduced chi-square 5.6 on 27 error-bearing points; Stetson J 1.35.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 131.1 +/- 1.7 d, power 0.193, Baluev FAP 5.65e-03; folded amplitude 0.79 mag (12-bin median range).
- Era split at 1946.9: era 1 period 291.0 +/- 4.7 d (n=55, 49 yr); era 2 period 176.7 +/- 5.5 d (n=55, 38 yr); delta 114.3 d = 48.9% at 15.7 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): -0.05 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 131.1 d, power 0.197, FAP 4.39e-03; series-explained verdict: False. Per-series medians: ir: 15.07 (n=12); j: 14.99 (n=48); mc: 14.99 (n=28); rh: 14.93 (n=8).
- Era split on the demeaned curve: era 1 290.5 d (FAP 1.2e-01), era 2 176.7 d (FAP 2.0e-02); changer verdict on demeaned data: False.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.193; shuffle best-power mean 0.120, max 0.181; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1949.67 (1949-09-02) | 18.17 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | faintest survivor
| 1953.60 (1953-08-07) | 17.61 | nan | j 4391 | exp 18193 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 17.60 | nan | j 4420 | exp 18229 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-10) | 14.10 | nan | j 4501 | exp 18258 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 17.67 | nan | j 4520 | exp 18267 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 17.67 | nan | j 4521 | exp 18268 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.82 | nan | j 4557 | exp 18272 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | brightest survivor
| 1953.75 (1953-10-02) | 13.89 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.76 (1953-10-04) | 13.87 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.83 (1953-11-01) | 13.84 | nan | j 4650 | exp 18306 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1948.57 (1948-07-25) | 14.81 | nan | ir 10609 | exp 16215 | class -- | UNCERTAIN_DATE+UNCERTAIN_CATALOG_MAG |
| 1949.87 (1949-11-15) | 14.83 | 0.170 | mc 36651 | exp 16967 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG |
| 1951.64 (1951-08-24) | 14.98 | 0.122 | mc 37113 | exp 17749 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 15.08 | 0.231 | j 4489 | exp -1 | class ? | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION |
| 1953.85 (1953-11-09) | 14.71 | nan | j 4666 | exp 18330 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 18272, j 4557, 1953-10-02, mag 13.82): cutout `cutouts/18272_j04557m0s0.fits`, 835x835 px; central 11x11 median 2642.0, border median 2587.0, peak near center 3447.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 18.17): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 10; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, -0.17, -0.08, 0.32, -0.01, 0.12, 0.03, 0.33, -0.02, -0.01].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [0.0, -0.03, -0.02, -0.08, 0.07].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2062273734535863296 (type L, period 0.00 d) at 63 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N033110052619 at 31.7 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.37; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 110 vs the screen's recorded 110 (match: True).

- **bflags blend check**: of 110 survivors, BLEND 22, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 18; 22 survivors carry a blend-family bflag, including 0 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 65 points; LS rerun: period 1067.3 d (shift 714.1% vs baseline 131.1 d), power 0.277, FAP 1.56e-02, folded amplitude 0.37 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=96, median 15.01; shallow: n=14, median 14.67; Spearman(mag, lim) = 0.59 (p = 1.1e-11); deep-only LS: period 131.4 d, FAP 1.16e-03, amplitude 0.73 mag on 96 points.
- **All-neighbors check (30 arcsec)**: no other refcat entry within 30 arcsec.
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 7 source(s) within 30 arcsec. Gaia DR3 2062272944261876608 at 0.1 arcsec, G 14.11, BP-RP 0.94, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272944255698432 at 3.2 arcsec, G 20.68, BP-RP 1.28, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272978615436672 at 11.3 arcsec, G 20.99, BP-RP 1.63, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272974322573312 at 14.6 arcsec, G 20.16, BP-RP 2.81, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

