# Candidate Dossier: N033300068566 (field cyg, local_id 1981) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 138.6 d, folded amplitude 1.14 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N033300068566; APASS ref number 11033300068566; local_id 1981 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.87957 deg, Dec 39.79758 deg.
- APASS stdmag 14.89, color 2.30 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5022; measured detections (`magcal_magdep` finite): 383; non-detection (limiting-mag) rows: 4639.
- Time span of surviving detections: 1902.37 to 1976.56.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 202 of 383 detections rejected (52.7%).
- Separation > 15 arcsec from mean position: 2 rejected.
- SUSPECTED_DEFECT: 13 rejected.
- Surviving detections: 166 (detection rejection rate 56.7%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.648 mag; MAD 0.217; robust sigma 0.322; IQR 0.443; full range 13.47 to 17.06.
- Excess scatter vs the cyg field noise model: 1.00x; reduced chi-square 38.3 on 47 error-bearing points; Stetson J 1.73.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 138.6 +/- 1.1 d, power 0.179, Baluev FAP 1.18e-04; folded amplitude 1.14 mag (12-bin median range).
- Era split at 1947.6: era 1 period 130.3 +/- 0.9 d (n=83, 45 yr); era 2 period 151.7 +/- 3.6 d (n=83, 29 yr); delta 21.4 d = 15.2% at 5.8 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.30 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 282.7 d, power 0.182, FAP 9.10e-05; series-explained verdict: False. Per-series medians: dnb: 14.58 (n=5); i: 14.67 (n=7); ir: 14.79 (n=17); j: 14.65 (n=59); mc: 14.72 (n=29); md: 14.52 (n=8); rh: 14.56 (n=21); rl: 14.59 (n=13).
- Era split on the demeaned curve: era 1 130.3 d (FAP 4.4e-01), era 2 151.7 d (FAP 2.1e-03); changer verdict on demeaned data: False.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.179; shuffle best-power mean 0.080, max 0.113; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1946.54 (1946-07-16) | 17.01 | nan | mc 34672 | exp 14941 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.60 (1953-08-06) | 17.06 | nan | j 4373 | exp 18177 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | faintest survivor
| 1953.60 (1953-08-07) | 17.01 | nan | j 4391 | exp 18193 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 17.02 | nan | j 4411 | exp 18224 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 16.99 | nan | j 4442 | exp 18237 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-10) | 13.73 | nan | j 4500 | exp 18257 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 13.73 | nan | j 4514 | exp 18262 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.47 | nan | j 4557 | exp 18272 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | brightest survivor
| 1953.75 (1953-10-02) | 13.59 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.83 (1953-11-01) | 13.65 | nan | j 4650 | exp 18306 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1945.60 (1945-08-09) | 14.50 | nan | j 409 | exp 14387 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION |
| 1946.65 (1946-08-25) | 14.59 | nan | ir 8976 | exp 15028 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1952.62 (1952-08-15) | 14.53 | nan | mc 37338 | exp 17961 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 14.86 | nan | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 14.50 | nan | j 4667 | exp 18331 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 18272, j 4557, 1953-10-02, mag 13.47): cutout `cutouts/18272_j04557m0s0.fits`, 835x835 px; central 11x11 median 2642.0, border median 2587.0, peak near center 3447.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 18177, j 4373, 1953-08-06, mag 17.06): cutout `cutouts/18177_j04373m1s0.fits`, 835x835 px; central 11x11 median 1990.0, border median 2097.0, peak near center 3179.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 10; their deviations from their own median on those plates (mag, positive = brighter): [-0.11, -0.12, -0.17, 0.02, 0.04, 0.03, -0.18, 0.03, 0.33, -0.01].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, 0.01, -0.03, -0.02, -0.06].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2061510669168131072 (type L, period 0.00 d) at 71 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N0333000106715 at 19.8 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.30; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 166 vs the screen's recorded 166 (match: True).

- **bflags blend check**: of 166 survivors, BLEND 24, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 11; 24 survivors carry a blend-family bflag, including 0 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 87 points; LS rerun: period 81.9 d (shift 41.0% vs baseline 138.6 d), power 0.196, FAP 5.49e-02, folded amplitude 0.73 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=110, median 14.78; shallow: n=56, median 14.54; Spearman(mag, lim) = 0.63 (p = 5.1e-20); deep-only LS: period 152.6 d, FAP 1.18e-04, amplitude 1.55 mag on 110 points.
- **All-neighbors check (30 arcsec)**: N0333000106715 at 19.8 arcsec (stdmag None); N0333000106602 at 24.5 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 17 source(s) within 30 arcsec. Gaia DR3 2061509848835710976 at 0.2 arcsec, G 13.95, BP-RP 1.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061509848831801728 at 1.0 arcsec, G 15.19, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061509917551282688 at 5.2 arcsec, G 20.62, BP-RP 1.80, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061509913250040704 at 13.4 arcsec, G 18.25, BP-RP 2.60, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

