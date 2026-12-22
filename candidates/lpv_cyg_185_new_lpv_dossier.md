# Candidate Dossier: N0331100486 (field cyg, local_id 185) - LPV new_lpv

**Claim under critique:** candidate new long-period variable: period 433.5 d, folded amplitude 0.71 mag, no VSX entry within 20 arcsec.

## 1. Target identity
- Refcat text: N0331100486; APASS ref number 110331100486; local_id 185 in the cyg field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 304.93263 deg, Dec 40.03146 deg.
- APASS stdmag 14.49, color 2.06 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5009; measured detections (`magcal_magdep` finite): 816; non-detection (limiting-mag) rows: 4193.
- Time span of surviving detections: 1893.58 to 1989.81.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 327 of 816 detections rejected (40.1%).
- Separation > 15 arcsec from mean position: 7 rejected.
- SUSPECTED_DEFECT: 167 rejected.
- Surviving detections: 315 (detection rejection rate 61.4%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 13.911 mag; MAD 0.345; robust sigma 0.511; IQR 0.783; full range 13.11 to 16.65.
- Excess scatter vs the cyg field noise model: 1.75x; reduced chi-square 44.8 on 103 error-bearing points; Stetson J 1.61.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 433.5 +/- 11.5 d, power 0.177, Baluev FAP 1.84e-10; folded amplitude 0.71 mag (12-bin median range).
- Era split at 1948.5: era 1 period 473.9 +/- 6.2 d (n=158, 55 yr); era 2 period 436.7 +/- 23.4 d (n=157, 41 yr); delta 37.3 d = 8.2% at 1.5 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): does not fire.
- Century trend (context, not the claim): -0.11 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 256.4 d, power 0.094, FAP 4.57e-04; series-explained verdict: False. Per-series medians: ac: 13.58 (n=42); bm: 13.87 (n=6); dnb: 13.75 (n=54); i: 14.26 (n=14); ir: 14.47 (n=12); j: 14.64 (n=66); mc: 14.58 (n=33); md: 14.40 (n=9); rh: 13.65 (n=44); rl: 13.78 (n=28).
- Era split on the demeaned curve: era 1 104.1 d (FAP 5.3e-01), era 2 150.9 d (FAP 1.1e-02); changer verdict on demeaned data: False.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1929.50 (1929-07-03) | 13.11 | nan | ac 27560 | exp 7406 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND | brightest survivor
| 1934.67 (1934-09-01) | 13.29 | nan | ac 32318 | exp 8999 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1947.78 (1947-10-12) | 13.19 | 0.134 | rh 14371 | exp 15927 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1948.51 (1948-07-04) | 13.16 | 0.200 | rh 14526 | exp 16191 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1953.60 (1953-08-06) | 16.35 | 0.118 | j 4372 | exp 18176 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.60 (1953-08-07) | 16.36 | nan | j 4391 | exp 18193 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 16.65 | 0.092 | j 4419 | exp 18228 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD | faintest survivor
| 1953.66 (1953-08-31) | 16.51 | nan | j 4441 | exp 18236 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1953.67 (1953-09-01) | 16.37 | 0.122 | j 4454 | exp 18242 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1980.75 (1980-10-01) | 13.21 | nan | dnb 2631 | exp 18789 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1928.85 (1928-11-07) | 14.11 | nan | i 46971 | exp 7280 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+SXT_BLEND |
| 1929.50 (1929-07-03) | 14.20 | nan | md 24326 | exp 7408 | class -- | UNCERTAIN_CATALOG_MAG |
| 1934.54 (1934-07-17) | 13.72 | 0.129 | rl 223 | exp 8885 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1935.24 (1935-03-28) | 13.95 | 0.098 | rl 390 | exp 9104 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND+LARGE_DRAD |
| 1947.77 (1947-10-08) | 14.11 | nan | rh 14367 | exp 15899 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1947.84 (1947-11-02) | 13.86 | nan | ac 40495 | exp 16010 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1948.48 (1948-06-26) | 13.63 | nan | rh 14515 | exp 16181 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1948.51 (1948-07-05) | 13.99 | 0.130 | rh 14530 | exp 16195 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1953.53 (1953-07-14) | 13.79 | nan | j 4329 | exp 18127 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG+LARGE_DRAD |
| 1953.60 (1953-08-07) | 13.76 | nan | j 4386 | exp 18189 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-12) | 14.07 | 0.199 | j 4410 | exp 18223 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.61 (1953-08-13) | 13.99 | nan | j 4418 | exp 18227 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1953.69 (1953-09-10) | 14.02 | nan | j 4500 | exp 18257 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG |
| 1980.70 (1980-09-12) | 13.66 | 0.154 | dnb 2622 | exp 18788 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |
| 1981.64 (1981-08-21) | 13.67 | 0.184 | dnb 2841 | exp 18795 | class -- | UNCERTAIN_CATALOG_MAG+CASE_B_BLEND |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 7406, ac 27560, 1929-07-03, mag 13.11): cutout `cutouts/07406_ac27560m0s0.fits`, 835x835 px; central 11x11 median 3887.0, border median 3957.0, peak near center 4445.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 18228, j 4419, 1953-08-13, mag 16.65): cutout `cutouts/18228_j04419m0s0.fits`, 835x835 px; central 11x11 median 3815.0, border median 3771.0, peak near center 4356.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J202110.4+400205 (local_id 2059): median 14.460, robust sigma 0.122; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [0.07, 0.21, 0.18, 0.0, -0.0].
- APASS_J202042.2+395125 (local_id 1565): median 13.409, robust sigma 0.142; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [0.08, 0.04, 0.31, 0.06, -0.17].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: ZTF J201940.19+400137.6 (type EW, period 0.30 d) at 45 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N0331100489 at 15.2 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 2.06; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cyg: 79 eligible sources fetched (of 2700 refcat sources; eligibility in the run report), 74 screened, 67 with >= 60 surviving detections, 31 variable candidates period-searched in this field.
- All fields: 47 variable candidates period-searched; 36 with FAP < 0.01; this source's classification: candidate_new_lpv.


## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 315 vs the screen's recorded 315 (match: True).

- **bflags blend check**: of 315 survivors, BLEND 99, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 91; 99 survivors carry a blend-family bflag, including 3 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 167 points; LS rerun: period 244.5 d (shift 43.6% vs baseline 433.5 d), power 0.125, FAP 1.83e-02, folded amplitude 0.74 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=105, median 14.58; shallow: n=210, median 13.75; Spearman(mag, lim) = 0.78 (p = 2.0e-66); deep-only LS: period 622.8 d, FAP 4.57e-03, amplitude 1.43 mag on 105 points.
- **All-neighbors check (30 arcsec)**: N0331100489 at 15.2 arcsec (stdmag 14.49); N03311009139 at 15.3 arcsec (stdmag 16.65); N033110047054 at 16.9 arcsec (stdmag None); N033110047325 at 19.9 arcsec (stdmag None); N033110047324 at 22.0 arcsec (stdmag None); N03311009140 at 26.5 arcsec (stdmag 16.8); N03311008846 at 29.2 arcsec (stdmag 18.17).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 27 source(s) within 30 arcsec. Gaia DR3 2062264663568327680 at 0.4 arcsec, G 13.93, BP-RP 1.03, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264663554475648 at 1.4 arcsec, G 17.25, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264663558736000 at 12.5 arcsec, G 18.78, BP-RP 3.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264663565280256 at 13.2 arcsec, G 20.26, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

