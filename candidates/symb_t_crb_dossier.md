# Candidate Dossier: T CrB (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star T CrB: eruption group 1938.42-1942.23: 36 points, 7 series (ac, ai, ax, bm, fa, rh, rl), 29 nights, max +1.70 mag; eruption group 1943.24-1944.55: 8 points, 3 series (ac, ai, ax), 8 nights, max +1.43 mag.

## 1. Target identity
- Name: T CrB; NODSV tier: confirmed; NODSV outbursts flag: Yes, type: SyRN.
- Coordinates (NODSV): RA 239.8757 deg, Dec 25.9202 deg.
- DASCH APASS source: APASS_J155930.2+255513 (ref 415593021255513), stdmag 11.43, color 1.32; separation from NODSV position 0.15 arcsec; refcat extract 333 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 2882; measured detections: 2605; non-detection (limiting-mag) rows: 277.
- Time span of surviving detections: 1898.46 to 1989.57.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 1035 of 2605 detections rejected (39.7%).
- Separation > 15 arcsec from mean position: 87 rejected.
- SUSPECTED_DEFECT: 73 rejected.
- Surviving detections: 1410 (detection rejection rate 45.9%).

## 4. Post-cut statistics
- Median 11.314 mag; MAD 0.396; robust sigma 0.587; full range 8.59 to 12.62.
- Chi-square vs constant: reduced chi2 20.0 on 621 error-bearing points (of 1410 survivors).

## 5. Masking record (applied BEFORE flagging)
- Documented windows masked for this star: [[1865.5, 1867.5], [1945.75, 1947.0]]. Source: Recurrent nova eruptions 1866, 1946 (Schaefer 2010, ApJS 187, 275, Table 1).
- Points removed from flagging by masking: 30.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1938.42-1942.23, max +1.70 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1938.42 (1938-06-02) | 10.26 | 0.118 | ax 3783 | exp 10599 | 524288 | no |
| 1938.42 (1938-06-03) | 10.26 | 0.146 | ac 34315 | exp 10601 | 524288 | no |
| 1938.42 (1938-06-03) | 10.13 | 0.110 | rh 8344 | exp 10605 | 524288 | no |
| 1939.21 (1939-03-19) | 10.14 | 0.168 | ac 34819 | exp 10769 | 524416 | no |
| 1939.22 (1939-03-21) | 10.28 | 0.153 | ai 34596 | exp 10773 | 524288 | no |
| 1939.35 (1939-05-08) | 10.17 | 0.175 | ac 34894 | exp 10843 | 524288 | no |
| 1939.43 (1939-06-08) | 10.12 | 0.151 | ac 34959 | exp 10940 | 524288 | no |
| 1939.45 (1939-06-15) | 10.16 | 0.170 | bm 1348 | exp 10952 | 524288 | no |
| 1939.50 (1939-07-04) | 10.26 | 0.124 | ac 35000 | exp 10997 | 524288 | no |
| 1939.59 (1939-08-06) | 9.96 | 0.169 | ai 34876 | exp 11109 | 524288 | no |
| 1940.25 (1940-04-02) | 10.04 | 0.115 | ac 35651 | exp 11267 | 524288 | no |
| 1940.28 (1940-04-11) | 9.99 | 0.103 | ac 35664 | exp 11281 | 524288 | no |
| 1940.28 (1940-04-14) | 10.27 | 0.134 | fa 4222 | exp 11286 | 524288 | no |
| 1940.29 (1940-04-14) | 10.15 | 0.115 | ac 35668 | exp 11290 | 524288 | no |
| 1940.33 (1940-04-29) | 10.25 | 0.134 | ac 35682 | exp 11314 | 268959744 | no |
| 1940.35 (1940-05-06) | 10.29 | 0.149 | ai 35599 | exp 11325 | 524288 | no |
| 1940.35 (1940-05-08) | 10.23 | 0.185 | ai 35603 | exp 11329 | 524288 | no |
| 1940.36 (1940-05-10) | 10.09 | 0.198 | rl 3061 | exp 11337 | 524288 | no |
| 1940.36 (1940-05-10) | 10.20 | 0.134 | ai 35608 | exp 11339 | 524288 | no |
| 1940.36 (1940-05-11) | 10.23 | 0.107 | ai 35611 | exp 11345 | 524288 | no |
| 1940.42 (1940-06-02) | 10.28 | 0.104 | ac 35720 | exp 11393 | 524288 | no |
| 1940.50 (1940-07-03) | 10.02 | 0.125 | ac 35755 | exp 11464 | 524288 | no |
| 1940.94 (1940-12-09) | 10.00 | 0.112 | ac 36098 | exp 11597 | 524288 | no |
| 1941.14 (1941-02-22) | 10.31 | 0.143 | ai 36348 | exp 11615 | 524288 | no |
| 1941.18 (1941-03-06) | 10.23 | 0.105 | ac 36318 | exp 11625 | 524288 | no |
| 1941.21 (1941-03-20) | 9.61 | 0.167 | ac 36337 | exp 11637 | 8912896 | no |
| 1941.23 (1941-03-24) | 10.29 | 0.162 | ai 36429 | exp 11650 | 524288 | no |
| 1941.23 (1941-03-24) | 10.24 | 0.127 | ac 36353 | exp 11651 | 524288 | no |
| 1941.23 (1941-03-27) | 10.16 | 0.104 | ac 36356 | exp 11652 | 524288 | no |
| 1941.24 (1941-03-31) | 10.13 | 0.166 | ai 36444 | exp 11664 | 524288 | no |
| 1941.38 (1941-05-19) | 10.26 | 0.148 | ai 36525 | exp 11739 | 524288 | no |
| 1941.38 (1941-05-19) | 10.27 | 0.179 | fa 5351 | exp 11742 | 524288 | no |
| 1941.39 (1941-05-23) | 9.84 | 0.130 | ac 36432 | exp 11758 | 524288 | no |
| 1941.41 (1941-05-31) | 10.18 | 0.130 | ai 36545 | exp 11771 | 524288 | no |
| 1941.44 (1941-06-11) | 10.23 | 0.197 | ac 36449 | exp -1 | 8929280 | no |
| 1942.23 (1942-03-25) | 10.28 | 0.177 | ac 37159 | exp 12009 | 524288 | no |

### Group 2: 1943.24-1944.55, max +1.43 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1943.24 (1943-03-30) | 10.24 | 0.150 | ai 38150 | exp 12362 | 524288 | no |
| 1943.42 (1943-06-03) | 10.31 | 0.107 | ai 38217 | exp 12460 | 524288 | no |
| 1943.43 (1943-06-06) | 9.88 | 0.123 | ac 37840 | exp 12468 | 524288 | no |
| 1944.13 (1944-02-19) | 10.23 | 0.170 | ac 38270 | exp -1 | 540672 | no |
| 1944.30 (1944-04-20) | 10.19 | 0.130 | ai 38815 | exp 12657 | 524288 | no |
| 1944.31 (1944-04-23) | 10.28 | 0.154 | ai 38819 | exp 12658 | 524288 | no |
| 1944.33 (1944-04-30) | 10.18 | 0.189 | ac 38384 | exp 12670 | 524288 | no |
| 1944.55 (1944-07-20) | 10.28 | 0.155 | ax 4305 | exp 12825 | 524288 | no |

### Group 3: 1950.27-1950.39, max +1.19 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1950.27 (1950-04-09) | 10.18 | 0.118 | ac 41542 | exp 14538 | 524288 | no |
| 1950.39 (1950-05-22) | 10.12 | 0.113 | ac 41584 | exp 14692 | 524288 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 10602): type NR+ELL, period 227.5528 d, mag range 2.0 - 10.8 V, outburst field 2023, epoch 24. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag Yes, outburst type SyRN.
- Nearest APASS refcat neighbor: N13300315217 at 65.9 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 1.32; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 46; corroborated groups: 2.

