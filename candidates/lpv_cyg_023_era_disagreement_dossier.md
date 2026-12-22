# Candidate Dossier: N0331100500 (field cyg, local_id 23) - LPV era_disagreement

**Claim under critique:** era-split period disagreement with both eras detecting a period: 1582.8 d (era 1) vs 1265.0 d (era 2), a 22.3% difference; the full-baseline period 1312.8 d is alias-flagged and the formal changer rule does not fire.

## 1. Target identity
- Refcat text: N0331100500; APASS ref number 110331100500; local_id 23 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.97974 deg, Dec 40.01237 deg.
- APASS stdmag 13.70, color 1.92 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5069; measured detections (`magcal_magdep` finite): 1799; non-detection (limiting-mag) rows: 3270.
- Time span of surviving detections: 1893.58 to 1989.81.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 636 of 1799 detections rejected (35.4%).
- Separation > 15 arcsec from mean position: 24 rejected.
- SUSPECTED_DEFECT: 282 rejected.
- Surviving detections: 857 (detection rejection rate 52.4%). Meteor-series points among survivors: 18.

## 4. Post-cut statistics and periodicity
- Median 12.519 mag; MAD 0.168; robust sigma 0.248; IQR 0.457; full range 11.50 to 16.91.
- Excess scatter vs the cyg field noise model: 0.85x; reduced chi-square 30.1 on 354 error-bearing points; Stetson J 1.65.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 1312.8 +/- 105.4 d, power 0.118, Baluev FAP 5.48e-20; folded amplitude 1.08 mag (12-bin median range).
- Era split at 1945.5: era 1 period 1582.8 +/- 72.6 d (n=429, 52 yr); era 2 period 1265.0 +/- 138.5 d (n=428, 44 yr); delta 317.8 d = 22.3% at 2.0 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): +0.15 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 348.1 d, power 0.031, FAP 9.23e-03; series-explained verdict: True. Per-series medians: ac: 12.44 (n=244); ai: 12.46 (n=18); ay: 12.63 (n=5); bm: 12.46 (n=12); ca: 12.63 (n=6); dnb: 12.54 (n=144); dnr: 14.37 (n=6); dny: 13.73 (n=16); i: 13.83 (n=40); ir: 13.98 (n=12); j: 14.18 (n=73); mc: 13.98 (n=40); md: 13.82 (n=12); rh: 12.42 (n=177); rl: 12.44 (n=34).
- Era split on the demeaned curve: era 1 235.7 d (FAP 7.8e-01), era 2 91.3 d (FAP 2.0e-02); changer verdict on demeaned data: False.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1911.31 (1911-04-25) | 11.83 | nan | me 1065 | exp 2676 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1916.60 (1916-08-08) | 11.89 | nan | ac 17796 | exp 3943 | class -- | UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1924.60 (1924-08-06) | 11.50 | 0.198 | ay 186 | exp 6196 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | brightest survivor
| 1934.60 (1934-08-07) | 11.79 | 0.227 | rl 276 | exp 8928 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1949.67 (1949-09-02) | 16.91 | nan | j 3225 | exp 16884 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_SMOOTHING_CORRECTION | faintest survivor
| 1950.46 (1950-06-19) | 11.84 | 0.145 | rh 15360 | exp 17111 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1953.60 (1953-08-06) | 15.74 | nan | j 4373 | exp 18177 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.60 (1953-08-07) | 15.78 | nan | j 4392 | exp 18194 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.66 (1953-08-31) | 15.90 | nan | j 4442 | exp 18237 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-09) | 15.90 | nan | j 4487 | exp 18252 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1910.98 (1910-12-22) | 12.23 | 0.215 | ac 12225 | exp 2660 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1911.70 (1911-09-13) | 12.35 | 0.139 | ac 12554 | exp 2788 | class -- | UNCERTAIN_CATALOG_MAG |
| 1915.85 (1915-11-07) | 12.57 | nan | ac 16937 | exp 3783 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1917.24 (1917-03-31) | 12.49 | nan | ac 18743 | exp 4164 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1924.59 (1924-08-03) | 12.46 | nan | ay 183 | exp 6193 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1927.25 (1927-04-03) | 12.63 | nan | ay 1420 | exp 6794 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1934.56 (1934-07-23) | 12.35 | nan | ac 32229 | exp 8908 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1934.60 (1934-08-08) | 12.61 | 0.115 | rl 279 | exp 8935 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1949.65 (1949-08-27) | 12.52 | nan | ac 41283 | exp 16859 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1950.43 (1950-06-06) | 12.39 | nan | ac 41597 | exp 17048 | class -- | RADIAL_BIN_9+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1950.46 (1950-06-16) | 12.24 | 0.156 | ac 41621 | exp 17100 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1950.62 (1950-08-14) | 12.49 | nan | ac 41709 | exp 17403 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1952.69 (1952-09-09) | 12.52 | nan | rh 15877 | exp 18065 | class -- | UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1962.51 (1962-07-05) | 12.63 | nan | dnb 5 | exp 18429 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LOW_ALTITUDE |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 6196, ay 186, 1924-08-06, mag 11.50): cutout `cutouts/06196_ay00186m0s0.fits`, 835x835 px; central 11x11 median 1244.0, border median 1698.0, peak near center 2152.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 16884, j 3225, 1949-09-02, mag 16.91): cutout `cutouts/16884_j03225m0s0.fits`, 835x835 px; central 11x11 median 3645.0, border median 3656.0, peak near center 3961.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202042.5+400820 (local_id 1526): median 13.208, robust sigma 0.178; points on this candidate's extreme plates: 6; their deviations from their own median on those plates (mag, positive = brighter): [-0.0, -0.06, 0.17, 0.26, 0.15, 0.1].
- N033300068187 (local_id 2536): median 13.066, robust sigma 0.202; points on this candidate's extreme plates: 3; their deviations from their own median on those plates (mag, positive = brighter): [0.03, 0.28, 0.85].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: ZTF J201952.74+400058.6 (type RS, period 2.71 d) at 31 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N033110046492 at 10.8 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 1.92; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 36 variable candidates period-searched; 29 with FAP < 0.01; this source's classification: series_artifact_suspect.

