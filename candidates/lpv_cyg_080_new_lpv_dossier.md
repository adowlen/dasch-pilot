# Candidate Dossier: N03311007380 (field cyg, local_id 80) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 176.9 d, folded amplitude 0.80 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N03311007380; APASS ref number 1103311007380; local_id 80 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.94614 deg, Dec 39.99780 deg.
- APASS stdmag 14.71, color 2.25 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5028; measured detections (`magcal_magdep` finite): 519; non-detection (limiting-mag) rows: 4509.
- Time span of surviving detections: 1896.63 to 1985.79.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 280 of 519 detections rejected (53.9%).
- Separation > 15 arcsec from mean position: 6 rejected.
- SUSPECTED_DEFECT: 20 rejected.
- Surviving detections: 213 (detection rejection rate 59.0%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.457 mag; MAD 0.213; robust sigma 0.315; IQR 0.472; full range 12.86 to 17.44.
- Excess scatter vs the cyg field noise model: 1.11x; reduced chi-square 32.2 on 62 error-bearing points; Stetson J 1.69.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 176.9 +/- 2.0 d, power 0.137, Baluev FAP 2.40e-04; folded amplitude 0.80 mag (12-bin median range).
- Era split at 1946.9: era 1 period 1242.4 +/- 113.5 d (n=107, 50 yr); era 2 period 176.4 +/- 2.0 d (n=106, 38 yr); delta 1066.0 d = 150.3% at 9.4 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.37 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 86.2 d, power 0.140, FAP 1.75e-04; series-explained verdict: False. Per-series medians: ac: 14.25 (n=5); dnb: 14.33 (n=8); dny: 15.72 (n=7); i: 14.46 (n=11); ir: 14.62 (n=18); j: 14.50 (n=67); mc: 14.54 (n=36); md: 14.42 (n=7); rh: 14.31 (n=32); rl: 14.46 (n=18).
- Era split on the demeaned curve: era 1 1459.6 d (FAP 3.7e-02), era 2 159.8 d (FAP 1.7e-02); changer verdict on demeaned data: True.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.137; shuffle best-power mean 0.062, max 0.100; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1944.54 (1944-07-17) | 12.86 | nan | rh 12505 | exp 13512 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD | brightest survivor
| 1944.55 (1944-07-19) | 12.96 | nan | rh 12513 | exp 13534 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1949.67 (1949-09-02) | 17.44 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | faintest survivor
| 1953.60 (1953-08-06) | 16.98 | 0.118 | j 4372 | exp 18176 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 16.87 | nan | j 4421 | exp 18230 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 16.88 | nan | j 4442 | exp 18237 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 13.48 | nan | j 4515 | exp 18263 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 16.89 | nan | j 4520 | exp 18267 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.35 | nan | j 4557 | exp 18272 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.76 (1953-10-04) | 13.46 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1942.82 (1942-10-28) | 14.76 | nan | mc 32593 | exp 13018 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1944.57 (1944-07-26) | 14.54 | 0.132 | rh 12541 | exp 13593 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1948.61 (1948-08-10) | 14.29 | nan | mc 36063 | exp 16224 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION |
| 1949.80 (1949-10-21) | 14.44 | nan | mc 36628 | exp 16959 | class -- | UNCERTAIN_CATALOG_MAG |
| 1952.62 (1952-08-15) | 14.42 | nan | mc 37338 | exp 17961 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 14.33 | nan | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 14.47 | nan | j 4667 | exp 18331 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 13512, rh 12505, 1944-07-17, mag 12.86): cutout `cutouts/13512_rh12505m0s0.fits`, 835x835 px; central 11x11 median 2657.0, border median 2661.0, peak near center 3061.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 17.44): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 7; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, 0.1, 0.1, 0.04, -0.01, 0.03, -0.02].
- APASS_J202110.4+400205 (local_id 2059): median 14.460, robust sigma 0.122; points on this candidate's extreme plates: 7; their deviations from their own median on those plates (mag, positive = brighter): [-0.01, 0.07, 0.07, 0.16, -0.06, -0.32, -0.42].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2062264388686986112 (type E, period 0.47 d) at 18 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N033110045570 at 14.5 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.25; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv, period changer.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 213 vs the screen's recorded 213 (match: True).

- **bflags blend check**: of 213 survivors, BLEND 35, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 8; 35 survivors carry a blend-family bflag, including 3 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 122 points; LS rerun: period 311.7 d (shift 76.2% vs baseline 176.9 d), power 0.143, FAP 5.27e-02, folded amplitude 0.37 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=126, median 14.61; shallow: n=87, median 14.31; Spearman(mag, lim) = 0.66 (p = 7.9e-28); deep-only LS: period 111.5 d, FAP 1.38e-04, amplitude 1.13 mag on 126 points.
- **All-neighbors check (30 arcsec)**: N033110045570 at 14.5 arcsec (stdmag None); N03311007478 at 21.9 arcsec (stdmag 16.45); N033110045546 at 26.3 arcsec (stdmag None); N033110045334 at 29.5 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 21 source(s) within 30 arcsec. Gaia DR3 2062264354327247872 at 0.1 arcsec, G 13.53, BP-RP 0.99, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264388682582912 at 7.9 arcsec, G 21.01, BP-RP 1.98, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264350026527104 at 9.6 arcsec, G 19.38, BP-RP 2.54, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264384382457344 at 10.7 arcsec, G 17.63, BP-RP 1.87, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

