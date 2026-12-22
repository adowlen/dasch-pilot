# Candidate Dossier: AX Per (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star AX Per: eruption group 1950.52-1951.96: 76 points, 7 series (ac, ai, fa, ka, kb, ke, rh), 35 nights, max +3.77 mag; eruption group 1926.60-1927.10: 24 points, 4 series (ac, ai, ay, i), 19 nights, max +2.66 mag; eruption group 1924.80-1925.54: 7 points, 4 series (ac, ai, ay, md), 6 nights, max +2.56 mag; eruption group 1940.74-1940.92: 10 points, 7 series (ac, ai, bm, er, fa, rh, rl), 7 nights, max +1.35 mag; eruption group 1901.93-1901.96: 2 points, 2 series (ac, i), 2 nights, max +1.07 mag.

## 1. Target identity
- Name: AX Per; NODSV tier: confirmed; NODSV outbursts flag: Yes, type: Z And.
- Coordinates (NODSV): RA 24.0946 deg, Dec 54.2506 deg.
- DASCH APASS source: APASS_J013622.7+541502 (ref 401362271541502), stdmag 12.57, color 1.47; separation from NODSV position 0.25 arcsec; refcat extract 2864 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 5447; measured detections: 2647; non-detection (limiting-mag) rows: 2800.
- Time span of surviving detections: 1887.92 to 1989.81.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 790 of 2647 detections rejected (29.8%).
- Separation > 15 arcsec from mean position: 149 rejected.
- SUSPECTED_DEFECT: 151 rejected.
- Surviving detections: 1557 (detection rejection rate 41.2%).

## 4. Post-cut statistics
- Median 12.513 mag; MAD 0.321; robust sigma 0.476; full range 8.74 to 13.78.
- Chi-square vs constant: reduced chi2 62.1 on 519 error-bearing points (of 1557 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1950.52-1951.96, max +3.77 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1950.52 (1950-07-10) | 9.39 | 0.203 | ai 42742 | exp 19066 | 1572864 | no |
| 1950.52 (1950-07-10) | 8.74 | n/a | fa 12081 | exp 19069 | 340263552 | no |
| 1950.60 (1950-08-07) | 9.31 | n/a | fa 12121 | exp 19094 | 1572864 | no |
| 1950.60 (1950-08-07) | 9.68 | n/a | fa 12124 | exp 19097 | 1572864 | no |
| 1950.60 (1950-08-08) | 9.75 | 0.191 | ai 42767 | exp 19105 | 1572864 | no |
| 1950.60 (1950-08-09) | 9.99 | 0.206 | rh 15428 | exp 19112 | 524288 | no |
| 1950.61 (1950-08-12) | 9.40 | 0.113 | ai 42792 | exp 19160 | 1572864 | no |
| 1950.61 (1950-08-13) | 9.47 | 0.199 | fa 12161 | exp 19167 | 1572864 | no |
| 1950.62 (1950-08-14) | 9.16 | n/a | ac 41711 | exp 19177 | 1572992 | no |
| 1950.62 (1950-08-14) | 9.52 | n/a | fa 12168 | exp 19181 | 68681728 | no |
| 1950.63 (1950-08-19) | 9.82 | n/a | fa 12177 | exp 19202 | 524288 | no |
| 1950.63 (1950-08-20) | 9.78 | n/a | ai 42811 | exp 19205 | 524288 | no |
| 1950.64 (1950-08-21) | 9.46 | 0.215 | ai 42815 | exp 19219 | 68681728 | no |
| 1950.64 (1950-08-21) | 9.46 | n/a | ai 42817 | exp 19225 | 524288 | no |
| 1950.64 (1950-08-23) | 9.46 | 0.179 | ai 42825 | exp 19245 | 1572864 | no |
| 1950.64 (1950-08-23) | 9.19 | n/a | ai 42827 | exp 19249 | 524288 | no |
| 1950.69 (1950-09-09) | 9.51 | n/a | fa 12208 | exp 19274 | 270008320 | no |
| 1950.69 (1950-09-09) | 9.48 | 0.190 | ai 42835 | exp 19275 | 1572864 | no |
| 1950.69 (1950-09-09) | 9.72 | 0.146 | ai 42836 | exp 19276 | 68681728 | no |
| 1950.69 (1950-09-11) | 9.68 | 0.163 | ai 42843 | exp 19296 | 68681728 | no |
| 1950.69 (1950-09-11) | 10.06 | n/a | ai 42844 | exp -1 | 268959744 | no |
| 1950.70 (1950-09-12) | 9.58 | n/a | ai 42851 | exp -1 | 268959744 | no |
| 1950.71 (1950-09-16) | 9.81 | 0.139 | ai 42874 | exp 19374 | 68681728 | no |
| 1950.72 (1950-09-19) | 9.77 | n/a | rh 15451 | exp 19400 | 540672 | no |
| 1950.73 (1950-09-24) | 9.87 | 0.108 | ac 41746 | exp 19401 | 524288 | no |
| 1950.76 (1950-10-05) | 9.80 | 0.186 | fa 12263 | exp 19404 | 524288 | no |
| 1950.76 (1950-10-06) | 9.70 | n/a | rh 15458 | exp 19411 | 71827456 | no |
| 1950.76 (1950-10-07) | 9.74 | 0.105 | rh 15462 | exp 19414 | 524288 | no |
| 1950.77 (1950-10-09) | 9.69 | n/a | ai 42889 | exp 19439 | 68681728 | no |
| 1950.77 (1950-10-09) | 10.11 | n/a | fa 12282 | exp 19443 | 68681728 | no |
| 1950.78 (1950-10-11) | 9.72 | 0.167 | ai 42892 | exp 19464 | 71827456 | no |
| 1950.78 (1950-10-11) | 9.68 | n/a | fa 12291 | exp 19469 | 68681728 | no |
| 1950.78 (1950-10-11) | 9.57 | 0.146 | ai 42894 | exp 19471 | 68681728 | no |
| 1950.78 (1950-10-11) | 9.62 | 0.138 | ai 42895 | exp 19473 | 68681728 | no |
| 1950.78 (1950-10-14) | 9.81 | 0.174 | ai 42903 | exp 19495 | 68681728 | no |
| 1950.78 (1950-10-14) | 9.62 | 0.155 | fa 12302 | exp 19497 | 68681728 | no |
| 1950.78 (1950-10-14) | 9.92 | 0.176 | ai 42904 | exp 19498 | 68681728 | no |
| 1950.78 (1950-10-14) | 9.67 | n/a | fa 12303 | exp 19500 | 68681728 | no |
| 1950.78 (1950-10-14) | 9.92 | 0.200 | ai 42905 | exp 19501 | 1572864 | no |
| 1950.78 (1950-10-14) | 9.69 | n/a | ai 42906 | exp -1 | 270008448 | no |
| 1950.79 (1950-10-15) | 9.89 | 0.196 | fa 12308 | exp 19514 | 1572864 | no |
| 1950.79 (1950-10-15) | 9.80 | 0.151 | fa 12309 | exp 19516 | 68681728 | no |
| 1950.79 (1950-10-15) | 9.45 | 0.182 | ai 42912 | exp 19518 | 68681728 | no |
| 1950.79 (1950-10-16) | 9.74 | n/a | fa 12315 | exp 19531 | 68681728 | no |
| 1950.79 (1950-10-16) | 10.01 | 0.219 | ai 42918 | exp 19533 | 1572864 | no |
| 1950.80 (1950-10-18) | 9.69 | 0.147 | fa 12329 | exp 19553 | 68681728 | no |
| 1950.80 (1950-10-18) | 9.68 | 0.180 | ai 42925 | exp 19554 | 68681728 | no |
| 1950.80 (1950-10-19) | 9.79 | 0.164 | fa 12328 | exp 19560 | 1572864 | no |
| 1950.81 (1950-10-22) | 9.19 | n/a | ac 41789 | exp 19575 | 524288 | no |
| 1950.83 (1950-10-31) | 10.19 | 0.202 | kb 1729 | exp 19596 | 524288 | no |
| 1950.84 (1950-11-02) | 9.63 | 0.283 | kb 1733 | exp 19603 | 68681728 | no |
| 1950.84 (1950-11-02) | 10.12 | 0.121 | kb 1735 | exp 19608 | 1572864 | no |
| 1950.84 (1950-11-03) | 9.59 | n/a | fa 12348 | exp 19611 | 1572864 | no |
| 1950.85 (1950-11-07) | 9.98 | n/a | fa 12362 | exp 19638 | 1572864 | no |
| 1950.86 (1950-11-11) | 10.19 | 0.253 | rh 15500 | exp 19642 | 67633152 | no |
| 1950.88 (1950-11-18) | 9.81 | 0.194 | fa 12389 | exp -1 | 340262912 | no |
| 1950.92 (1950-12-04) | 9.82 | n/a | rh 15534 | exp 19674 | 524288 | no |
| 1950.93 (1950-12-06) | 9.84 | 0.161 | ac 41846 | exp 19675 | 1572864 | no |
| 1950.95 (1950-12-14) | 9.84 | n/a | ke 547 | exp 19719 | 1572864 | no |
| 1951.00 (1950-12-30) | 9.54 | 0.273 | rh 15551 | exp 19727 | 1572864 | no |
| 1951.50 (1951-07-03) | 10.68 | 0.193 | ai 43204 | exp 19834 | 524288 | no |
| 1951.51 (1951-07-04) | 10.85 | 0.176 | ai 43206 | exp 19836 | 524288 | no |
| 1951.52 (1951-07-10) | 10.85 | 0.165 | ai 43213 | exp 19843 | 524288 | no |
| 1951.52 (1951-07-10) | 10.72 | 0.168 | ai 43214 | exp 19844 | 1572864 | no |
| 1951.53 (1951-07-14) | 11.05 | 0.187 | ai 43215 | exp 19845 | 1572864 | no |
| 1951.57 (1951-07-27) | 10.61 | 0.168 | ai 43217 | exp 19849 | 524288 | no |
| 1951.57 (1951-07-29) | 11.03 | 0.190 | ai 43226 | exp 19858 | 1572864 | no |
| 1951.60 (1951-08-07) | 10.52 | 0.184 | rh 15718 | exp 19870 | 524288 | no |
| 1951.60 (1951-08-08) | 10.90 | 0.231 | ka 2483 | exp 19875 | 524288 | no |
| 1951.61 (1951-08-12) | 10.88 | 0.097 | ac 42081 | exp 19888 | 524288 | no |
| 1951.61 (1951-08-12) | 11.15 | 0.195 | ka 2517 | exp 19895 | 524288 | no |
| 1951.62 (1951-08-14) | 10.99 | 0.161 | rh 15720 | exp 19910 | 524288 | no |
| 1951.62 (1951-08-14) | 10.85 | 0.192 | ai 43285 | exp 19915 | 524288 | no |
| 1951.62 (1951-08-14) | 10.81 | 0.183 | ka 2532 | exp 19921 | 1572864 | no |
| 1951.66 (1951-08-31) | 11.45 | 0.152 | ac 42105 | exp 19927 | 524288 | no |
| 1951.96 (1951-12-18) | 11.36 | 0.134 | ac 42181 | exp 20173 | 524288 | no |

### Group 2: 1926.60-1927.10, max +2.66 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1926.60 (1926-08-09) | 9.85 | 0.095 | ac 26402 | exp 7589 | 524288 | no |
| 1926.61 (1926-08-12) | 10.11 | 0.174 | ay 1111 | exp 7595 | 524288 | no |
| 1926.66 (1926-08-30) | 10.30 | 0.093 | ac 26410 | exp 7602 | 524288 | no |
| 1926.66 (1926-08-31) | 10.32 | 0.104 | ay 1118 | exp 7604 | 1572864 | no |
| 1926.66 (1926-08-31) | 10.29 | 0.095 | ac 26414 | exp 7605 | 524288 | no |
| 1926.69 (1926-09-08) | 10.62 | 0.216 | ay 1130 | exp 7613 | 67633280 | no |
| 1926.75 (1926-09-30) | 10.54 | 0.113 | ac 26456 | exp 7641 | 524288 | no |
| 1926.76 (1926-10-04) | 10.78 | 0.121 | ai 24937 | exp 7650 | 1572864 | no |
| 1926.78 (1926-10-12) | 10.59 | 0.154 | ai 24963 | exp 7671 | 1572864 | no |
| 1926.78 (1926-10-13) | 10.63 | 0.143 | ai 24966 | exp 7676 | 1572864 | no |
| 1926.79 (1926-10-16) | 10.76 | 0.097 | ac 26480 | exp 7679 | 524288 | no |
| 1926.79 (1926-10-16) | 10.37 | 0.123 | i 45695 | exp 7680 | 524288 | no |
| 1926.80 (1926-10-18) | 10.55 | 0.095 | ac 26483 | exp 7683 | 524288 | no |
| 1926.82 (1926-10-27) | 10.37 | 0.184 | ai 25016 | exp 7702 | 524288 | no |
| 1926.84 (1926-11-05) | 10.60 | 0.148 | i 45748 | exp 7716 | 524288 | no |
| 1926.85 (1926-11-07) | 10.86 | 0.101 | ay 1219 | exp 7724 | 1572864 | no |
| 1926.90 (1926-11-24) | 10.66 | 0.088 | ac 26540 | exp 7760 | 524288 | no |
| 1926.91 (1926-11-28) | 10.72 | 0.113 | ai 25104 | exp 7769 | 1572864 | no |
| 1926.92 (1926-12-03) | 10.59 | 0.109 | i 45817 | exp 7774 | 524288 | no |
| 1926.97 (1926-12-22) | 10.74 | 0.111 | ac 26601 | exp 7808 | 524288 | no |
| 1926.98 (1926-12-24) | 11.07 | 0.143 | ac 26610 | exp 7813 | 524416 | no |
| 1927.01 (1927-01-05) | 11.17 | 0.155 | ai 25202 | exp 7826 | 524288 | no |
| 1927.02 (1927-01-06) | 10.89 | 0.095 | ac 26630 | exp 7828 | 524288 | no |
| 1927.10 (1927-02-08) | 11.41 | 0.104 | ay 1345 | exp 7858 | 524288 | no |

### Group 3: 1924.80-1925.54, max +2.56 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1924.80 (1924-10-20) | 11.30 | 0.097 | ay 319 | exp 7189 | 524288 | no |
| 1924.90 (1924-11-26) | 10.47 | 0.102 | md 21149 | exp 7250 | 524288 | no |
| 1924.90 (1924-11-26) | 10.55 | 0.171 | ac 25702 | exp 7251 | 524416 | no |
| 1924.91 (1924-11-29) | 10.48 | 0.185 | ai 23752 | exp 7256 | 1572864 | no |
| 1924.99 (1924-12-29) | 10.24 | 0.189 | ai 23817 | exp 7282 | 1572864 | no |
| 1925.02 (1925-01-10) | 9.95 | 0.125 | ac 25747 | exp 7288 | 268959872 | no |
| 1925.54 (1925-07-15) | 11.43 | 0.098 | ay 708 | exp 7333 | 524288 | no |

### Group 4: 1940.74-1940.92, max +1.35 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1940.74 (1940-09-27) | 11.49 | 0.044 | rl 3250 | exp 13432 | 524288 | no |
| 1940.75 (1940-09-30) | 11.46 | 0.077 | bm 2736 | exp 13448 | 524288 | no |
| 1940.76 (1940-10-06) | 11.30 | 0.119 | ai 35920 | exp 13465 | 1572864 | no |
| 1940.76 (1940-10-06) | 11.41 | 0.087 | rh 9902 | exp 13466 | 540672 | no |
| 1940.76 (1940-10-06) | 11.50 | 0.084 | ac 35951 | exp 13468 | 524288 | no |
| 1940.79 (1940-10-16) | 11.48 | 0.123 | rh 9935 | exp 13519 | 524288 | no |
| 1940.82 (1940-10-27) | 11.41 | 0.146 | rh 9967 | exp 13564 | 524288 | no |
| 1940.86 (1940-11-10) | 11.51 | 0.108 | er 313 | exp 13630 | 524288 | no |
| 1940.92 (1940-12-04) | 11.16 | 0.131 | ac 36087 | exp 13693 | 9961472 | no |
| 1940.92 (1940-12-04) | 11.51 | 0.121 | fa 4882 | exp 13699 | 524288 | no |

### Group 5: 1901.93-1901.96, max +1.07 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1901.93 (1901-12-07) | 11.44 | 0.100 | ac 2063 | exp 537 | 524288 | no |
| 1901.96 (1901-12-16) | 11.48 | 0.081 | i 28074 | exp 541 | 524416 | no |

### Group 6: 1887.92-1887.92, max +2.69 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1887.92 (1887-12-02) | 9.82 | 0.100 | b 1977 | exp 17 | 524288 | no |

### Group 7: 1988.11-1989.81, max +2.67 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1988.11 (1988-02-11) | 11.12 | 0.139 | dnb 6091 | exp 21010 | 524288 | no |
| 1988.21 (1988-03-18) | 9.89 | 0.112 | dnb 6157 | exp 21012 | 524288 | no |
| 1988.62 (1988-08-13) | 10.31 | 0.134 | dnb 6305 | exp 21016 | 540672 | no |
| 1988.68 (1988-09-07) | 10.41 | 0.131 | dnb 6326 | exp 21018 | 524288 | no |
| 1988.78 (1988-10-12) | 10.86 | 0.194 | dnb 6370 | exp 21023 | 524288 | no |
| 1988.86 (1988-11-10) | 11.32 | 0.113 | dnb 6414 | exp 21026 | 524288 | no |
| 1988.94 (1988-12-10) | 11.46 | 0.104 | dnb 6473 | exp 21031 | 524288 | no |
| 1989.65 (1989-08-27) | 10.24 | 0.121 | dnb 6662 | exp 21036 | 524416 | no |
| 1989.74 (1989-09-28) | 9.98 | 0.134 | dnb 6677 | exp 21037 | 524288 | no |
| 1989.81 (1989-10-24) | 9.84 | 0.135 | dnb 6684 | exp 21038 | 524288 | no |

### Group 8: 1978.01-1978.09, max +2.56 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1978.01 (1978-01-03) | 10.15 | 0.152 | dnb 1941 | exp 20808 | 524288 | no |
| 1978.01 (1978-01-03) | 9.95 | n/a | dnb 1946 | exp 20809 | 524288 | no |
| 1978.09 (1978-02-04) | 10.01 | n/a | dnb 1975 | exp 20810 | 1572864 | no |

### Group 9: 1894.80-1894.86, max +1.59 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1894.80 (1894-10-19) | 10.92 | 0.070 | i 11727 | exp 196 | 524416 | no |
| 1894.80 (1894-10-20) | 11.00 | 0.078 | i 11752 | exp 198 | 524288 | no |
| 1894.86 (1894-11-12) | 11.26 | 0.105 | i 11852 | exp 204 | 524288 | no |

### Group 10: 1893.13-1893.13, max +1.22 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1893.13 (1893-02-16) | 11.29 | 0.113 | i 8051 | exp 117 | 524416 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 25601): type ZAND+E, period 680.83 d, mag range 9.5 - 12.8 V, outburst field --, epoch 24. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag Yes, outburst type Z And.
- Nearest APASS refcat neighbor: N31112332976 at 23.6 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 1.47; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 137; corroborated groups: 5.

