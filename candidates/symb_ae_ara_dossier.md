# Candidate Dossier: AE Ara (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star AE Ara: eruption group 1951.60-1952.61: 3 points, 2 series (ax, bi), 3 nights, max +2.15 mag; eruption group 1950.29-1950.48: 4 points, 2 series (am, bi), 4 nights, max +1.88 mag; eruption group 1970.41-1971.47: 23 points, 3 series (dsb, dsr, dsy), 11 nights, max +1.85 mag; eruption group 1934.31-1934.60: 61 points, 4 series (ax, b, mf, rb), 10 nights, max +1.64 mag; eruption group 1917.28-1917.48: 15 points, 2 series (am, b), 9 nights, max +1.62 mag; eruption group 1919.34-1919.73: 7 points, 2 series (am, mf), 5 nights, max +1.23 mag.

## 1. Target identity
- Name: AE Ara; NODSV tier: confirmed; NODSV outbursts flag: Yes, type: Z And.
- Coordinates (NODSV): RA 265.2705 deg, Dec -47.0576 deg.
- DASCH APASS source: APASS_J174104.9-470327 (ref 417410492470327), stdmag 13.60, color 0.88; separation from NODSV position 0.17 arcsec; refcat extract 13116 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 3446; measured detections: 1929; non-detection (limiting-mag) rows: 1517.
- Time span of surviving detections: 1889.55 to 1989.67.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 508 of 1929 detections rejected (26.3%).
- Separation > 15 arcsec from mean position: 15 rejected.
- SUSPECTED_DEFECT: 105 rejected.
- Surviving detections: 1301 (detection rejection rate 32.6%).

## 4. Post-cut statistics
- Median 12.143 mag; MAD 0.783; robust sigma 1.160; full range 9.99 to 14.63.
- Chi-square vs constant: reduced chi2 43.9 on 631 error-bearing points (of 1301 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1951.60-1952.61, max +2.15 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1951.60 (1951-08-07) | 10.64 | 0.170 | bi 5426 | exp 6814 | 1048576 | no |
| 1952.37 (1952-05-13) | 9.99 | 0.223 | ax 4708 | exp 6852 | 1048704 | no |
| 1952.61 (1952-08-10) | 11.06 | 0.189 | bi 5598 | exp 6892 | 1048576 | no |

### Group 2: 1950.29-1950.48, max +1.88 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1950.29 (1950-04-16) | 10.27 | 0.197 | bi 5132 | exp 6596 | 1048576 | no |
| 1950.43 (1950-06-06) | 10.87 | 0.211 | am 27924 | exp 6676 | 1048576 | no |
| 1950.47 (1950-06-21) | 10.95 | 0.233 | am 27951 | exp 6697 | 1048576 | no |
| 1950.48 (1950-06-23) | 11.11 | 0.117 | am 27954 | exp 6699 | 0 | no |

### Group 3: 1970.41-1971.47, max +1.85 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1970.41 (1970-05-29) | 10.93 | 0.106 | dsy 31 | exp 6959 | 1048704 | no |
| 1970.41 (1970-05-31) | 10.92 | 0.143 | dsr 35 | exp 6961 | 1048704 | no |
| 1970.42 (1970-06-01) | 10.81 | 0.108 | dsr 38 | exp 6964 | 1048704 | no |
| 1970.42 (1970-06-01) | 10.36 | 0.161 | dsb 38 | exp 6963 | 1048576 | no |
| 1970.42 (1970-06-03) | 10.79 | 0.175 | dsr 45 | exp 6967 | 1048704 | no |
| 1970.44 (1970-06-08) | 10.99 | 0.136 | dsr 54 | exp 6969 | 128 | no |
| 1970.44 (1970-06-08) | 10.78 | 0.216 | dsy 54 | exp 6971 | 1048704 | no |
| 1970.50 (1970-07-01) | 10.80 | 0.152 | dsr 67 | exp 6979 | 128 | no |
| 1970.50 (1970-07-01) | 10.29 | 0.203 | dsb 67 | exp 6977 | 1048576 | no |
| 1970.50 (1970-07-02) | 10.97 | 0.219 | dsy 69 | exp 6980 | 1048704 | no |
| 1970.51 (1970-07-05) | 10.76 | 0.156 | dsr 73 | exp 6986 | 128 | no |
| 1970.51 (1970-07-06) | 10.78 | 0.124 | dsr 75 | exp 6991 | 128 | no |
| 1970.51 (1970-07-07) | 10.84 | 0.158 | dsr 76 | exp 6992 | 128 | no |
| 1970.51 (1970-07-07) | 10.79 | 0.215 | dsy 76 | exp 6994 | 1048704 | no |
| 1970.56 (1970-07-23) | 10.85 | 0.156 | dsy 78 | exp 6996 | 1048704 | no |
| 1970.56 (1970-07-24) | 10.64 | 0.185 | dsr 80 | exp 6999 | 128 | no |
| 1970.57 (1970-07-26) | 11.07 | 0.161 | dsy 82 | exp 7000 | 1048704 | no |
| 1970.57 (1970-07-26) | 10.68 | 0.196 | dsr 82 | exp 7002 | 128 | no |
| 1970.57 (1970-07-28) | 10.83 | 0.167 | dsr 88 | exp 7007 | 128 | no |
| 1970.57 (1970-07-28) | 10.89 | 0.200 | dsy 88 | exp 7006 | 1048704 | no |
| 1971.46 (1971-06-16) | 10.64 | 0.199 | dsb 235 | exp 7013 | 1048576 | no |
| 1971.46 (1971-06-17) | 11.08 | 0.117 | dsr 238 | exp 7014 | 128 | no |
| 1971.47 (1971-06-20) | 11.08 | 0.142 | dsr 242 | exp 7017 | 128 | no |

### Group 4: 1934.31-1934.60, max +1.64 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1934.31 (1934-04-25) | 10.84 | 0.177 | b 58275 | exp 3451 | 0 | no |
| 1934.31 (1934-04-25) | 10.97 | 0.230 | b 58277 | exp 3453 | 0 | no |
| 1934.31 (1934-04-25) | 10.82 | 0.211 | b 58279 | exp 3455 | 0 | no |
| 1934.32 (1934-04-26) | 10.75 | 0.154 | b 58286 | exp -1 | 0 | no |
| 1934.35 (1934-05-07) | 10.50 | 0.197 | ax 3198 | exp 3459 | 1049088 | no |
| 1934.36 (1934-05-14) | 10.82 | 0.131 | b 58501 | exp 3467 | 0 | no |
| 1934.41 (1934-05-30) | 10.87 | 0.170 | mf 19233 | exp 3477 | 0 | no |
| 1934.41 (1934-05-30) | 10.72 | 0.116 | mf 19235 | exp 3478 | 0 | no |
| 1934.41 (1934-05-30) | 10.78 | 0.175 | mf 19236 | exp 3479 | 0 | no |
| 1934.42 (1934-06-01) | 10.71 | 0.242 | mf 19246 | exp 3484 | 0 | no |
| 1934.42 (1934-06-01) | 10.78 | 0.158 | mf 19248 | exp 3485 | 0 | no |
| 1934.42 (1934-06-01) | 10.65 | 0.226 | mf 19250 | exp 3486 | 0 | no |
| 1934.42 (1934-06-01) | 10.74 | 0.126 | mf 19252 | exp 3487 | 0 | no |
| 1934.42 (1934-06-01) | 10.80 | 0.112 | rb 5236 | exp 3488 | 0 | no |
| 1934.42 (1934-06-01) | 10.70 | 0.167 | mf 19254 | exp 3489 | 0 | no |
| 1934.42 (1934-06-02) | 10.72 | 0.148 | mf 19256 | exp 3490 | 0 | no |
| 1934.42 (1934-06-02) | 10.81 | 0.137 | mf 19260 | exp 3493 | 0 | no |
| 1934.42 (1934-06-03) | 10.91 | 0.215 | mf 19264 | exp 3496 | 0 | no |
| 1934.42 (1934-06-03) | 10.84 | 0.207 | mf 19266 | exp 3497 | 0 | no |
| 1934.42 (1934-06-03) | 10.91 | 0.154 | mf 19268 | exp 3498 | 0 | no |
| 1934.42 (1934-06-04) | 10.86 | 0.160 | mf 19270 | exp 3499 | 0 | no |
| 1934.42 (1934-06-04) | 10.91 | 0.145 | mf 19274 | exp 3501 | 0 | no |
| 1934.42 (1934-06-04) | 10.85 | 0.158 | mf 19276 | exp 3502 | 0 | no |
| 1934.42 (1934-06-04) | 10.89 | 0.161 | mf 19278 | exp 3503 | 0 | no |
| 1934.42 (1934-06-04) | 10.98 | 0.161 | mf 19282 | exp 3504 | 0 | no |
| 1934.42 (1934-06-04) | 10.83 | 0.142 | mf 19284 | exp 3505 | 0 | no |
| 1934.42 (1934-06-04) | 10.92 | 0.198 | mf 19286 | exp 3506 | 0 | no |
| 1934.42 (1934-06-04) | 10.89 | 0.158 | mf 19288 | exp 3507 | 0 | no |
| 1934.42 (1934-06-04) | 10.85 | 0.217 | mf 19290 | exp 3508 | 0 | no |
| 1934.42 (1934-06-04) | 10.92 | 0.213 | mf 19292 | exp 3509 | 0 | no |
| 1934.42 (1934-06-05) | 10.81 | 0.160 | mf 19300 | exp 3514 | 0 | no |
| 1934.42 (1934-06-05) | 10.89 | 0.187 | mf 19302 | exp 3515 | 0 | no |
| 1934.42 (1934-06-05) | 10.82 | 0.166 | mf 19304 | exp 3516 | 0 | no |
| 1934.43 (1934-06-05) | 10.91 | 0.141 | mf 19306 | exp 3517 | 128 | no |
| 1934.43 (1934-06-06) | 10.86 | 0.172 | mf 19319 | exp 3518 | 0 | no |
| 1934.43 (1934-06-06) | 10.85 | 0.173 | mf 19324 | exp 3520 | 0 | no |
| 1934.43 (1934-06-06) | 10.89 | 0.161 | mf 19326 | exp 3521 | 0 | no |
| 1934.43 (1934-06-06) | 10.81 | 0.154 | mf 19328 | exp 3522 | 0 | no |
| 1934.43 (1934-06-06) | 10.86 | 0.164 | mf 19332 | exp 3524 | 0 | no |
| 1934.43 (1934-06-07) | 10.73 | 0.226 | mf 19335 | exp 3525 | 0 | no |
| 1934.43 (1934-06-07) | 10.79 | 0.168 | mf 19338 | exp 3526 | 0 | no |
| 1934.43 (1934-06-08) | 10.97 | 0.108 | mf 19346 | exp 3529 | 0 | no |
| 1934.44 (1934-06-08) | 10.83 | 0.177 | mf 19356 | exp 3534 | 0 | no |
| 1934.44 (1934-06-09) | 10.91 | 0.079 | mf 19358 | exp 3535 | 0 | no |
| 1934.44 (1934-06-09) | 10.90 | 0.079 | mf 19362 | exp 3537 | 0 | no |
| 1934.45 (1934-06-12) | 10.93 | 0.154 | mf 19382 | exp 3545 | 0 | no |
| 1934.45 (1934-06-12) | 11.07 | 0.153 | mf 19384 | exp 3546 | 0 | no |
| 1934.45 (1934-06-12) | 11.02 | 0.159 | mf 19386 | exp 3547 | 0 | no |
| 1934.45 (1934-06-12) | 10.99 | 0.135 | mf 19388 | exp 3548 | 0 | no |
| 1934.45 (1934-06-12) | 10.94 | 0.111 | mf 19392 | exp 3550 | 0 | no |
| 1934.45 (1934-06-12) | 10.94 | 0.104 | mf 19398 | exp 3554 | 0 | no |
| 1934.45 (1934-06-13) | 11.00 | 0.180 | mf 19402 | exp 3556 | 0 | no |
| 1934.45 (1934-06-14) | 10.96 | 0.195 | mf 19421 | exp 3563 | 0 | no |
| 1934.45 (1934-06-14) | 11.07 | 0.158 | mf 19424 | exp 3564 | 0 | no |
| 1934.45 (1934-06-14) | 11.01 | 0.080 | mf 19427 | exp 3566 | 0 | no |
| 1934.45 (1934-06-15) | 11.01 | 0.143 | mf 19430 | exp 3567 | 0 | no |
| 1934.45 (1934-06-15) | 10.96 | 0.167 | mf 19433 | exp 3568 | 0 | no |
| 1934.47 (1934-06-22) | 10.83 | 0.177 | mf 19454 | exp 3574 | 0 | no |
| 1934.53 (1934-07-11) | 11.05 | 0.124 | rb 5429 | exp 3603 | 128 | no |
| 1934.54 (1934-07-16) | 11.02 | 0.191 | ax 3267 | exp 3620 | 1048576 | no |
| 1934.60 (1934-08-08) | 11.04 | 0.147 | rb 5525 | exp 3635 | 0 | no |

### Group 5: 1917.28-1917.48, max +1.62 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1917.28 (1917-04-13) | 10.85 | 0.113 | b 49906 | exp 1873 | 128 | no |
| 1917.28 (1917-04-14) | 10.83 | 0.144 | am 12995 | exp 1875 | 1048576 | no |
| 1917.29 (1917-04-15) | 10.69 | 0.105 | am 13005 | exp -1 | 1064960 | no |
| 1917.29 (1917-04-15) | 10.52 | 0.185 | b 50006 | exp 1879 | 128 | no |
| 1917.29 (1917-04-17) | 10.84 | 0.110 | am 13022 | exp 1882 | 0 | no |
| 1917.29 (1917-04-18) | 10.58 | 0.157 | b 50120 | exp 1885 | 128 | no |
| 1917.30 (1917-04-19) | 10.89 | 0.097 | am 13040 | exp 1886 | 0 | no |
| 1917.32 (1917-04-26) | 10.61 | 0.094 | am 13055 | exp 1887 | 0 | no |
| 1917.36 (1917-05-13) | 10.66 | 0.128 | am 13114 | exp 1888 | 0 | no |
| 1917.37 (1917-05-17) | 10.96 | 0.074 | am 13148 | exp 1891 | 0 | no |
| 1917.44 (1917-06-12) | 10.99 | 0.153 | am 13255 | exp 1910 | 0 | no |
| 1917.45 (1917-06-15) | 10.91 | 0.076 | am 13277 | exp 1913 | 0 | no |
| 1917.47 (1917-06-21) | 11.06 | 0.081 | b 51158 | exp 1921 | 128 | no |
| 1917.47 (1917-06-22) | 11.10 | 0.086 | b 51184 | exp -1 | 268435584 | no |
| 1917.48 (1917-06-24) | 11.06 | 0.088 | b 51206 | exp -1 | 268435584 | no |

### Group 6: 1919.34-1919.73, max +1.23 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1919.34 (1919-05-04) | 10.92 | 0.116 | mf 3521 | exp 2087 | 128 | no |
| 1919.48 (1919-06-25) | 11.07 | 0.100 | mf 3952 | exp 2099 | 128 | no |
| 1919.48 (1919-06-26) | 11.06 | 0.062 | mf 3977 | exp 2100 | 128 | no |
| 1919.49 (1919-06-27) | 11.13 | 0.091 | mf 4000 | exp 2102 | 128 | no |
| 1919.55 (1919-07-22) | 11.06 | 0.131 | am 14855 | exp 2117 | 1048576 | no |
| 1919.65 (1919-08-26) | 11.13 | 0.102 | mf 4579 | exp 2157 | 128 | no |
| 1919.73 (1919-09-23) | 11.01 | 0.148 | am 15016 | exp 2172 | 0 | no |

### Group 7: 1915.69-1915.70, max +1.29 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1915.69 (1915-09-10) | 11.08 | 0.095 | am 11112 | exp 1676 | 16384 | no |
| 1915.70 (1915-09-15) | 10.85 | 0.119 | am 11155 | exp 1681 | 0 | no |

### Group 8: 1948.53-1948.53, max +1.09 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1948.53 (1948-07-12) | 11.05 | 0.163 | mf 37475 | exp 6233 | 0 | no |

### Group 9: 1933.23-1933.23, max +1.04 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1933.23 (1933-03-25) | 11.11 | 0.167 | rb 3970 | exp 3257 | 0 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 2862): type ZAND, period 803.4 d, mag range 11.0 - 13.6 V, outburst field --, epoch 19. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag Yes, outburst type Z And.
- Nearest APASS refcat neighbor: S230002195113 at 11.9 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 0.88; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 117; corroborated groups: 6.

