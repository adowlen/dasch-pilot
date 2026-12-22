# Candidate dossier for adversarial critique

Dossier file: lpv_cyg_181_new_lpv_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: N03311001107 (field cyg, local_id 181) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 112.9 d, folded amplitude 1.53 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N03311001107; APASS ref number 1103311001107; local_id 181 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 305.05545 deg, Dec 39.95793 deg.
- APASS stdmag 15.13, color 2.23 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 4998; measured detections (`magcal_magdep` finite): 219; non-detection (limiting-mag) rows: 4779.
- Time span of surviving detections: 1893.58 to 1963.47.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 84 of 219 detections rejected (38.4%).
- Separation > 15 arcsec from mean position: 0 rejected.
- SUSPECTED_DEFECT: 18 rejected.
- Surviving detections: 117 (detection rejection rate 46.6%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.663 mag; MAD 0.309; robust sigma 0.458; IQR 0.804; full range 11.89 to 18.49.
- Excess scatter vs the cyg field noise model: 1.42x; reduced chi-square 44.7 on 25 error-bearing points; Stetson J 1.07.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 112.9 +/- 0.9 d, power 0.207, Baluev FAP 1.53e-03; folded amplitude 1.53 mag (12-bin median range).
- Era split at 1946.5: era 1 period 96.6 +/- 0.3 d (n=59, 53 yr); era 2 period 113.2 +/- 2.5 d (n=58, 17 yr); delta 16.5 d = 15.8% at 6.5 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.83 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 113.0 d, power 0.190, FAP 4.90e-03; series-explained verdict: False. Per-series medians: i: 14.35 (n=11); ir: 14.73 (n=8); j: 14.88 (n=52); mc: 14.68 (n=34); md: 14.59 (n=6).
- Era split on the demeaned curve: era 1 86.4 d (FAP 8.3e-01), era 2 113.2 d (FAP 1.3e-01); changer verdict on demeaned data: False.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1924.44 (1924-06-10) | 13.03 | 0.124 | i 43618 | exp 6097 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1944.54 (1944-07-18) | 11.89 | 0.152 | rh 12509 | exp 13525 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD | brightest survivor
| 1949.67 (1949-09-02) | 18.49 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | faintest survivor
| 1953.60 (1953-08-06) | 17.13 | nan | j 4373 | exp 18177 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 17.05 | nan | j 4421 | exp 18230 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 17.16 | nan | j 4442 | exp 18237 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 17.05 | nan | j 4517 | exp 18265 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1953.75 (1953-10-02) | 13.33 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.76 (1953-10-04) | 13.53 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.83 (1953-11-01) | 13.55 | nan | j 4650 | exp 18306 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1916.72 (1916-09-22) | 14.73 | nan | mc 11229 | exp 4000 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1924.74 (1924-09-28) | 14.57 | nan | i 44041 | exp 6242 | class -- | UNCERTAIN_CATALOG_MAG |
| 1942.82 (1942-10-28) | 14.68 | nan | mc 32593 | exp 13018 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1944.81 (1944-10-24) | 14.60 | nan | j 242 | exp 13984 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1949.63 (1949-08-20) | 14.43 | 0.107 | mc 36483 | exp 16810 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1949.80 (1949-10-21) | 14.62 | nan | mc 36625 | exp 16958 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1951.57 (1951-07-27) | 14.66 | nan | mc 37096 | exp 17623 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG+LARGE_DRAD+SXT_BLEND |
| 1953.69 (1953-09-09) | 14.58 | 0.231 | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-03) | 14.93 | nan | j 4571 | exp 18279 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 14.54 | nan | j 4666 | exp 18330 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 13525, rh 12509, 1944-07-18, mag 11.89): cutout `cutouts/13525_rh12509m0s0.fits`, 835x835 px; central 11x11 median 2829.0, border median 2898.0, peak near center 3069.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 18.49): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 8; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, -0.12, 0.1, 0.04, -0.05, 0.33, -0.02, -0.01].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 4; their deviations from their own median on those plates (mag, positive = brighter): [0.0, 0.01, -0.06, 0.04].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: ZTF J202006.31+395841.9 (type SR, period 388.19 d) at 109 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N03311001106 at 12.8 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.23; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 36 variable candidates period-searched; 29 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 117 vs the screen's recorded 117 (match: True).

- **bflags blend check**: of 117 survivors, BLEND 85, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 77; 85 survivors carry a blend-family bflag, including 3 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 46 points; LS rerun: period 646.7 d (shift 472.8% vs baseline 112.9 d), power 0.328, FAP 6.35e-02, folded amplitude 0.48 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=87, median 14.78; shallow: n=30, median 14.25; Spearman(mag, lim) = 0.75 (p = 2.7e-22); deep-only LS: period 112.9 d, FAP 4.07e-03, amplitude 2.49 mag on 87 points.
- **All-neighbors check (30 arcsec)**: N03311001106 at 12.8 arcsec (stdmag 15.03, BRIGHTER than target); N033110044511 at 15.2 arcsec (stdmag None); N03311005543 at 26.0 arcsec (stdmag 18.01); N033110044294 at 26.2 arcsec (stdmag None); N033110044199 at 28.9 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 16 source(s) within 30 arcsec. Gaia DR3 2061518404410546304 at 0.1 arcsec, G 13.75, BP-RP 1.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404411770752 at 6.5 arcsec, G 20.31, BP-RP 2.20, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518400109375616 at 7.3 arcsec, G 19.96, BP-RP 2.14, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404410548608 at 11.6 arcsec, G 19.62, BP-RP 3.21, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

