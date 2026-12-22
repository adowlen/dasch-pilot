# Candidate Dossier: APASS_J011835.1+585634 (field cas, local_id 1739) - LPV era_disagreement

**Claim under critique:** era-split period disagreement with both eras detecting a period: 376.7 d (era 1) vs 279.3 d (era 2), a 29.7% difference; the full-baseline period 362.3 d is alias-flagged and the formal changer rule does not fire.

## 1. Target identity
- Refcat text: APASS_J011835.1+585634; APASS ref number 401183511585634; local_id 1739 in the cas field session (LPV slice, Dec 21, 2026).
- Coordinates (APASS): RA 19.64632 deg, Dec 58.94287 deg.
- APASS stdmag 14.44, color 1.37 (red-giant band selection: stdmag 9.5-15.5, color >= 0.9 or unclassified).
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.

## 2. Light curve, pre-cut
- Rows returned: 5912; measured detections (`magcal_magdep` finite): 838; non-detection (limiting-mag) rows: 5074.
- Time span of surviving detections: 1891.07 to 1989.91.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 266 of 838 detections rejected (31.7%).
- Separation > 15 arcsec from mean position: 7 rejected.
- SUSPECTED_DEFECT: 144 rejected.
- Surviving detections: 421 (detection rejection rate 49.8%). Meteor-series points among survivors: 0.

## 4. Post-cut statistics and periodicity
- Median 14.137 mag; MAD 0.209; robust sigma 0.310; IQR 0.418; full range 13.35 to 14.93.
- Excess scatter vs the cas field noise model: 2.01x; reduced chi-square 6.4 on 113 error-bearing points; Stetson J 0.29.
- Lomb-Scargle (periods 80-2000 d, surviving detections): best period 362.3 +/- 1.8 d, power 0.099, Baluev FAP 1.23e-06; folded amplitude 0.61 mag (12-bin median range).
- ALIAS WARNING: the best period is within 1% of 365.25 d, a seasonal-sampling alias.
- Era split at 1945.8: era 1 period 376.7 +/- 13.8 d (n=211, 55 yr); era 2 period 279.3 +/- 2.7 d (n=210, 44 yr); delta 97.5 d = 29.7% at 6.9 sigma. Changer rule (>3 sigma, >2%, both eras FAP < 0.05): FIRES.
- Century trend (context, not the claim): -0.80 mag/century without meteor plates.
- Series-offset check (per-series medians subtracted, then identical LS): period 155.1 d, power 0.055, FAP 2.11e-02; series-explained verdict: False. Per-series medians: ac: 13.93 (n=48); dnb: 13.92 (n=96); dnr: 14.10 (n=8); dny: 13.98 (n=7); i: 14.28 (n=12); ir: 14.34 (n=61); mc: 14.54 (n=49); md: 14.45 (n=25); rh: 14.12 (n=86); rl: 14.17 (n=17).
- Era split on the demeaned curve: era 1 100.3 d (FAP 1.2e-02), era 2 459.3 d (FAP 1.0e+00); changer verdict on demeaned data: False.

## 5. Extreme points (brightest and faintest survivors)
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1929.00 (1929-01-01) | 14.78 | nan | mc 23946 | exp 9971 | class -- | none |
| 1929.76 (1929-10-05) | 14.85 | nan | mc 24520 | exp -1 | class ? | BAD_PLATE_QUALITY+RADIAL_BIN_9 |
| 1931.78 (1931-10-14) | 14.93 | 0.109 | mc 25690 | exp 11185 | class -- | SXT_BLEND | faintest survivor
| 1931.93 (1931-12-06) | 14.77 | nan | mc 25784 | exp 11315 | class -- | none |
| 1935.76 (1935-10-05) | 13.48 | nan | rh 6820 | exp 12546 | class -- | CASE_B_BLEND+LARGE_DRAD |
| 1935.93 (1935-12-07) | 13.48 | nan | ir 1062 | exp 12661 | class -- | LARGE_DRAD |
| 1944.78 (1944-10-12) | 13.44 | nan | ir 7428 | exp 18378 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_DATE+CASE_B_BLEND+LARGE_DRAD |
| 1946.77 (1946-10-07) | 14.79 | nan | ir 9237 | exp 19724 | class -- | none |
| 1947.64 (1947-08-24) | 13.48 | 0.178 | ac 40367 | exp 20180 | class -- | CASE_B_BLEND+LARGE_DRAD |
| 1973.84 (1973-11-02) | 13.35 | 0.168 | dnb 511 | exp 24128 | class -- | BAD_PLATE_QUALITY+UNCERTAIN_DATE+CASE_B_BLEND+LARGE_DRAD | brightest survivor

Nearest-in-time normal points (|dev| < 0.3 mag) for context:
| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |
|---|---|---|---|---|---|---|
| 1928.87 (1928-11-14) | 14.33 | nan | md 23818 | exp 9890 | class -- | none |
| 1929.01 (1929-01-04) | 14.36 | nan | md 23956 | exp 9989 | class -- | none |
| 1929.03 (1929-01-12) | 14.31 | nan | md 23979 | exp 10002 | class -- | none |
| 1929.77 (1929-10-10) | 14.25 | nan | md 24543 | exp 10261 | class -- | none |
| 1930.89 (1930-11-20) | 14.40 | nan | mc 25222 | exp 10832 | class -- | none |
| 1931.85 (1931-11-07) | 14.19 | nan | md 25733 | exp 11249 | class -- | none |
| 1931.93 (1931-12-06) | 13.91 | nan | md 25784 | exp 11314 | class -- | CASE_B_BLEND+LARGE_DRAD |
| 1935.75 (1935-09-30) | 14.03 | nan | ac 32846 | exp 12533 | class -- | CASE_B_BLEND |
| 1935.82 (1935-10-27) | 14.02 | nan | rl 637 | exp 12599 | class -- | CASE_B_BLEND |
| 1935.93 (1935-12-04) | 14.34 | 0.255 | ir 1024 | exp 12648 | class -- | LARGE_DRAD |
| 1935.98 (1935-12-25) | 14.17 | nan | ac 32975 | exp 12700 | class -- | CASE_B_BLEND |
| 1944.65 (1944-08-25) | 14.34 | 0.212 | ir 7281 | exp 18268 | class -- | BAD_PLATE_QUALITY |
| 1944.92 (1944-12-04) | 14.22 | nan | ac 38763 | exp 18504 | class -- | CASE_B_BLEND+LARGE_DRAD |
| 1946.76 (1946-10-04) | 14.10 | nan | ac 39865 | exp 19684 | class -- | CASE_B_BLEND |
| 1946.81 (1946-10-23) | 14.01 | nan | ac 39920 | exp 19845 | class -- | CASE_B_BLEND |
| 1947.03 (1947-01-11) | 13.84 | nan | ac 40044 | exp 20044 | class -- | CASE_B_BLEND+LARGE_DRAD |
| 1947.66 (1947-08-28) | 14.35 | nan | mc 35620 | exp 20208 | class -- | BAD_PLATE_QUALITY+LARGE_SMOOTHING_CORRECTION |
| 1973.73 (1973-09-26) | 13.98 | 0.182 | dnb 482 | exp 24126 | class -- | CASE_B_BLEND |
| 1973.89 (1973-11-21) | 14.07 | 0.155 | dnb 533 | exp 24129 | class -- | CASE_B_BLEND+LARGE_DRAD |

Red-emulsion caution: plates whose logbook class contains the digit "2" used red-sensitive emulsions; the class of every extreme plate is in the tables above.

## 6. Plate cutouts
- brightest survivor (exp 24128, dnb 511, 1973-11-02, mag 13.35): cutout `cutouts/24128_dnb00511m0s0.fits`, 835x835 px; central 11x11 median 2109.0, border median 2418.0, peak near center 2838.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).
- faintest survivor (exp 11185, mc 25690, 1931-10-14, mag 14.93): cutout `cutouts/11185_mc25690m0s0.fits`, 835x835 px; central 11x11 median 4313.0, border median 4187.0, peak near center 4907.0 (plate-scan ADU; a real stellar image shows a strong central concentration, a defect typically does not center on the catalog position).

## 7. Comparison stars
- APASS_J012043.3+590838 (local_id 1398): median 13.448, robust sigma 0.124; points on this candidate's extreme plates: 8; their deviations from their own median on those plates (mag, positive = brighter): [0.04, 0.02, -0.15, 0.13, 0.5, 0.12, 0.08, -0.08].
- APASS_J011922.3+585142 (local_id 1253): median 14.722, robust sigma 0.129; points on this candidate's extreme plates: 5; their deviations from their own median on those plates (mag, positive = brighter): [0.07, -0.17, 0.02, 0.18, -0.12].

## 8. Catalog cross-match
- VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.
- Nearest VSX entry at any distance: Gaia DR3 414001106072834944 (type ROT, period 0.00 d) at 126 arcsec. In crowded plane fields, a bright variable within ~30-60 arcsec is a photometric contamination suspect for a faint target; compare its period (and harmonics) with this candidate's before crediting novelty.
- Gaia DR3 variability tables could not be queried: the ESA and AIP TAP services returned 503 from this environment on 2026-12-21 (CDS Vizier/SIMBAD 404). Novelty statements in this dossier rest on VSX alone.
- Nearest refcat neighbor: N311302216774 at 13.5 arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.
- Candidate APASS color 1.37; see the red-emulsion note in section 5.

## 9. Look-elsewhere accounting
- Field cas: 94 eligible sources fetched (of 3360 refcat sources; eligibility in the run report), 85 screened, 73 with >= 60 surviving detections, 2 variable candidates period-searched in this field.
- All fields: 36 variable candidates period-searched; 29 with FAP < 0.01; this source's classification: unclassified.

