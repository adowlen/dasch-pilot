# Candidate Dossier: N03330001153 (field cyg, local_id 2137) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 176.7 d, folded amplitude 1.15 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N03330001153; APASS ref number 1103330001153; local_id 2137 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.97413 deg, Dec 39.76759 deg.
- APASS stdmag 15.45, color 2.50 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5020; measured detections (`magcal_magdep` finite): 296; non-detection (limiting-mag) rows: 4724.
- Time span of surviving detections: 1897.73 to 1967.66.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 149 of 296 detections rejected (50.3%).
- Separation > 15 arcsec from mean position: 3 rejected.
- SUSPECTED_DEFECT: 9 rejected.
- Surviving detections: 135 (detection rejection rate 54.4%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 15.019 mag; MAD 0.303; robust sigma 0.450; IQR 0.722; full range 13.08 to 19.08.
- Excess scatter vs the cyg field noise model: 1.09x; reduced chi-square 54.1 on 31 error-bearing points; Stetson J 1.53.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 176.7 +/- 1.8 d, power 0.214, Baluev FAP 1.23e-04; folded amplitude 1.15 mag (12-bin median range).
- Era split at 1947.6: era 1 period 1422.3 +/- 44.4 d (n=68, 50 yr); era 2 period 131.7 +/- 3.0 d (n=67, 20 yr); delta 1290.7 d = 166.1% at 29.0 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): FIRES.
- Century trend (context, not the claim): +1.32 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 131.3 d, power 0.228, FAP 3.82e-05; series-explained verdict: False. Per-series medians: i: 14.70 (n=6); ir: 15.08 (n=14); j: 15.35 (n=56); mc: 15.02 (n=34); md: 14.83 (n=5); rh: 14.78 (n=8); rl: 14.77 (n=5).
- Era split on the demeaned curve: era 1 700.5 d (FAP 1.6e-03), era 2 131.4 d (FAP 8.1e-03); changer verdict on demeaned data: True.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.214; shuffle best-power mean 0.094, max 0.130; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1897.73 (1897-09-26) | 13.08 | nan | i 19018 | exp 237 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD | brightest survivor
| 1946.54 (1946-07-16) | 17.58 | nan | mc 34672 | exp 14941 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1949.67 (1949-09-02) | 19.08 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | faintest survivor
| 1953.61 (1953-08-13) | 14.12 | nan | j 4418 | exp 18227 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 17.34 | 0.112 | j 4441 | exp 18236 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-10) | 14.04 | nan | j 4500 | exp 18257 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 17.38 | nan | j 4520 | exp 18267 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 17.48 | nan | j 4521 | exp 18268 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 14.07 | nan | j 4557 | exp 18272 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.76 (1953-10-04) | 13.73 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1902.49 (1902-06-28) | 14.85 | nan | i 28921 | exp 493 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1945.60 (1945-08-09) | 14.95 | nan | j 409 | exp 14387 | class -- | UNCERTAIN_CATALOG_MAG |
| 1946.88 (1946-11-19) | 15.01 | nan | ir 9441 | exp 15397 | class -- | UNCERTAIN_CATALOG_MAG |
| 1948.61 (1948-08-10) | 15.23 | 0.162 | mc 36063 | exp 16224 | class -- | UNCERTAIN_CATALOG_MAG |
| 1949.80 (1949-10-21) | 14.95 | nan | mc 36625 | exp 16958 | class -- | UNCERTAIN_CATALOG_MAG |
| 1952.62 (1952-08-15) | 15.12 | 0.111 | mc 37338 | exp 17961 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 15.00 | nan | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 15.20 | nan | j 4669 | exp 18335 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 237, i 19018, 1897-09-26, mag 13.08): cutout `cutouts/00237_i19018m0s0.fits`, 835x835 px; central 11x11 median 2195.0, border median 2313.0, peak near center 3237.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 19.08): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 9; their deviations from their own median on those plates (mag, positive = brighter): [-0.11, -0.04, 0.27, -0.05, 0.03, -0.01, 0.12, 0.03, -0.02].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, 0.0, 0.04, -0.08, 0.07].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2061506893898163456 (type DSCT|GDOR|SXPHE, period 0.08 d) at 63 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N033300067944 at 38.6 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.50; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv, period changer.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 135 vs the screen's recorded 135 (match: True).

- **bflags blend check**: of 135 survivors, BLEND 14, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 15; 14 survivors carry a blend-family bflag, including 4 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 68 points; LS rerun: period 219.7 d (shift 24.4% vs baseline 176.7 d), power 0.199, FAP 2.60e-01, folded amplitude 0.52 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=122, median 15.05; shallow: n=13, median 14.44; Spearman(mag, lim) = 0.75 (p = 2.6e-25); deep-only LS: period 130.9 d, FAP 1.81e-05, amplitude 2.25 mag on 122 points.
- **All-neighbors check (30 arcsec)**: no other refcat entry within 30 arcsec.
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 9 source(s) within 30 arcsec. Gaia DR3 2061506859538422784 at 0.0 arcsec, G 13.69, BP-RP 1.24, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061506855233273088 at 17.9 arcsec, G 18.29, BP-RP 2.21, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061506855237059328 at 18.0 arcsec, G 21.01, BP-RP 1.29, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061506889595542400 at 18.3 arcsec, G 19.33, BP-RP 2.92, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

