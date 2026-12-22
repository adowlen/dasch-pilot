# Candidate Dossier: N03311001106 (field cyg, local_id 172) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 1269.3 d, folded amplitude 1.25 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N03311001106; APASS ref number 1103311001106; local_id 172 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 305.05759 deg, Dec 39.96108 deg.
- APASS stdmag 15.03, color 2.13 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5031; measured detections (`magcal_magdep` finite): 681; non-detection (limiting-mag) rows: 4350.
- Time span of surviving detections: 1893.58 to 1986.81.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 292 of 681 detections rejected (42.9%).
- Separation > 15 arcsec from mean position: 6 rejected.
- SUSPECTED_DEFECT: 53 rejected.
- Surviving detections: 330 (detection rejection rate 51.5%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.068 mag; MAD 0.279; robust sigma 0.414; IQR 0.644; full range 10.61 to 18.34.
- Excess scatter vs the cyg field noise model: 1.45x; reduced chi-square 18.0 on 99 error-bearing points; Stetson J 1.10.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 1269.3 +/- 78.1 d, power 0.135, Baluev FAP 1.51e-07; folded amplitude 1.25 mag (12-bin median range).
- Era split at 1947.8: era 1 period 127.2 +/- 0.6 d (n=165, 54 yr); era 2 period 285.5 +/- 6.9 d (n=165, 39 yr); delta 158.3 d = 76.7% at 23.0 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.30 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 284.9 d, power 0.069, FAP 1.88e-02; series-explained verdict: False. Per-series medians: ac: 13.86 (n=33); dnb: 14.06 (n=55); dny: 15.29 (n=13); i: 14.01 (n=19); ir: 14.49 (n=10); j: 14.65 (n=57); mc: 14.57 (n=32); md: 14.29 (n=11); rh: 13.84 (n=63); rl: 13.97 (n=28).
- Era split on the demeaned curve: era 1 152.6 d (FAP 6.2e-01), era 2 179.3 d (FAP 8.3e-03); changer verdict on demeaned data: False.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.135; shuffle best-power mean 0.044, max 0.068; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1919.56 (1919-07-26) | 10.61 | nan | ac 21628 | exp 4907 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND | brightest survivor
| 1923.76 (1923-10-07) | 12.73 | 0.129 | i 42789 | exp 5963 | class -- | BAD_PLATE_QUALITY+RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD+LARGE_SMOOTHING_CORRECTION |
| 1934.81 (1934-10-25) | 12.90 | nan | ac 32411 | exp 9062 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1939.68 (1939-09-06) | 11.16 | nan | rh 9071 | exp 10963 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1949.67 (1949-09-02) | 18.34 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | faintest survivor
| 1953.60 (1953-08-06) | 16.94 | nan | j 4372 | exp 18176 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 16.98 | nan | j 4411 | exp 18224 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 16.95 | nan | j 4419 | exp 18228 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 16.88 | nan | j 4420 | exp 18229 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1953.76 (1953-10-04) | 13.30 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1916.72 (1916-09-22) | 14.32 | 0.132 | mc 11229 | exp 4000 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1924.21 (1924-03-17) | 14.02 | nan | i 43267 | exp 6058 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1934.55 (1934-07-19) | 14.05 | nan | rl 237 | exp 8894 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1934.90 (1934-11-25) | 13.91 | nan | ac 32462 | exp 9087 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1939.46 (1939-06-18) | 14.34 | nan | rl 2460 | exp 10634 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1939.79 (1939-10-15) | 13.97 | nan | bm 1569 | exp 11197 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1948.77 (1948-10-08) | 13.86 | 0.180 | rh 14805 | exp 16354 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1950.43 (1950-06-08) | 14.01 | nan | rh 15336 | exp 17060 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1953.53 (1953-07-14) | 14.06 | nan | j 4329 | exp 18127 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 14.12 | 0.199 | j 4410 | exp 18223 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 13.78 | nan | j 4418 | exp 18227 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 14.35 | nan | j 4489 | exp 18254 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-10) | 13.79 | nan | j 4501 | exp 18258 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 14.35 | nan | j 4666 | exp 18330 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 4907, ac 21628, 1919-07-26, mag 10.61): cutout `cutouts/04907_ac21628m0s0.fits`, 835x835 px; central 11x11 median 2249.0, border median 2246.0, peak near center 2343.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 18.34): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 6; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, 0.1, 0.02, 0.08, -0.08, -0.02].
- APASS_J202110.4+400205 (local_id 2059): median 14.460, robust sigma 0.122; points on this candidate's extreme plates: 6; their deviations from their own median on those plates (mag, positive = brighter): [-0.01, 0.07, 0.08, 0.18, 0.14, -0.42].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: ZTF J202006.31+395841.9 (type SR, period 388.19 d) at 106 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N03311001107 at 12.8 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.13; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 330 vs the screen's recorded 330 (match: True).

- **bflags blend check**: of 330 survivors, BLEND 111, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 100; 111 survivors carry a blend-family bflag, including 4 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 184 points; LS rerun: period 191.6 d (shift 84.9% vs baseline 1269.3 d), power 0.094, FAP 1.42e-01, folded amplitude 0.51 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=112, median 14.69; shallow: n=218, median 13.97; Spearman(mag, lim) = 0.70 (p = 3.3e-49); deep-only LS: period 283.9 d, FAP 4.10e-03, amplitude 2.41 mag on 112 points.
- **All-neighbors check (30 arcsec)**: N03311001107 at 12.8 arcsec (stdmag 15.13); N033110044511 at 15.3 arcsec (stdmag None); N03311005543 at 20.7 arcsec (stdmag 18.01); N033110044496 at 29.8 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 16 source(s) within 30 arcsec. Gaia DR3 2061518404410546560 at 0.1 arcsec, G 13.71, BP-RP 0.97, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404411770752 at 10.5 arcsec, G 20.31, BP-RP 2.20, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404410546304 at 12.9 arcsec, G 13.75, BP-RP 1.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404410548608 at 14.9 arcsec, G 19.62, BP-RP 3.21, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

