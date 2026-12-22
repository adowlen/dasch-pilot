# Candidate Dossier: AR Pav (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star AR Pav: eruption group 1897.31-1902.44: 25 points, 2 series (am, b), 24 nights, max +2.02 mag; eruption group 1947.25-1949.55: 60 points, 4 series (am, b, bi, rb), 33 nights, max +1.75 mag; eruption group 1971.53-1971.72: 9 points, 2 series (dsb, dsr), 7 nights, max +1.41 mag.

## 1. Target identity
- Name: AR Pav; NODSV tier: confirmed; NODSV outbursts flag: Yes, type: Z And.
- Coordinates (NODSV): RA 275.1162 deg, Dec -66.0786 deg.
- DASCH APASS source: APASS_J182027.9-660443 (ref 418202792660443), stdmag 12.31, color 0.77; separation from NODSV position 0.06 arcsec; refcat extract 1850 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 3162; measured detections: 2665; non-detection (limiting-mag) rows: 497.
- Time span of surviving detections: 1889.52 to 1989.67.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 476 of 2665 detections rejected (17.9%).
- Separation > 15 arcsec from mean position: 82 rejected.
- SUSPECTED_DEFECT: 427 rejected.
- Surviving detections: 1680 (detection rejection rate 37.0%).

## 4. Post-cut statistics
- Median 11.580 mag; MAD 0.421; robust sigma 0.624; full range 9.41 to 13.64.
- Chi-square vs constant: reduced chi2 36.7 on 833 error-bearing points (of 1680 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1897.31-1902.44, max +2.02 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1897.31 (1897-04-23) | 10.56 | 0.201 | b 18923 | exp 321 | 128 | no |
| 1897.31 (1897-04-24) | 10.33 | 0.152 | b 18952 | exp 322 | 128 | no |
| 1897.39 (1897-05-23) | 10.14 | 0.116 | b 19175 | exp 331 | 128 | no |
| 1897.40 (1897-05-26) | 10.16 | 0.210 | b 19199 | exp 334 | 128 | no |
| 1897.42 (1897-06-04) | 10.37 | 0.218 | b 19379 | exp 344 | 128 | no |
| 1897.44 (1897-06-09) | 10.09 | 0.164 | b 19447 | exp 368 | 128 | no |
| 1897.46 (1897-06-19) | 10.29 | 0.187 | b 19578 | exp 370 | 128 | no |
| 1897.50 (1897-07-02) | 10.14 | 0.219 | b 19688 | exp 385 | 128 | no |
| 1898.36 (1898-05-13) | 10.56 | 0.175 | b 21386 | exp 438 | 0 | no |
| 1898.52 (1898-07-09) | 10.49 | 0.208 | b 21808 | exp 448 | 0 | no |
| 1899.27 (1899-04-09) | 9.96 | 0.149 | b 22556 | exp 466 | 0 | no |
| 1899.38 (1899-05-21) | 10.27 | 0.150 | b 22889 | exp 469 | 0 | no |
| 1900.35 (1900-05-09) | 9.56 | 0.122 | am 460 | exp 526 | 0 | no |
| 1900.55 (1900-07-20) | 9.72 | 0.148 | am 524 | exp 537 | 1048576 | no |
| 1900.55 (1900-07-22) | 9.80 | 0.198 | am 533 | exp 540 | 1048576 | no |
| 1900.68 (1900-09-05) | 9.68 | 0.124 | am 631 | exp 549 | 0 | no |
| 1900.70 (1900-09-12) | 9.74 | 0.131 | am 644 | exp 552 | 0 | no |
| 1901.40 (1901-05-28) | 10.45 | 0.201 | b 27442 | exp 566 | 0 | no |
| 1901.52 (1901-07-10) | 10.38 | 0.075 | am 908 | exp 584 | 0 | no |
| 1901.56 (1901-07-25) | 10.44 | 0.111 | am 938 | exp 587 | 0 | no |
| 1901.60 (1901-08-09) | 10.39 | 0.223 | b 28171 | exp 590 | 67108992 | no |
| 1901.68 (1901-09-06) | 10.50 | 0.076 | am 1036 | exp 595 | 0 | no |
| 1901.72 (1901-09-19) | 10.45 | 0.080 | am 1061 | exp 596 | 0 | no |
| 1901.75 (1901-10-02) | 10.56 | 0.094 | am 1072 | exp 598 | 0 | no |
| 1902.44 (1902-06-10) | 10.55 | 0.201 | b 29977 | exp 607 | 67108864 | no |

### Group 2: 1947.25-1949.55, max +1.75 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1947.25 (1947-04-01) | 10.41 | 0.085 | am 26082 | exp 4779 | 0 | no |
| 1947.29 (1947-04-16) | 10.41 | 0.099 | am 26105 | exp 4797 | 1048576 | no |
| 1947.29 (1947-04-18) | 10.07 | 0.156 | am 26114 | exp 4805 | 1048576 | no |
| 1947.30 (1947-04-20) | 10.55 | 0.183 | bi 3449 | exp 4808 | 1048576 | no |
| 1947.30 (1947-04-21) | 10.26 | 0.125 | am 26120 | exp 4813 | 9437184 | no |
| 1947.31 (1947-04-23) | 10.38 | 0.111 | am 26126 | exp 4817 | 1065472 | no |
| 1947.33 (1947-04-29) | 10.43 | 0.115 | am 26133 | exp 4818 | 0 | no |
| 1947.33 (1947-04-30) | 10.24 | 0.146 | am 26134 | exp 4819 | 1048576 | no |
| 1947.33 (1947-04-30) | 9.95 | 0.145 | rb 15043 | exp 4822 | 1048576 | no |
| 1947.36 (1947-05-13) | 10.43 | 0.090 | am 26153 | exp 4830 | 1048576 | no |
| 1947.36 (1947-05-13) | 10.11 | 0.127 | bi 3509 | exp 4833 | 1048576 | no |
| 1947.36 (1947-05-14) | 10.26 | 0.120 | bi 3513 | exp 4837 | 1048576 | no |
| 1947.37 (1947-05-15) | 10.42 | 0.118 | bi 3525 | exp 4845 | 0 | no |
| 1947.37 (1947-05-15) | 10.50 | 0.154 | bi 3527 | exp 4848 | 1048576 | no |
| 1947.37 (1947-05-15) | 10.48 | 0.154 | am 26163 | exp 4849 | 9454080 | no |
| 1947.38 (1947-05-20) | 10.32 | 0.139 | am 26182 | exp 4867 | 9437184 | no |
| 1947.38 (1947-05-20) | 10.50 | 0.112 | am 26187 | exp 4872 | 1048576 | no |
| 1947.39 (1947-05-22) | 10.36 | 0.189 | bi 3589 | exp 4877 | 1048576 | no |
| 1947.39 (1947-05-23) | 10.22 | 0.133 | bi 3601 | exp 4883 | 1048576 | no |
| 1947.39 (1947-05-23) | 10.32 | 0.112 | am 26203 | exp 4884 | 1048576 | no |
| 1947.39 (1947-05-23) | 10.10 | 0.125 | am 26208 | exp 4886 | 1048576 | no |
| 1947.40 (1947-05-25) | 10.42 | 0.175 | bi 3615 | exp 4889 | 1048576 | no |
| 1947.40 (1947-05-26) | 10.49 | 0.100 | bi 3629 | exp 4896 | 0 | no |
| 1947.40 (1947-05-26) | 10.45 | 0.072 | am 26221 | exp 4900 | 1048576 | no |
| 1947.44 (1947-06-11) | 10.47 | 0.083 | bi 3662 | exp 4915 | 0 | no |
| 1947.44 (1947-06-11) | 10.11 | 0.109 | am 26246 | exp 4916 | 1048576 | no |
| 1947.44 (1947-06-11) | 10.33 | 0.111 | am 26248 | exp 4918 | 1048576 | no |
| 1947.44 (1947-06-11) | 10.09 | 0.097 | am 26249 | exp 4920 | 9437184 | no |
| 1947.45 (1947-06-14) | 10.37 | 0.139 | bi 3699 | exp 4932 | 1048576 | no |
| 1947.46 (1947-06-16) | 10.02 | 0.250 | bi 3724 | exp 4938 | 0 | no |
| 1947.46 (1947-06-16) | 10.14 | 0.146 | am 26278 | exp 4940 | 9437184 | no |
| 1947.46 (1947-06-17) | 10.17 | 0.121 | am 26284 | exp 4945 | 1048576 | no |
| 1947.46 (1947-06-18) | 10.47 | 0.127 | bi 3743 | exp 4951 | 1048576 | no |
| 1947.52 (1947-07-08) | 10.25 | 0.129 | am 26318 | exp 4978 | 1048576 | no |
| 1947.52 (1947-07-10) | 10.14 | 0.162 | am 26325 | exp 4983 | 1048576 | no |
| 1947.53 (1947-07-13) | 10.29 | 0.098 | am 26334 | exp 4987 | 1048576 | no |
| 1947.53 (1947-07-13) | 10.42 | 0.132 | am 26336 | exp 4989 | 1064960 | no |
| 1947.54 (1947-07-15) | 10.37 | 0.200 | bi 3807 | exp 4992 | 0 | no |
| 1947.54 (1947-07-17) | 10.16 | 0.128 | am 26356 | exp 5002 | 1048576 | no |
| 1947.55 (1947-07-21) | 10.49 | 0.130 | bi 3865 | exp 5017 | 1048576 | no |
| 1947.56 (1947-07-22) | 10.46 | 0.137 | bi 3870 | exp 5018 | 1048576 | no |
| 1947.56 (1947-07-23) | 10.52 | 0.138 | am 26383 | exp 5023 | 9437184 | no |
| 1947.76 (1947-10-05) | 10.08 | 0.159 | rb 15366 | exp 5084 | 1048576 | no |
| 1947.77 (1947-10-07) | 10.53 | 0.135 | bi 4022 | exp 5087 | 1048576 | no |
| 1947.79 (1947-10-14) | 10.15 | 0.126 | am 26545 | exp 5091 | 1048576 | no |
| 1947.79 (1947-10-16) | 10.46 | 0.137 | am 26554 | exp 5094 | 0 | no |
| 1947.79 (1947-10-17) | 10.37 | 0.138 | am 26559 | exp 5095 | 1048576 | no |
| 1948.13 (1948-02-19) | 10.39 | 0.112 | am 26681 | exp 5109 | 1048576 | no |
| 1948.27 (1948-04-07) | 10.34 | 0.121 | am 26740 | exp 5145 | 9437184 | no |
| 1948.27 (1948-04-09) | 10.57 | 0.136 | rb 15612 | exp 5156 | 4194816 | no |
| 1948.27 (1948-04-10) | 10.03 | 0.283 | b 73493 | exp 5157 | 0 | no |
| 1948.37 (1948-05-17) | 10.55 | 0.129 | am 26824 | exp 5204 | 1048576 | no |
| 1948.49 (1948-06-29) | 10.37 | 0.218 | am 26937 | exp 5258 | 269484032 | no |
| 1948.50 (1948-06-30) | 10.54 | 0.163 | am 26944 | exp 5260 | 1048576 | no |
| 1948.66 (1948-08-30) | 10.02 | 0.251 | rb 15869 | exp 5329 | 9437184 | no |
| 1948.67 (1948-09-01) | 10.30 | 0.133 | am 27063 | exp 5334 | 0 | no |
| 1948.69 (1948-09-08) | 10.52 | 0.119 | am 27105 | exp 5350 | 1048576 | no |
| 1949.19 (1949-03-12) | 10.38 | 0.188 | am 27344 | exp 5413 | 1048576 | no |
| 1949.47 (1949-06-20) | 9.83 | 0.193 | rb 16336 | exp 5495 | 9437184 | no |
| 1949.55 (1949-07-21) | 10.06 | 0.244 | rb 16415 | exp 5538 | 8388608 | no |

### Group 3: 1971.53-1971.72, max +1.41 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1971.53 (1971-07-14) | 10.53 | 0.139 | dsr 255 | exp 5892 | 128 | no |
| 1971.54 (1971-07-16) | 10.51 | 0.122 | dsr 260 | exp 5897 | 128 | no |
| 1971.55 (1971-07-21) | 10.17 | 0.132 | dsb 271 | exp 5905 | 1048576 | no |
| 1971.57 (1971-07-27) | 10.53 | 0.132 | dsr 277 | exp 5911 | 128 | no |
| 1971.61 (1971-08-10) | 10.29 | 0.099 | dsb 281 | exp 5916 | 1048576 | no |
| 1971.61 (1971-08-11) | 10.57 | 0.143 | dsr 282 | exp 5918 | 128 | no |
| 1971.64 (1971-08-23) | 10.19 | 0.134 | dsb 299 | exp 5931 | 1048576 | no |
| 1971.72 (1971-09-21) | 10.53 | 0.151 | dsb 306 | exp 5937 | 0 | no |
| 1971.72 (1971-09-21) | 10.51 | 0.118 | dsr 306 | exp 5938 | 128 | no |

### Group 4: 1935.27-1935.57, max +1.92 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1935.27 (1935-04-08) | 9.66 | 0.212 | rb 6047 | exp 2237 | 1048576 | no |
| 1935.42 (1935-06-05) | 9.87 | 0.196 | rb 6147 | exp 2253 | 9437312 | YES |
| 1935.57 (1935-07-26) | 10.15 | 0.152 | rb 6300 | exp 2275 | 9437184 | no |

### Group 5: 1970.51-1970.51, max +1.25 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1970.51 (1970-07-05) | 10.33 | 0.168 | dsb 73 | exp 5866 | 9437184 | no |
| 1970.51 (1970-07-05) | 10.41 | 0.124 | dsr 73 | exp 5865 | 128 | no |
| 1970.51 (1970-07-06) | 10.55 | 0.144 | dsb 75 | exp 5867 | 1048576 | no |
| 1970.51 (1970-07-07) | 10.35 | 0.131 | dsb 76 | exp 5871 | 9437184 | no |

### Group 6: 1940.64-1940.75, max +1.03 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1940.64 (1940-08-23) | 10.56 | 0.182 | rb 9950 | exp 3028 | 1048576 | no |
| 1940.75 (1940-09-30) | 10.55 | 0.155 | rb 10025 | exp 3045 | 0 | no |

### Group 7: 1907.50-1907.50, max +1.01 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1907.50 (1907-07-02) | 10.57 | 0.109 | b 37710 | exp 806 | 128 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 24791): type ZAND+EA, period 604.5 d, mag range 8.8 - 13.62 B, outburst field --, epoch 04. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag Yes, outburst type Z And.
- Nearest APASS refcat neighbor: S312103244500 at 23.6 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 0.77; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 104; corroborated groups: 3.

