# Candidate dossier for adversarial critique

Dossier file: lpv_cyg_030_new_lpv_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: N03311007179 (field cyg, local_id 30) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 340.9 d, folded amplitude 1.09 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N03311007179; APASS ref number 1103311007179; local_id 30 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.97027 deg, Dec 39.99606 deg.
- APASS stdmag 14.17, color 2.25 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5018; measured detections (`magcal_magdep` finite): 415; non-detection (limiting-mag) rows: 4603.
- Time span of surviving detections: 1893.58 to 1976.74.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 207 of 415 detections rejected (49.9%).
- Separation > 15 arcsec from mean position: 4 rejected.
- SUSPECTED_DEFECT: 46 rejected.
- Surviving detections: 158 (detection rejection rate 61.9%). Meteor-series points among survivors: 1.

## 4. Post-cut statistics and periodicity
- Median 14.582 mag; MAD 0.196; robust sigma 0.290; IQR 0.519; full range 11.59 to 17.89.
- Excess scatter vs the cyg field noise model: 0.90x; reduced chi-square 29.6 on 44 error-bearing points; Stetson J 1.90.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 340.9 +/- 4.2 d, power 0.206, Baluev FAP 2.03e-05; folded amplitude 1.09 mag (12-bin median range).
- Era split at 1945.5: era 1 period 171.7 +/- 0.9 d (n=79, 52 yr); era 2 period 176.0 +/- 2.4 d (n=79, 31 yr); delta 4.2 d = 2.4% at 1.6 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.90 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 880.7 d, power 0.165, FAP 8.78e-04; series-explained verdict: False. Per-series medians: dny: 15.77 (n=6); i: 14.43 (n=13); ir: 14.68 (n=22); j: 14.68 (n=42); mc: 14.57 (n=36); md: 14.61 (n=6); rh: 14.56 (n=17); rl: 14.46 (n=11).
- Era split on the demeaned curve: era 1 171.9 d (FAP 2.1e-01), era 2 113.0 d (FAP 1.9e-02); changer verdict on demeaned data: False.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1913.96 (1913-12-15) | 11.59 | nan | ai 12024 | exp 3302 | class -- | UNCERTAIN_CATALOG_MAG+CASE_BC_BLEND | brightest survivor
| 1928.69 (1928-09-11) | 13.99 | 0.131 | i 46817 | exp 7216 | class -- | UNCERTAIN_CATALOG_MAG |
| 1946.79 (1946-10-17) | 12.91 | nan | ir 9253 | exp 15304 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1949.67 (1949-09-02) | 17.89 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | faintest survivor
| 1953.60 (1953-08-07) | 13.89 | nan | j 4386 | exp 18189 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.60 (1953-08-07) | 16.70 | nan | j 4389 | exp 18191 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.60 (1953-08-07) | 16.55 | nan | j 4392 | exp 18194 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.61 (1953-08-13) | 16.52 | nan | j 4421 | exp 18230 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 16.58 | nan | j 4487 | exp 18252 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.75 (1953-10-03) | 14.08 | nan | j 4574 | exp 18281 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1905.77 (1905-10-08) | 14.43 | nan | i 33492 | exp 1484 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1916.66 (1916-08-30) | 14.40 | nan | mc 11080 | exp 3967 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1928.44 (1928-06-11) | 14.83 | 0.148 | mc 23441 | exp 7103 | class -- | UNCERTAIN_CATALOG_MAG |
| 1928.72 (1928-09-22) | 14.56 | 0.160 | md 23641 | exp 7220 | class -- | UNCERTAIN_CATALOG_MAG |
| 1946.65 (1946-08-25) | 14.51 | 0.102 | ir 8976 | exp 15028 | class -- | UNCERTAIN_CATALOG_MAG |
| 1946.88 (1946-11-19) | 14.44 | nan | ir 9441 | exp 15397 | class -- | UNCERTAIN_CATALOG_MAG |
| 1949.50 (1949-07-02) | 14.71 | 0.090 | mc 36419 | exp 16649 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1949.80 (1949-10-21) | 14.45 | nan | mc 36628 | exp 16959 | class -- | UNCERTAIN_CATALOG_MAG |
| 1952.62 (1952-08-15) | 14.58 | nan | mc 37338 | exp 17961 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 14.87 | nan | j 4406 | exp 18219 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-03) | 14.70 | 0.109 | j 4570 | exp 18278 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.85 (1953-11-09) | 14.58 | nan | j 4664 | exp 18328 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 3302, ai 12024, 1913-12-15, mag 11.59): cutout `cutouts/03302_ai12024m0s0.fits`, 835x835 px; central 11x11 median 3828.0, border median 3897.0, peak near center 3973.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 17.89): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 7; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, 0.25, -0.16, -0.02, 0.1, 0.12, 0.06].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 4; their deviations from their own median on those plates (mag, positive = brighter): [0.0, 0.16, -0.14, 0.24].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2062264388686986112 (type E, period 0.47 d) at 58 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N033110045545 at 25.2 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.25; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 158 vs the screen's recorded 158 (match: True).

- **bflags blend check**: of 158 survivors, BLEND 17, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 10; 17 survivors carry a blend-family bflag, including 2 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 68 points; LS rerun: period 226.9 d (shift 33.4% vs baseline 340.9 d), power 0.122, FAP 9.57e-01, folded amplitude 0.28 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=106, median 14.70; shallow: n=52, median 14.45; Spearman(mag, lim) = 0.51 (p = 1.3e-11); deep-only LS: period 342.5 d, FAP 2.62e-04, amplitude 1.77 mag on 106 points.
- **All-neighbors check (30 arcsec)**: N033110045545 at 25.2 arcsec (stdmag None); N033110045358 at 28.2 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 17 source(s) within 30 arcsec. Gaia DR3 2061513800205655808 at 0.1 arcsec, G 14.11, BP-RP 1.04, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513765845917696 at 4.1 arcsec, G 13.89, BP-RP 1.67, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513795904420864 at 5.0 arcsec, G 19.02, BP-RP 3.17, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513697122898816 at 5.5 arcsec, G 21.11, BP-RP 2.15, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

