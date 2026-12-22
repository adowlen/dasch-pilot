# Candidate Dossier: N033300071230 (field cyg, local_id 1068) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 131.2 d, folded amplitude 1.17 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N033300071230; APASS ref number 11033300071230; local_id 1068 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 305.02620 deg, Dec 39.84269 deg.
- APASS stdmag 14.61, color 2.20 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5018; measured detections (`magcal_magdep` finite): 446; non-detection (limiting-mag) rows: 4572.
- Time span of surviving detections: 1893.58 to 1988.84.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 201 of 446 detections rejected (45.1%).
- Separation > 15 arcsec from mean position: 16 rejected.
- SUSPECTED_DEFECT: 35 rejected.
- Surviving detections: 194 (detection rejection rate 56.5%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.348 mag; MAD 0.218; robust sigma 0.323; IQR 0.424; full range 12.39 to 18.42.
- Excess scatter vs the cyg field noise model: 1.13x; reduced chi-square 40.0 on 55 error-bearing points; Stetson J 1.32.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 131.2 +/- 1.0 d, power 0.132, Baluev FAP 1.65e-03; folded amplitude 1.17 mag (12-bin median range).
- Era split at 1946.6: era 1 period 112.5 +/- 0.4 d (n=97, 53 yr); era 2 period 113.3 +/- 1.0 d (n=97, 42 yr); delta 0.8 d = 0.7% at 0.7 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.46 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 131.2 d, power 0.129, FAP 2.26e-03; series-explained verdict: False. Per-series medians: ac: 13.46 (n=5); dnb: 14.12 (n=7); i: 14.18 (n=15); ir: 14.40 (n=18); j: 14.50 (n=62); mc: 14.46 (n=40); md: 14.34 (n=9); rh: 14.11 (n=18); rl: 14.37 (n=15).
- Era split on the demeaned curve: era 1 1024.9 d (FAP 5.9e-01), era 2 165.7 d (FAP 8.0e-02); changer verdict on demeaned data: False.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.132; shuffle best-power mean 0.071, max 0.131; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1933.75 (1933-10-01) | 12.39 | nan | ac 31401 | exp 8741 | class -- | UNCERTAIN_CATALOG_MAG | brightest survivor
| 1944.86 (1944-11-09) | 13.24 | 0.124 | rh 12810 | exp 14019 | class -- | UNCERTAIN_CATALOG_MAG |
| 1949.65 (1949-08-27) | 13.07 | nan | ac 41283 | exp 16859 | class -- | UNCERTAIN_CATALOG_MAG |
| 1949.67 (1949-09-02) | 18.42 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | faintest survivor
| 1953.60 (1953-08-06) | 17.02 | nan | j 4373 | exp 18177 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 16.89 | nan | j 4420 | exp 18229 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 16.92 | nan | j 4441 | exp 18236 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 16.92 | nan | j 4442 | exp 18237 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.31 | nan | j 4557 | exp 18272 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.76 (1953-10-04) | 13.18 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1933.62 (1933-08-16) | 14.46 | nan | mc 26658 | exp 8684 | class -- | UNCERTAIN_CATALOG_MAG |
| 1934.44 (1934-06-12) | 14.05 | nan | md 27280 | exp 8862 | class -- | UNCERTAIN_CATALOG_MAG |
| 1944.63 (1944-08-19) | 14.50 | nan | j 218 | exp 13748 | class -- | UNCERTAIN_CATALOG_MAG |
| 1945.50 (1945-07-01) | 14.19 | nan | j 285 | exp 14102 | class -- | UNCERTAIN_CATALOG_MAG |
| 1949.63 (1949-08-20) | 14.54 | 0.135 | mc 36483 | exp 16810 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG |
| 1949.80 (1949-10-21) | 14.50 | nan | mc 36625 | exp 16958 | class -- | UNCERTAIN_CATALOG_MAG |
| 1952.55 (1952-07-19) | 14.39 | nan | ir 11964 | exp 17909 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 14.64 | 0.097 | j 4406 | exp 18219 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 14.49 | nan | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 14.05 | 0.180 | j 4664 | exp 18328 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 8741, ac 31401, 1933-10-01, mag 12.39): cutout `cutouts/08741_ac31401m1s0.fits`, 835x835 px; central 11x11 median 4864.0, border median 4753.0, peak near center 4997.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 18.42): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 7; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, -0.12, -0.08, -0.05, 0.04, 0.03, -0.02].
- APASS_J202110.4+400205 (local_id 2059): median 14.460, robust sigma 0.122; points on this candidate's extreme plates: 7; their deviations from their own median on those plates (mag, positive = brighter): [-0.01, -0.14, 0.14, 0.0, 0.16, -0.32, -0.42].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia22dhk (type GCAS, period 0.00 d) at 28 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N0333000108330 at 14.4 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.20; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 194 vs the screen's recorded 194 (match: True).

- **bflags blend check**: of 194 survivors, BLEND 62, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 52; 62 survivors carry a blend-family bflag, including 2 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 104 points; LS rerun: period 103.8 d (shift 20.9% vs baseline 131.2 d), power 0.155, FAP 8.74e-02, folded amplitude 0.79 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=110, median 14.50; shallow: n=84, median 14.15; Spearman(mag, lim) = 0.69 (p = 1.5e-28); deep-only LS: period 111.6 d, FAP 8.46e-04, amplitude 1.75 mag on 110 points.
- **All-neighbors check (30 arcsec)**: N0333000108330 at 14.4 arcsec (stdmag None); N0333000108437 at 22.0 arcsec (stdmag None); N0333000108139 at 23.8 arcsec (stdmag None); N03330001468 at 27.6 arcsec (stdmag 14.52, BRIGHTER than target).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 23 source(s) within 30 arcsec. Gaia DR3 2061508852403252352 at 0.1 arcsec, G 13.57, BP-RP 0.97, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508852399269120 at 4.7 arcsec, G 19.10, BP-RP 2.09, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508848102017920 at 6.0 arcsec, G 19.40, BP-RP 2.20, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508646241570816 at 6.5 arcsec, G 21.18, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

