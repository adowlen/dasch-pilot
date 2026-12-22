# Candidate dossier for adversarial critique

Dossier file: lpv_cyg_492_new_lpv_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: N0331100515 (field cyg, local_id 492) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 130.9 d, folded amplitude 1.22 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N0331100515; APASS ref number 110331100515; local_id 492 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.86761 deg, Dec 39.97163 deg.
- APASS stdmag 14.70, color 2.23 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5025; measured detections (`magcal_magdep` finite): 444; non-detection (limiting-mag) rows: 4581.
- Time span of surviving detections: 1893.58 to 1979.70.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 250 of 444 detections rejected (56.3%).
- Separation > 15 arcsec from mean position: 3 rejected.
- SUSPECTED_DEFECT: 13 rejected.
- Surviving detections: 178 (detection rejection rate 59.9%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.546 mag; MAD 0.187; robust sigma 0.277; IQR 0.448; full range 13.16 to 17.45.
- Excess scatter vs the cyg field noise model: 0.86x; reduced chi-square 27.2 on 48 error-bearing points; Stetson J 1.74.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 130.9 +/- 0.9 d, power 0.169, Baluev FAP 1.04e-04; folded amplitude 1.22 mag (12-bin median range).
- Era split at 1948.5: era 1 period 1267.2 +/- 56.0 d (n=89, 55 yr); era 2 period 131.4 +/- 1.2 d (n=89, 31 yr); delta 1135.9 d = 162.4% at 20.3 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.46 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 130.8 d, power 0.168, FAP 1.18e-04; series-explained verdict: False. Per-series medians: ac: 14.29 (n=5); dnb: 14.46 (n=9); dny: 16.00 (n=7); i: 14.44 (n=8); ir: 14.71 (n=20); j: 14.55 (n=53); mc: 14.59 (n=28); md: 14.60 (n=8); rh: 14.43 (n=24); rl: 14.51 (n=13).
- Era split on the demeaned curve: era 1 191.7 d (FAP 2.7e-01), era 2 178.8 d (FAP 5.3e-02); changer verdict on demeaned data: False.
- Window/shuffle check (20 magnitude shuffles at the true observation times): real power 0.169; shuffle best-power mean 0.079, max 0.162; shuffles peaking near this period at >= 80% of real power: 0/20.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1924.43 (1924-06-06) | 13.16 | nan | i 43614 | exp 6089 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | brightest survivor
| 1949.67 (1949-09-02) | 17.45 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG | faintest survivor
| 1953.60 (1953-08-06) | 16.84 | 0.112 | j 4372 | exp 18176 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.60 (1953-08-06) | 16.87 | nan | j 4373 | exp 18177 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 16.78 | nan | j 4442 | exp 18237 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 13.56 | nan | j 4515 | exp 18263 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-11) | 16.90 | nan | j 4521 | exp 18268 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.75 (1953-10-02) | 13.23 | nan | j 4557 | exp 18272 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.76 (1953-10-04) | 13.55 | nan | j 4583 | exp 18285 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.83 (1953-11-01) | 13.56 | nan | j 4650 | exp 18306 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1916.72 (1916-09-22) | 14.27 | 0.132 | mc 11229 | exp 4000 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1924.88 (1924-11-19) | 14.60 | nan | md 21138 | exp 6302 | class -- | UNCERTAIN_CATALOG_MAG |
| 1949.50 (1949-07-02) | 14.70 | 0.090 | mc 36419 | exp 16649 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1949.80 (1949-10-21) | 14.46 | nan | mc 36625 | exp 16958 | class -- | UNCERTAIN_CATALOG_MAG |
| 1952.62 (1952-08-15) | 14.43 | nan | mc 37338 | exp 17961 | class -- | UNCERTAIN_CATALOG_MAG |
| 1953.85 (1953-11-09) | 14.39 | nan | j 4666 | exp 18330 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 6089, i 43614, 1924-06-06, mag 13.16): cutout `cutouts/06089_i43614m0s0.fits`, 835x835 px; central 11x11 median 3577.0, border median 3602.0, peak near center 4022.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 17.45): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202057.7+395454 (local_id 1663): median 14.679, robust sigma 0.106; points on this candidate's extreme plates: 8; their deviations from their own median on those plates (mag, positive = brighter): [-0.04, 0.1, -0.12, 0.04, 0.12, 0.03, -0.02, -0.01].
- APASS_J202048.5+400518 (local_id 1301): median 15.264, robust sigma 0.116; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [0.0, 0.06, 0.01, -0.06, 0.07].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: ZTF J201936.06+395741.1 (type RS, period 1.80 d) at 97 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N03311006273 at 16.1 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.23; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 178 vs the screen's recorded 178 (match: True).

- **bflags blend check**: of 178 survivors, BLEND 20, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 3; 20 survivors carry a blend-family bflag, including 2 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 97 points; LS rerun: period 232.2 d (shift 77.4% vs baseline 130.9 d), power 0.094, FAP 9.86e-01, folded amplitude 0.24 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=107, median 14.70; shallow: n=71, median 14.42; Spearman(mag, lim) = 0.60 (p = 4.7e-19); deep-only LS: period 130.9 d, FAP 1.91e-05, amplitude 2.18 mag on 107 points.
- **All-neighbors check (30 arcsec)**: N03311006273 at 16.1 arcsec (stdmag 18.23); N03311006213 at 22.6 arcsec (stdmag 18.4).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 20 source(s) within 30 arcsec. Gaia DR3 2062264079449586432 at 0.1 arcsec, G 13.75, BP-RP 0.89, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264079449586560 at 2.8 arcsec, G 15.92, BP-RP 1.70, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264079441977344 at 3.7 arcsec, G 20.31, BP-RP 1.25, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264079441975936 at 5.8 arcsec, G 19.92, BP-RP 2.35, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

