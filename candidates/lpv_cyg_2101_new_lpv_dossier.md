# Candidate Dossier: N033300068752 (field cyg, local_id 2101) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 138.6 d, folded amplitude 1.10 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N033300068752; APASS ref number 11033300068752; local_id 2101 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.85181 deg, Dec 39.79968 deg.
- APASS stdmag 15.37, color 2.58 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5019; measured detections (`magcal_magdep` finite): 310; non-detection (limiting-mag) rows: 4709.
- Time span of surviving detections: 1902.49 to 1974.86.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 185 of 310 detections rejected (59.7%).
- Separation > 15 arcsec from mean position: 2 rejected.
- SUSPECTED_DEFECT: 6 rejected.
- Surviving detections: 117 (detection rejection rate 62.3%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.576 mag; MAD 0.242; robust sigma 0.358; IQR 0.693; full range 11.83 to 15.55.
- Excess scatter vs the cyg field noise model: 1.11x; reduced chi-square 28.6 on 29 error-bearing points; Stetson J 1.02.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 138.6 +/- 1.6 d, power 0.179, Baluev FAP 7.94e-03; folded amplitude 1.10 mag (12-bin median range).
- Era split at 1949.8: era 1 period 109.2 +/- 0.5 d (n=59, 47 yr); era 2 period 134.8 +/- 1.3 d (n=58, 25 yr); delta 25.6 d = 21.0% at 18.4 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): -0.86 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 136.8 d, power 0.163, FAP 2.30e-02; series-explained verdict: False. Per-series medians: dny: 13.65 (n=5); i: 14.43 (n=5); ir: 14.59 (n=13); j: 14.48 (n=51); mc: 14.65 (n=22); md: 14.68 (n=5); rh: 14.72 (n=9).
- Era split on the demeaned curve: era 1 743.6 d (FAP 8.1e-03), era 2 122.7 d (FAP 7.2e-01); changer verdict on demeaned data: False.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.179; shuffle best-power mean 0.101, max 0.146; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1924.43 (1924-06-06) | 11.83 | nan | i 43614 | exp 6089 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD | brightest survivor
| 1951.64 (1951-08-23) | 11.84 | 0.187 | rh 15722 | exp 17747 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_DRAD+LARGE_SMOOTHING_CORRECTION |
| 1953.60 (1953-08-07) | 13.33 | nan | j 4389 | exp 18191 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 15.55 | nan | j 4410 | exp 18223 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | faintest survivor
| 1953.69 (1953-09-10) | 15.17 | nan | j 4501 | exp 18258 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 13.10 | nan | j 4520 | exp 18267 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 13.35 | 0.099 | j 4521 | exp 18268 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 15.49 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-03) | 15.15 | nan | j 4574 | exp 18281 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.83 (1953-11-01) | 15.40 | nan | j 4650 | exp 18306 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1916.72 (1916-09-22) | 14.82 | nan | mc 11229 | exp 4000 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1924.88 (1924-11-19) | 14.42 | nan | md 21138 | exp 6302 | class -- | UNCERTAIN_CATALOG_MAG |
| 1951.57 (1951-07-27) | 14.86 | nan | mc 37096 | exp 17623 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1952.62 (1952-08-15) | 14.49 | nan | mc 37338 | exp 17961 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.60 (1953-08-07) | 14.58 | nan | j 4383 | exp 18186 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 14.39 | nan | j 4406 | exp 18219 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 14.42 | 0.119 | j 4407 | exp 18220 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 14.39 | nan | j 4423 | exp 18233 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-10) | 14.41 | nan | j 4499 | exp 18256 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 14.45 | nan | j 4561 | exp 18275 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-03) | 14.43 | nan | j 4571 | exp 18279 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 14.36 | nan | j 4669 | exp 18335 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 6089, i 43614, 1924-06-06, mag 11.83): cutout `cutouts/06089_i43614m0s0.fits`, 835x835 px; central 11x11 median 3577.0, border median 3602.0, peak near center 4022.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 18223, j 4410, 1953-08-12, mag 15.55): cutout `cutouts/18223_j04410m0s0.fits`, 835x835 px; central 11x11 median 3984.0, border median 3945.0, peak near center 4626.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 8; their deviations from their own median on those plates (mag, positive = brighter): [-0.16, -0.19, 0.32, -0.01, 0.12, 0.33, 0.06, -0.01].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 3; their deviations from their own median on those plates (mag, positive = brighter): [0.16, -0.08, 0.07].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2061510669168131072 (type L, period 0.00 d) at 42 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N033300069368 at 38.4 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.58; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 117 vs the screen's recorded 117 (match: True).

- **bflags blend check**: of 117 survivors, BLEND 8, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 11; 8 survivors carry a blend-family bflag, including 0 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 53 points; LS rerun: period 303.1 d (shift 118.7% vs baseline 138.6 d), power 0.286, FAP 6.14e-02, folded amplitude 0.56 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=70, median 14.73; shallow: n=47, median 13.86; Spearman(mag, lim) = 0.78 (p = 3.0e-25); deep-only LS: period 1100.6 d, FAP 9.73e-01, amplitude 0.31 mag on 70 points.
- **All-neighbors check (30 arcsec)**: no other refcat entry within 30 arcsec.
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 16 source(s) within 30 arcsec. Gaia DR3 2061510639109705728 at 0.0 arcsec, G 13.52, BP-RP 1.39, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061510639109709056 at 11.7 arcsec, G 20.36, BP-RP 2.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061510634806101760 at 17.3 arcsec, G 20.50, BP-RP 2.34, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061510639109707136 at 17.8 arcsec, G 17.57, BP-RP 2.57, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

