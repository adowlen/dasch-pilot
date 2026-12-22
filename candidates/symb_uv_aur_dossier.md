# Candidate Dossier: UV Aur (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star UV Aur: eruption group 1973.97-1978.84: 17 points, 3 series (dnb, dnr, dny), 15 nights, max +3.37 mag; eruption group 1969.93-1971.06: 7 points, 2 series (dnr, dny), 4 nights, max +3.13 mag; eruption group 1981.97-1983.13: 6 points, 2 series (dnb, dny), 6 nights, max +2.16 mag; eruption group 1914.12-1916.14: 6 points, 2 series (ac, mc), 6 nights, max +2.04 mag; eruption group 1940.02-1940.12: 4 points, 2 series (ai, fa), 4 nights, max +1.37 mag; eruption group 1911.83-1911.87: 2 points, 2 series (ac, ai), 2 nights, max +1.04 mag.

## 1. Target identity
- Name: UV Aur; NODSV tier: confirmed; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 80.4538 deg, Dec 32.5111 deg.
- DASCH APASS source: APASS_J052148.9+323040 (ref 405214891323040), stdmag 11.16, color -88.84; separation from NODSV position 0.27 arcsec; refcat extract 2037 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 4344; measured detections: 4056; non-detection (limiting-mag) rows: 288.
- Time span of surviving detections: 1887.15 to 1989.92.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 1012 of 4056 detections rejected (25.0%).
- Separation > 15 arcsec from mean position: 122 rejected.
- SUSPECTED_DEFECT: 150 rejected.
- Surviving detections: 2772 (detection rejection rate 31.7%).

## 4. Post-cut statistics
- Median 10.905 mag; MAD 0.138; robust sigma 0.205; full range 7.54 to 11.86.
- Chi-square vs constant: reduced chi2 13.8 on 1305 error-bearing points (of 2772 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1973.97-1978.84, max +3.37 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1973.97 (1973-12-19) | 8.95 | 0.120 | dnr 414 | exp 16970 | 524416 | no |
| 1974.13 (1974-02-18) | 8.16 | 0.215 | dnr 453 | exp 16976 | 524416 | no |
| 1974.20 (1974-03-14) | 7.94 | 0.216 | dnr 460 | exp 16979 | 524416 | no |
| 1974.78 (1974-10-14) | 7.54 | 0.129 | dnr 557 | exp 16981 | 524416 | no |
| 1975.09 (1975-02-01) | 8.51 | 0.102 | dnr 601 | exp 16992 | 524416 | no |
| 1975.09 (1975-02-02) | 8.87 | 0.090 | dnr 602 | exp 16994 | 524416 | no |
| 1975.11 (1975-02-09) | 8.17 | 0.156 | dnr 612 | exp 16996 | 524416 | no |
| 1976.00 (1976-01-02) | 9.81 | n/a | dnb 1223 | exp 17008 | 540672 | no |
| 1976.23 (1976-03-24) | 8.29 | 0.139 | dnr 781 | exp 17015 | 524416 | no |
| 1977.03 (1977-01-13) | 7.84 | n/a | dnr 842 | exp 17023 | 524416 | no |
| 1977.11 (1977-02-09) | 8.08 | 0.301 | dnr 860 | exp 17027 | 524416 | no |
| 1977.22 (1977-03-22) | 9.56 | 0.109 | dny 388 | exp 17032 | 524416 | no |
| 1977.81 (1977-10-22) | 7.85 | 0.133 | dnr 933 | exp 17036 | 268976256 | no |
| 1978.24 (1978-03-31) | 8.70 | 0.125 | dnr 952 | exp 17044 | 524416 | no |
| 1978.78 (1978-10-11) | 9.55 | 0.165 | dnb 2175 | exp 17045 | 524288 | no |
| 1978.78 (1978-10-11) | 9.35 | 0.143 | dnb 2176 | exp 17046 | 540672 | no |
| 1978.84 (1978-11-03) | 9.80 | n/a | dnb 2193 | exp 17048 | 524288 | no |

### Group 2: 1969.93-1971.06, max +3.13 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1969.93 (1969-12-07) | 9.18 | 0.168 | dnr 210 | exp 16952 | 524416 | no |
| 1969.93 (1969-12-07) | 8.00 | 0.231 | dny 210 | exp 16953 | 1572992 | no |
| 1970.86 (1970-11-09) | 9.63 | 0.176 | dny 246 | exp 16956 | 524416 | no |
| 1970.86 (1970-11-09) | 8.54 | 0.167 | dnr 251 | exp 16954 | 524416 | no |
| 1970.92 (1970-12-01) | 8.48 | 0.168 | dnr 256 | exp 16959 | 524416 | no |
| 1971.06 (1971-01-21) | 7.78 | n/a | dnr 266 | exp 16960 | 524416 | no |
| 1971.06 (1971-01-21) | 9.19 | 0.165 | dny 261 | exp 16961 | 524416 | no |

### Group 3: 1981.97-1983.13, max +2.16 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1981.97 (1981-12-20) | 9.80 | 0.146 | dnb 2927 | exp 17077 | 524288 | no |
| 1982.07 (1982-01-25) | 9.67 | 0.148 | dnb 2966 | exp 17080 | 524288 | no |
| 1982.12 (1982-02-14) | 8.80 | 0.110 | dny 403 | exp 17081 | 524416 | no |
| 1982.16 (1982-02-27) | 8.74 | 0.158 | dny 433 | exp 17083 | 540800 | no |
| 1983.05 (1983-01-18) | 9.86 | n/a | dnb 3433 | exp 17101 | 524288 | no |
| 1983.13 (1983-02-16) | 9.85 | 0.110 | dnb 3467 | exp 17104 | 524288 | no |

### Group 4: 1914.12-1916.14, max +2.04 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1914.12 (1914-02-13) | 9.50 | 0.088 | ac 14869 | exp 3992 | 524416 | no |
| 1914.91 (1914-11-29) | 9.86 | n/a | mc 7082 | exp 4198 | 524416 | no |
| 1915.08 (1915-01-31) | 9.05 | n/a | ac 16060 | exp 4320 | 524416 | no |
| 1915.11 (1915-02-11) | 8.91 | n/a | ac 16087 | exp 4328 | 524416 | no |
| 1915.17 (1915-03-05) | 8.87 | n/a | ac 16202 | exp 4366 | 524416 | no |
| 1916.14 (1916-02-20) | 9.27 | n/a | ac 17331 | exp 4655 | 524416 | no |

### Group 5: 1940.02-1940.12, max +1.37 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1940.02 (1940-01-10) | 9.75 | 0.178 | ai 35359 | exp 11486 | 1572864 | no |
| 1940.04 (1940-01-17) | 9.80 | 0.161 | ai 35374 | exp 11503 | 524288 | no |
| 1940.10 (1940-02-06) | 9.65 | 0.189 | fa 3988 | exp 11577 | 524288 | no |
| 1940.12 (1940-02-13) | 9.53 | n/a | fa 4019 | exp 11593 | 268959744 | no |

### Group 6: 1911.83-1911.87, max +1.04 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1911.83 (1911-10-30) | 9.86 | 0.174 | ac 12698 | exp 3422 | 268959744 | no |
| 1911.87 (1911-11-13) | 9.87 | 0.175 | ai 10291 | exp 3434 | 524288 | no |

### Group 7: 1936.82-1936.98, max +3.16 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1936.82 (1936-10-28) | 8.18 | 0.170 | rh 7383 | exp 10072 | 268960384 | no |
| 1936.98 (1936-12-23) | 7.74 | 0.187 | rh 7476 | exp 10200 | 524416 | no |

### Group 8: 1967.85-1967.85, max +2.52 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1967.85 (1967-11-07) | 9.40 | 0.144 | dny 87 | exp 16947 | 524416 | no |
| 1967.85 (1967-11-07) | 8.39 | 0.207 | dnr 79 | exp 16946 | 524416 | no |

### Group 9: 1949.87-1949.95, max +2.40 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1949.87 (1949-11-13) | 8.51 | 0.222 | kc 619 | exp 15218 | 524416 | no |
| 1949.87 (1949-11-13) | 8.58 | 0.197 | kc 620 | exp 15221 | 524416 | no |
| 1949.87 (1949-11-14) | 8.75 | 0.215 | kc 624 | exp 15225 | 1572992 | no |
| 1949.87 (1949-11-14) | 8.80 | 0.213 | kc 626 | exp 15230 | 524416 | no |
| 1949.88 (1949-11-19) | 8.52 | 0.154 | kc 666 | exp 15273 | 1572992 | no |
| 1949.89 (1949-11-20) | 8.89 | n/a | kc 676 | exp 15280 | 1589376 | no |
| 1949.95 (1949-12-13) | 8.94 | 0.164 | kc 726 | exp 15342 | 268959872 | no |

### Group 10: 1935.16-1935.81, max +2.21 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1935.16 (1935-03-01) | 9.08 | 0.175 | rh 6464 | exp 9724 | 524416 | no |
| 1935.16 (1935-03-01) | 8.70 | 0.217 | rh 6466 | exp 9726 | 268959872 | no |
| 1935.81 (1935-10-25) | 9.84 | 0.129 | rh 6869 | exp 9793 | 540672 | no |

### Group 11: 1984.24-1985.29, max +1.35 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1984.24 (1984-03-27) | 9.62 | n/a | dnb 4084 | exp 17127 | 540672 | no |
| 1985.21 (1985-03-20) | 9.55 | 0.146 | dnb 4632 | exp 17149 | 524288 | no |
| 1985.27 (1985-04-09) | 9.72 | 0.116 | dnb 4656 | exp 17150 | 524288 | no |
| 1985.29 (1985-04-17) | 9.69 | 0.137 | dnb 4669 | exp 17151 | 268959744 | no |

### Group 12: 1926.05-1926.05, max +1.35 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1926.05 (1926-01-20) | 9.55 | 0.047 | mc 21768 | exp 7262 | 524416 | no |

### Group 13: 1942.02-1942.02, max +1.25 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1942.02 (1942-01-09) | 9.66 | 0.130 | ac 36974 | exp 12423 | 524416 | no |

### Group 14: 1932.23-1932.23, max +1.13 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1932.23 (1932-03-24) | 9.77 | n/a | rh 4050 | exp 9032 | 524416 | no |

### Group 15: 1924.88-1924.88, max +1.07 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1924.88 (1924-11-19) | 9.83 | 0.198 | ay 379 | exp 7015 | 524288 | no |

### Group 16: 1947.89-1947.89, max +1.02 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1947.89 (1947-11-22) | 9.88 | 0.189 | ai 41376 | exp 14377 | 1572864 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 3797): type M+ZAND, period 393.7 d, mag range 7.3 - 11.1 V, outburst field --, epoch 20. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: N3013301341 at 14.6 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color -88.84; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 65; corroborated groups: 6.

