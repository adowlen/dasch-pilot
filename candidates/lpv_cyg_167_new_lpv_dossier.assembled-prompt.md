# Candidate dossier for adversarial critique

Dossier file: lpv_cyg_167_new_lpv_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: N0331100524 (field cyg, local_id 167) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 311.2 d, folded amplitude 0.95 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N0331100524; APASS ref number 110331100524; local_id 167 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.94543 deg, Dec 39.96118 deg.
- APASS stdmag 14.37, color 2.25 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5001; measured detections (`magcal_magdep` finite): 338; non-detection (limiting-mag) rows: 4663.
- Time span of surviving detections: 1893.58 to 1987.52.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 121 of 338 detections rejected (35.8%).
- Separation > 15 arcsec from mean position: 4 rejected.
- SUSPECTED_DEFECT: 17 rejected.
- Surviving detections: 196 (detection rejection rate 42.0%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 13.876 mag; MAD 0.290; robust sigma 0.430; IQR 0.793; full range 12.85 to 15.89.
- Excess scatter vs the cyg field noise model: 1.47x; reduced chi-square 46.3 on 54 error-bearing points; Stetson J 1.31.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 311.2 +/- 6.9 d, power 0.147, Baluev FAP 3.09e-04; folded amplitude 0.95 mag (12-bin median range).
- Era split at 1945.7: era 1 period 801.7 +/- 20.3 d (n=98, 52 yr); era 2 period 89.3 +/- 1.0 d (n=98, 42 yr); delta 712.4 d = 159.9% at 35.1 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.75 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 80.8 d, power 0.142, FAP 4.89e-04; series-explained verdict: False. Per-series medians: i: 13.69 (n=36); ir: 15.13 (n=14); j: 14.09 (n=81); mc: 13.99 (n=44); md: 13.71 (n=10).
- Era split on the demeaned curve: era 1 302.1 d (FAP 2.2e-02), era 2 89.5 d (FAP 7.4e-03); changer verdict on demeaned data: True.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1938.66 (1938-08-30) | 13.06 | nan | md 29681 | exp 10395 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1946.54 (1946-07-16) | 15.87 | nan | mc 34672 | exp 14941 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1953.61 (1953-08-13) | 13.06 | nan | j 4418 | exp 18227 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.61 (1953-08-13) | 15.78 | nan | j 4419 | exp 18228 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.67 (1953-09-01) | 15.84 | 0.100 | j 4454 | exp 18242 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1953.69 (1953-09-09) | 15.85 | nan | j 4487 | exp 18252 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 13.01 | nan | j 4515 | exp 18263 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 15.89 | nan | j 4519 | exp 18266 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | faintest survivor
| 1953.75 (1953-10-02) | 12.85 | nan | j 4557 | exp 18272 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND | brightest survivor
| 1953.75 (1953-10-02) | 13.00 | nan | j 4558 | exp 18273 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1937.55 (1937-07-19) | 13.63 | nan | rh 7725 | exp 9916 | class -- | UNCERTAIN_CATALOG_MAG+CASE_BC_BLEND+LARGE_DRAD |
| 1939.53 (1939-07-13) | 13.72 | 0.104 | md 30210 | exp 10695 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1945.60 (1945-08-09) | 13.65 | 0.100 | j 409 | exp 14387 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND+LARGE_SMOOTHING_CORRECTION |
| 1946.65 (1946-08-25) | 13.98 | nan | ir 8976 | exp 15028 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 13.64 | 0.199 | j 4410 | exp 18223 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 13.92 | nan | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-10) | 13.65 | nan | j 4504 | exp 18260 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 13.92 | 0.223 | j 4664 | exp 18328 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 18272, j 4557, 1953-10-02, mag 12.85): cutout `cutouts/18272_j04557m0s0.fits`, 835x835 px; central 11x11 median 2642.0, border median 2587.0, peak near center 3447.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 18266, j 4519, 1953-09-11, mag 15.89): cutout `cutouts/18266_j04519m0s0.fits`, 835x835 px; central 11x11 median 3834.0, border median 3930.0, peak near center 4423.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202110.4+400205 (local_id 2059): median 14.460, robust sigma 0.122; points on this candidate's extreme plates: 8; their deviations from their own median on those plates (mag, positive = brighter): [0.09, -0.11, 0.18, -0.0, -0.07, -0.03, -0.32, -0.44].
- APASS_J202042.2+395125 (local_id 1565): median 13.409, robust sigma 0.142; points on this candidate's extreme plates: 9; their deviations from their own median on those plates (mag, positive = brighter): [-0.22, -0.5, 0.31, -0.17, 0.09, -0.55, 0.2, -0.32, -0.23].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 2062263942010391168 (type ROT, period 0.00 d) at 94 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N0331100530 at 15.3 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.25; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv, period changer.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 196 vs the screen's recorded 196 (match: True).

- **bflags blend check**: of 196 survivors, BLEND 147, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 147; 147 survivors carry a blend-family bflag, including 6 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 67 points; LS rerun: period 228.6 d (shift 26.5% vs baseline 311.2 d), power 0.268, FAP 1.18e-02, folded amplitude 0.37 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=113, median 14.17; shallow: n=83, median 13.66; Spearman(mag, lim) = 0.66 (p = 1.1e-25); deep-only LS: period 311.4 d, FAP 3.30e-05, amplitude 1.58 mag on 113 points.
- **All-neighbors check (30 arcsec)**: N0331100530 at 15.3 arcsec (stdmag 14.98); N0331100529 at 15.4 arcsec (stdmag 13.91, BRIGHTER than target); N033110044574 at 22.8 arcsec (stdmag None); N03311005906 at 24.3 arcsec (stdmag 17.46).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 18 source(s) within 30 arcsec. Gaia DR3 2061513284809577856 at 0.1 arcsec, G 12.53, BP-RP 1.49, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513284805712384 at 2.3 arcsec, G 17.20, BP-RP 1.58, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513284805711360 at 8.2 arcsec, G 19.87, BP-RP 2.14, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513280508342400 at 9.5 arcsec, G 19.49, BP-RP 2.33, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

