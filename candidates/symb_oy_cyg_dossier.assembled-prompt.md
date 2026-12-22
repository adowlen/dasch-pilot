# Candidate dossier for adversarial critique

Dossier file: symb_oy_cyg_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: OY Cyg (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star OY Cyg: eruption group 1945.82-1949.88: 76 points, 3 series (ir, j, mc), 44 nights, max +5.92 mag.

## 1. Target identity
- Name: OY Cyg; NODSV tier: suspected; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 298.6827 deg, Dec 39.2994 deg.
- DASCH APASS source: APASS_J195443.9+391757 (ref 419544391391757), stdmag 16.03, color 2.87; separation from NODSV position 0.62 arcsec; refcat extract 7257 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 4820; measured detections: 478; non-detection (limiting-mag) rows: 4342.
- Time span of surviving detections: 1900.36 to 1983.67.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 106 of 478 detections rejected (22.2%).
- Separation > 15 arcsec from mean position: 1 rejected.
- SUSPECTED_DEFECT: 7 rejected.
- Surviving detections: 364 (detection rejection rate 23.8%).

## 4. Post-cut statistics
- Median 15.353 mag; MAD 0.445; robust sigma 0.660; full range 9.43 to 16.29.
- Chi-square vs constant: reduced chi2 407.0 on 77 error-bearing points (of 364 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1945.82-1949.88, max +5.92 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1945.82 (1945-10-29) | 12.03 | n/a | ir 8160 | exp 14267 | 524416 | no |
| 1946.67 (1946-09-01) | 11.43 | 0.131 | ir 9001 | exp 14552 | 524416 | no |
| 1946.67 (1946-09-02) | 11.96 | 0.129 | ir 9020 | exp 14561 | 524416 | no |
| 1946.67 (1946-09-04) | 11.92 | 0.121 | ir 9029 | exp 14564 | 268959872 | no |
| 1947.53 (1947-07-15) | 11.85 | 0.157 | j 1592 | exp 14977 | 524416 | no |
| 1947.53 (1947-07-15) | 11.81 | 0.139 | j 1593 | exp 14978 | 524416 | no |
| 1947.54 (1947-07-16) | 11.98 | n/a | j 1599 | exp 14985 | 268959872 | no |
| 1947.54 (1947-07-16) | 11.75 | n/a | j 1600 | exp 14987 | 524416 | no |
| 1947.56 (1947-07-26) | 11.62 | 0.143 | j 1624 | exp 15018 | 524416 | no |
| 1947.57 (1947-07-28) | 11.72 | n/a | j 1634 | exp 15025 | 524416 | no |
| 1947.60 (1947-08-09) | 11.86 | n/a | j 1650 | exp 15062 | 524416 | no |
| 1947.61 (1947-08-12) | 11.84 | n/a | j 1664 | exp 15084 | 524416 | no |
| 1947.61 (1947-08-13) | 11.86 | 0.119 | j 1667 | exp 15097 | 524416 | no |
| 1947.65 (1947-08-26) | 11.97 | n/a | mc 35610 | exp 15212 | 524416 | no |
| 1947.72 (1947-09-19) | 12.18 | 0.085 | j 1759 | exp 15314 | 524416 | no |
| 1947.72 (1947-09-21) | 12.19 | 0.081 | j 1773 | exp 15322 | 524416 | no |
| 1947.73 (1947-09-24) | 12.16 | 0.094 | j 1790 | exp 15331 | 524416 | no |
| 1947.76 (1947-10-05) | 12.00 | n/a | j 1801 | exp 15365 | 524416 | no |
| 1947.76 (1947-10-06) | 12.01 | 0.114 | j 1811 | exp 15380 | 524416 | no |
| 1947.76 (1947-10-07) | 12.10 | 0.114 | j 1823 | exp 15390 | 524416 | no |
| 1947.78 (1947-10-13) | 12.25 | 0.181 | j 1851 | exp 15429 | 524416 | no |
| 1947.79 (1947-10-16) | 12.04 | n/a | j 1897 | exp 15457 | 524416 | no |
| 1947.80 (1947-10-21) | 12.04 | n/a | j 1912 | exp 15474 | 524416 | no |
| 1947.81 (1947-10-23) | 12.05 | n/a | j 1929 | exp 15496 | 524416 | no |
| 1947.86 (1947-11-10) | 11.97 | n/a | j 1950 | exp 15532 | 524416 | no |
| 1947.86 (1947-11-10) | 11.97 | n/a | j 1952 | exp 15534 | 524416 | no |
| 1947.86 (1947-11-11) | 11.96 | n/a | j 1954 | exp 15536 | 524416 | no |
| 1947.88 (1947-11-18) | 11.92 | n/a | j 1966 | exp 15553 | 524416 | no |
| 1947.88 (1947-11-19) | 11.83 | n/a | j 1968 | exp 15555 | 524416 | no |
| 1947.93 (1947-12-04) | 11.82 | 0.151 | j 2009 | exp 15572 | 524416 | no |
| 1947.93 (1947-12-06) | 11.82 | 0.161 | j 2012 | exp 15577 | 524416 | no |
| 1948.33 (1948-05-02) | 11.76 | n/a | j 2248 | exp 15681 | 8913024 | YES |
| 1948.46 (1948-06-17) | 11.69 | n/a | j 2267 | exp 15696 | 524416 | no |
| 1948.49 (1948-06-27) | 11.83 | 0.167 | j 2276 | exp 15700 | 524416 | no |
| 1948.50 (1948-07-02) | 12.06 | 0.134 | j 2290 | exp 15707 | 524416 | no |
| 1948.51 (1948-07-04) | 11.81 | 0.128 | j 2300 | exp 15713 | 524416 | no |
| 1948.52 (1948-07-10) | 11.86 | 0.130 | j 2317 | exp 15720 | 524416 | no |
| 1948.53 (1948-07-11) | 11.95 | n/a | j 2324 | exp 15725 | 524416 | no |
| 1948.53 (1948-07-11) | 11.93 | n/a | j 2325 | exp 15726 | 524416 | no |
| 1948.54 (1948-07-16) | 11.77 | 0.172 | j 2333 | exp 15731 | 524416 | no |
| 1948.56 (1948-07-25) | 11.80 | n/a | j 2342 | exp 15736 | 524416 | no |
| 1948.57 (1948-07-29) | 11.75 | 0.135 | j 2359 | exp 15745 | 524416 | no |
| 1948.57 (1948-07-29) | 11.78 | 0.138 | j 2362 | exp 15747 | 524416 | no |
| 1948.57 (1948-07-29) | 11.72 | n/a | j 2364 | exp 15748 | 524416 | no |
| 1948.60 (1948-08-07) | 11.71 | n/a | j 2377 | exp 15752 | 8913024 | YES |
| 1948.61 (1948-08-10) | 11.86 | 0.146 | j 2392 | exp 15759 | 524416 | no |
| 1948.61 (1948-08-11) | 11.14 | 0.202 | j 2396 | exp 15764 | 524416 | no |
| 1948.62 (1948-08-14) | 11.86 | 0.119 | j 2402 | exp 15780 | 524416 | no |
| 1948.65 (1948-08-27) | 12.01 | 0.208 | j 2431 | exp 15807 | 524416 | no |
| 1948.66 (1948-08-28) | 12.01 | n/a | j 2438 | exp 15820 | 524416 | no |
| 1948.66 (1948-08-30) | 11.81 | n/a | j 2442 | exp 15831 | 524416 | no |
| 1948.68 (1948-09-05) | 11.78 | 0.124 | j 2460 | exp 15844 | 524416 | no |
| 1948.68 (1948-09-05) | 11.85 | n/a | j 2463 | exp 15847 | 524416 | no |
| 1948.68 (1948-09-06) | 11.72 | 0.129 | j 2474 | exp 15849 | 524416 | no |
| 1948.68 (1948-09-07) | 11.71 | 0.123 | j 2479 | exp 15851 | 524416 | no |
| 1948.69 (1948-09-08) | 11.82 | 0.128 | j 2488 | exp 15860 | 524416 | no |
| 1948.69 (1948-09-08) | 12.03 | n/a | j 2490 | exp 15861 | 524416 | no |
| 1948.69 (1948-09-09) | 11.72 | n/a | j 2495 | exp 15862 | 524416 | no |
| 1948.70 (1948-09-12) | 12.06 | 0.114 | j 2508 | exp 15868 | 524416 | no |
| 1948.70 (1948-09-13) | 11.94 | n/a | j 2515 | exp 15870 | 524416 | no |
| 1948.70 (1948-09-13) | 11.86 | n/a | j 2517 | exp 15872 | 524416 | no |
| 1948.70 (1948-09-13) | 12.03 | 0.139 | j 2518 | exp 15873 | 524416 | no |
| 1948.70 (1948-09-13) | 12.04 | n/a | j 2520 | exp 15874 | 524416 | no |
| 1948.73 (1948-09-26) | 12.03 | n/a | j 2551 | exp 15891 | 524416 | no |
| 1948.77 (1948-10-10) | 12.19 | 0.125 | j 2622 | exp 15922 | 524416 | no |
| 1948.77 (1948-10-10) | 12.24 | 0.169 | j 2624 | exp 15923 | 524416 | no |
| 1949.41 (1949-05-29) | 12.44 | 0.123 | j 2982 | exp 16068 | 524416 | no |
| 1949.62 (1949-08-17) | 9.43 | n/a | j 3149 | exp 16423 | 277348480 | YES |
| 1949.75 (1949-10-02) | 12.37 | 0.149 | j 3325 | exp 16586 | 524416 | no |
| 1949.75 (1949-10-02) | 12.37 | 0.110 | mc 36581 | exp 16587 | 268959872 | no |
| 1949.75 (1949-10-02) | 12.20 | 0.141 | mc 36584 | exp 16590 | 268959872 | no |
| 1949.75 (1949-10-02) | 12.18 | 0.139 | mc 36585 | exp 16591 | 524416 | no |
| 1949.87 (1949-11-12) | 12.14 | 0.114 | j 3422 | exp 16622 | 524416 | no |
| 1949.87 (1949-11-13) | 12.08 | 0.125 | j 3425 | exp 16624 | 524416 | no |
| 1949.88 (1949-11-16) | 11.95 | 0.117 | mc 36656 | exp 16631 | 268959872 | no |
| 1949.88 (1949-11-16) | 11.90 | 0.124 | mc 36657 | exp 16632 | 268959872 | no |

### Group 2: 1968.72-1968.72, max +3.67 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1968.72 (1968-09-19) | 11.68 | 0.165 | dnr 118 | exp 18155 | 1572992 | no |

### Group 3: 1943.70-1943.71, max +3.42 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1943.70 (1943-09-13) | 11.99 | n/a | mc 33074 | exp 13056 | 524416 | no |
| 1943.71 (1943-09-16) | 11.93 | n/a | mc 33080 | exp 13062 | 524416 | no |

### Group 4: 1966.63-1966.63, max +1.96 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1966.63 (1966-08-19) | 13.39 | 0.174 | dny 1355 | exp 18134 | 524416 | no |

## 7. Plate cutouts
- j 3149 (1949-08-17, mag 9.43): cutout `cutouts/16423_j03149m0s0.fits`; central 11x11 median 6217, border median 4063, central excess 2154, peak near center 7663 ADU.
- ir 9001 (1946-09-01, mag 11.43): cutout `cutouts/14552_ir09001m0s0.fits`; central 11x11 median 4238, border median 3665, central excess 573, peak near center 6043 ADU.
- CONTROL mc 34810 (1946-09-01, mag 15.55, at the median): central excess 1066, peak 6367 ADU.

## 8. Comparison stars
- N03030318094 (stdmag 15.31, LC median 16.52): 3 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [-0.35, -0.02, -0.42].
- N03030318813 (stdmag 16.56, LC median 17.17): 47 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [-0.01, -0.02, -0.23, -0.08, -0.23, 0.4, 0.04, 0.17, -0.15, -0.11].

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 11232): type ZAND, period n/a d, mag range 14.8 - 16.2 p, outburst field --, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier suspected, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: N03030318364 at 22.7 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 2.87; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 80; corroborated groups: 1.

