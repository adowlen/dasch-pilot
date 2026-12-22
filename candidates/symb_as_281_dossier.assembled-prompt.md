# Candidate dossier for adversarial critique

Dossier file: symb_as_281_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: AS 281 (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star AS 281: eruption group 1950.32-1954.42: 73 points, 2 series (b, mf), 28 nights, max +3.81 mag.

## 1. Target identity
- Name: AS 281; NODSV tier: confirmed; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 272.6827 deg, Dec -27.9639 deg.
- DASCH APASS source: S30123211042 (ref 1230123211042), stdmag 14.96, color 2.64; separation from NODSV position 0.2 arcsec; refcat extract 23862 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 2907; measured detections: 494; non-detection (limiting-mag) rows: 2413.
- Time span of surviving detections: 1893.33 to 1954.42.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 176 of 494 detections rejected (35.6%).
- Separation > 15 arcsec from mean position: 0 rejected.
- SUSPECTED_DEFECT: 34 rejected.
- Surviving detections: 284 (detection rejection rate 42.5%).

## 4. Post-cut statistics
- Median 14.562 mag; MAD 0.244; robust sigma 0.362; full range 10.75 to 15.69.
- Chi-square vs constant: reduced chi2 62.1 on 44 error-bearing points (of 284 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1950.32-1954.42, max +3.81 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1950.32 (1950-04-28) | 12.13 | n/a | mf 38864 | exp 10302 | 270221440 | no |
| 1950.38 (1950-05-18) | 12.33 | n/a | mf 38894 | exp 10334 | 1769600 | no |
| 1950.39 (1950-05-21) | 12.07 | n/a | mf 38939 | exp 10360 | 270205056 | no |
| 1950.39 (1950-05-21) | 11.98 | n/a | mf 38941 | exp 10361 | 270205056 | no |
| 1951.29 (1951-04-16) | 12.17 | n/a | mf 39509 | exp 10766 | 1769600 | no |
| 1951.29 (1951-04-17) | 12.38 | n/a | mf 39513 | exp 10768 | 10158208 | YES |
| 1951.29 (1951-04-17) | 12.25 | n/a | mf 39514 | exp 10769 | 1769600 | no |
| 1951.29 (1951-04-17) | 12.08 | n/a | mf 39516 | exp 10771 | 68878464 | no |
| 1951.29 (1951-04-17) | 12.31 | n/a | mf 39517 | exp 10772 | 1769600 | no |
| 1951.29 (1951-04-17) | 12.28 | 0.135 | mf 39518 | exp 10773 | 337313920 | no |
| 1951.45 (1951-06-12) | 12.25 | n/a | mf 39592 | exp 10801 | 1769600 | no |
| 1951.67 (1951-09-03) | 12.13 | n/a | mf 39661 | exp 10888 | 1769600 | no |
| 1951.67 (1951-09-03) | 12.19 | n/a | mf 39662 | exp 10889 | 1769600 | no |
| 1951.68 (1951-09-04) | 12.29 | n/a | mf 39669 | exp 10895 | 1769600 | no |
| 1951.68 (1951-09-04) | 12.06 | n/a | mf 39670 | exp 10896 | 721024 | no |
| 1951.68 (1951-09-04) | 12.13 | n/a | mf 39671 | exp 10897 | 10158208 | YES |
| 1951.68 (1951-09-06) | 11.30 | 0.143 | mf 39678 | exp 10900 | 278593664 | YES |
| 1951.68 (1951-09-06) | 12.38 | n/a | mf 39679 | exp 10901 | 721024 | no |
| 1951.68 (1951-09-06) | 12.24 | n/a | mf 39680 | exp 10903 | 1769600 | no |
| 1951.68 (1951-09-07) | 12.41 | n/a | mf 39685 | exp 10905 | 1769600 | no |
| 1952.34 (1952-05-02) | 12.18 | n/a | mf 40014 | exp 10965 | 1769600 | no |
| 1952.34 (1952-05-03) | 12.45 | n/a | mf 40028 | exp 10969 | 270205056 | no |
| 1952.54 (1952-07-16) | 12.01 | n/a | mf 40170 | exp 11068 | 721024 | no |
| 1952.54 (1952-07-16) | 11.96 | n/a | mf 40171 | exp 11069 | 1769600 | no |
| 1952.54 (1952-07-16) | 12.04 | n/a | mf 40172 | exp 11070 | 68878464 | no |
| 1952.54 (1952-07-16) | 11.92 | n/a | mf 40173 | exp 11071 | 1769600 | no |
| 1952.55 (1952-07-20) | 12.08 | n/a | mf 40180 | exp 11089 | 1785984 | no |
| 1952.55 (1952-07-20) | 12.07 | n/a | mf 40181 | exp 11090 | 721024 | no |
| 1952.55 (1952-07-20) | 11.95 | n/a | mf 40183 | exp 11094 | 270205056 | no |
| 1952.55 (1952-07-20) | 12.24 | n/a | mf 40184 | exp 11095 | 270205056 | no |
| 1952.57 (1952-07-27) | 12.10 | n/a | mf 40187 | exp 11129 | 1769600 | no |
| 1952.57 (1952-07-27) | 12.02 | n/a | mf 40188 | exp 11130 | 1769600 | no |
| 1952.57 (1952-07-27) | 12.06 | n/a | mf 40189 | exp 11131 | 1769600 | no |
| 1952.57 (1952-07-27) | 12.11 | n/a | mf 40190 | exp 11132 | 270205056 | no |
| 1952.57 (1952-07-27) | 12.25 | n/a | mf 40191 | exp 11134 | 337313920 | no |
| 1952.57 (1952-07-28) | 12.12 | n/a | mf 40195 | exp 11141 | 721024 | no |
| 1952.57 (1952-07-28) | 12.05 | n/a | mf 40196 | exp 11142 | 1769600 | no |
| 1952.57 (1952-07-28) | 11.92 | n/a | mf 40198 | exp 11144 | 1769600 | no |
| 1952.58 (1952-07-29) | 12.36 | n/a | mf 40204 | exp 11154 | 337313920 | no |
| 1952.60 (1952-08-08) | 12.34 | n/a | mf 40218 | exp 11171 | 68878464 | no |
| 1952.61 (1952-08-11) | 11.86 | 0.209 | mf 40225 | exp 11184 | 270205056 | no |
| 1952.62 (1952-08-14) | 12.70 | n/a | mf 40238 | exp 11211 | 270205056 | no |
| 1952.62 (1952-08-15) | 12.09 | 0.296 | mf 40241 | exp 11219 | 270205056 | no |
| 1952.64 (1952-08-22) | 12.24 | n/a | mf 40256 | exp 11275 | 68878464 | no |
| 1952.65 (1952-08-24) | 12.48 | n/a | mf 40257 | exp 11277 | 270205056 | no |
| 1952.65 (1952-08-24) | 11.99 | n/a | mf 40260 | exp 11280 | 1769600 | no |
| 1952.65 (1952-08-27) | 10.75 | 0.349 | mf 40267 | exp 11303 | 270205056 | no |
| 1952.66 (1952-08-28) | 12.06 | n/a | mf 40268 | exp 11306 | 1769600 | no |
| 1952.66 (1952-08-28) | 12.17 | n/a | mf 40271 | exp 11307 | 68878464 | no |
| 1952.66 (1952-08-28) | 11.94 | 0.178 | mf 40272 | exp 11309 | 1769600 | no |
| 1952.66 (1952-08-28) | 11.91 | n/a | mf 40273 | exp 11310 | 270205056 | no |
| 1952.66 (1952-08-28) | 11.94 | n/a | mf 40274 | exp 11311 | 1769600 | no |
| 1952.70 (1952-09-12) | 12.39 | n/a | mf 40288 | exp 11327 | 68878464 | no |
| 1953.53 (1953-07-12) | 12.35 | n/a | b 76706 | exp 11456 | 1769600 | no |
| 1953.53 (1953-07-12) | 12.43 | n/a | mf 40589 | exp 11460 | 270205056 | no |
| 1953.58 (1953-07-30) | 11.91 | n/a | b 76714 | exp 11466 | 1769600 | no |
| 1953.58 (1953-07-31) | 12.10 | n/a | b 76726 | exp 11476 | 721024 | no |
| 1953.58 (1953-08-01) | 12.07 | 0.152 | b 76735 | exp 11485 | 1769600 | no |
| 1953.58 (1953-08-01) | 12.05 | 0.136 | b 76737 | exp 11488 | 1769600 | no |
| 1953.58 (1953-08-01) | 11.62 | n/a | b 76742 | exp 11491 | 1769600 | no |
| 1953.59 (1953-08-03) | 12.02 | 0.234 | b 76744 | exp 11499 | 68878464 | no |
| 1953.59 (1953-08-03) | 12.00 | n/a | mf 40596 | exp 11509 | 270205056 | no |
| 1953.59 (1953-08-04) | 12.31 | n/a | mf 40601 | exp 11525 | 270205056 | no |
| 1953.60 (1953-08-07) | 12.01 | n/a | mf 40606 | exp 11550 | 270205056 | no |
| 1953.61 (1953-08-11) | 12.03 | 0.200 | mf 40609 | exp 11559 | 270205056 | no |
| 1953.67 (1953-09-03) | 11.89 | 0.207 | mf 40624 | exp 11579 | 270205056 | no |
| 1953.68 (1953-09-05) | 12.34 | n/a | mf 40628 | exp -1 | 270205056 | no |
| 1953.68 (1953-09-06) | 12.37 | 0.384 | mf 40631 | exp 11594 | 270205056 | no |
| 1953.71 (1953-09-15) | 12.73 | n/a | mf 40640 | exp 11601 | 270205056 | no |
| 1953.71 (1953-09-15) | 12.16 | 0.231 | mf 40641 | exp 11602 | 721024 | no |
| 1954.42 (1954-06-02) | 11.70 | n/a | mf 40783 | exp 11605 | 721024 | no |
| 1954.42 (1954-06-02) | 11.89 | n/a | mf 40784 | exp 11606 | 1769600 | no |
| 1954.42 (1954-06-04) | 12.27 | n/a | mf 40825 | exp 11615 | 1769600 | no |

## 7. Plate cutouts
- mf 40267 (1952-08-27, mag 10.75): cutout `cutouts/11303_mf40267m1s0.fits`; central 11x11 median 7022, border median 5736, central excess 1286, peak near center 7584 ADU.
- b 76742 (1953-08-01, mag 11.62): cutout `cutouts/11491_b76742m0s0.fits`; central 11x11 median 5343, border median 4233, central excess 1110, peak near center 6272 ADU.
- CONTROL mf 15476 (1931-05-18, mag 14.68, at the median): central excess 937, peak 6895 ADU.

## 8. Comparison stars
- S30123211053 (stdmag 13.80, LC median 13.72): 29 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [-0.47, -0.21, -0.07, -0.55, 0.22, 0.27, 0.01, -1.03, -0.32, 0.11].
- S301232146369 (stdmag 14.80, LC median 14.90): 20 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [-1.01, -0.79, -1.14, -0.82, -0.9, -0.94, -1.5, -1.31, -1.58, -2.22].

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 241081): type ZAND, period 533 d, mag range n/a, outburst field --, epoch 02. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: S301232146967 at 7.2 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 2.64; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 73; corroborated groups: 1.

