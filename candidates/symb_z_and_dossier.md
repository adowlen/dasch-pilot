# Candidate Dossier: Z And (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star Z And: eruption group 1941.56-1941.94: 44 points, 4 series (ac, ai, fa, rh), 22 nights, max +1.74 mag; eruption group 1921.73-1921.80: 2 points, 2 series (ac, i), 2 nights, max +1.15 mag; eruption group 1946.72-1947.00: 3 points, 2 series (ac, rh), 3 nights, max +1.08 mag.

## 1. Target identity
- Name: Z And; NODSV tier: confirmed; NODSV outbursts flag: Yes, type: Z And.
- Coordinates (NODSV): RA 353.4165 deg, Dec 48.8183 deg.
- DASCH APASS source: T364520661 (ref 5364520661), stdmag 12.34, color 1.26; separation from NODSV position 0.09 arcsec; refcat extract 1765 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 6054; measured detections: 5255; non-detection (limiting-mag) rows: 799.
- Time span of surviving detections: 1887.91 to 1989.90.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 1867 of 5255 detections rejected (35.5%).
- Separation > 15 arcsec from mean position: 165 rejected.
- SUSPECTED_DEFECT: 252 rejected.
- Surviving detections: 2971 (detection rejection rate 43.5%).

## 4. Post-cut statistics
- Median 10.566 mag; MAD 0.466; robust sigma 0.691; full range 8.07 to 12.74.
- Chi-square vs constant: reduced chi2 40.9 on 1427 error-bearing points (of 2971 survivors).

## 5. Masking record (applied BEFORE flagging)
- Documented windows masked for this star: [[1899.5, 1902.5], [1914.5, 1917.5], [1938.5, 1941.5], [1959.5, 1962.5], [1967.0, 1969.5], [1984.0, 1987.0], [1999.5, 2003.5]]. Source: Active phases 1915, 1939, 1960, 1985, 2000 (Leibowitz & Formiggini via Skopal et al. 2012, A&A 543, A153; Sokoloski et al. 2006) plus 1900 and 1967/68 (AAVSO VSOTS Z Andromedae). Windows widened to cover the outburst series within each active phase.
- Points removed from flagging by masking: 588.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1941.56-1941.94, max +1.74 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1941.56 (1941-07-25) | 8.97 | 0.139 | rh 10481 | exp 12222 | 524288 | no |
| 1941.58 (1941-07-30) | 9.38 | 0.133 | ai 36639 | exp 12228 | 524288 | no |
| 1941.58 (1941-07-30) | 8.83 | 0.095 | rh 10491 | exp 12229 | 524288 | no |
| 1941.59 (1941-08-05) | 9.40 | 0.121 | ai 36651 | exp 12239 | 524288 | no |
| 1941.61 (1941-08-11) | 9.14 | 0.145 | ac 36552 | exp 12267 | 524288 | no |
| 1941.61 (1941-08-13) | 9.19 | 0.172 | fa 5539 | exp 12273 | 524288 | no |
| 1941.61 (1941-08-13) | 8.98 | 0.153 | ac 36557 | exp 12274 | 524288 | no |
| 1941.65 (1941-08-25) | 9.56 | 0.195 | fa 5590 | exp 12303 | 524288 | no |
| 1941.65 (1941-08-25) | 9.31 | 0.186 | fa 5591 | exp 12304 | 524288 | no |
| 1941.67 (1941-09-02) | 9.40 | 0.187 | ai 36720 | exp -1 | 540672 | no |
| 1941.67 (1941-09-02) | 9.15 | 0.135 | ac 36595 | exp 12332 | 524288 | no |
| 1941.67 (1941-09-03) | 9.26 | 0.159 | ai 36725 | exp 12334 | 524288 | no |
| 1941.67 (1941-09-03) | 9.40 | 0.161 | ai 36727 | exp 12336 | 524288 | no |
| 1941.69 (1941-09-09) | 9.19 | 0.116 | ac 36606 | exp 12346 | 524288 | no |
| 1941.69 (1941-09-09) | 9.09 | 0.159 | ac 36607 | exp 12347 | 524288 | no |
| 1941.70 (1941-09-12) | 9.42 | 0.170 | ai 36745 | exp 12357 | 524288 | no |
| 1941.70 (1941-09-13) | 9.47 | 0.192 | fa 5637 | exp 12366 | 524288 | no |
| 1941.70 (1941-09-13) | 9.54 | 0.187 | fa 5638 | exp 12369 | 524288 | no |
| 1941.70 (1941-09-13) | 9.26 | 0.123 | ac 36624 | exp 12372 | 524288 | no |
| 1941.70 (1941-09-13) | 9.10 | 0.118 | ac 36625 | exp 12374 | 524288 | no |
| 1941.70 (1941-09-14) | 9.24 | 0.150 | ai 36759 | exp 12379 | 524288 | no |
| 1941.72 (1941-09-20) | 9.40 | 0.109 | fa 5689 | exp 12415 | 524288 | no |
| 1941.72 (1941-09-20) | 9.45 | 0.170 | ai 36784 | exp 12416 | 524288 | no |
| 1941.72 (1941-09-20) | 9.34 | 0.186 | fa 5690 | exp 12417 | 524288 | no |
| 1941.72 (1941-09-22) | 9.24 | 0.162 | ac 36659 | exp 12425 | 524288 | no |
| 1941.72 (1941-09-22) | 9.54 | 0.153 | fa 5710 | exp 12428 | 524288 | no |
| 1941.74 (1941-09-28) | 9.04 | 0.236 | ai 36816 | exp 12454 | 524288 | no |
| 1941.74 (1941-09-28) | 9.54 | 0.110 | fa 5742 | exp 12457 | 524288 | no |
| 1941.75 (1941-09-30) | 9.33 | 0.146 | ai 36823 | exp 12462 | 524288 | no |
| 1941.75 (1941-09-30) | 9.38 | 0.148 | ai 36825 | exp 12469 | 524288 | no |
| 1941.75 (1941-09-30) | 9.39 | 0.184 | fa 5749 | exp 12472 | 524288 | no |
| 1941.76 (1941-10-06) | 9.47 | 0.145 | ac 36694 | exp 12474 | 524288 | no |
| 1941.77 (1941-10-09) | 9.23 | 0.154 | fa 5756 | exp 12479 | 524288 | no |
| 1941.79 (1941-10-17) | 9.52 | 0.105 | ac 36726 | exp 12519 | 1589248 | no |
| 1941.79 (1941-10-17) | 9.32 | 0.128 | fa 5790 | exp 12521 | 524288 | no |
| 1941.79 (1941-10-18) | 9.11 | 0.090 | rh 10668 | exp 12527 | 540672 | no |
| 1941.82 (1941-10-29) | 9.55 | 0.152 | ai 36905 | exp 12569 | 524288 | no |
| 1941.83 (1941-10-29) | 9.56 | 0.150 | fa 5837 | exp 12571 | 524288 | no |
| 1941.85 (1941-11-08) | 9.47 | 0.162 | ac 36779 | exp 12591 | 524288 | no |
| 1941.87 (1941-11-14) | 9.38 | 0.137 | ac 36799 | exp 12613 | 524288 | no |
| 1941.88 (1941-11-17) | 9.10 | 0.081 | rh 10716 | exp 12626 | 524288 | no |
| 1941.90 (1941-11-26) | 9.51 | 0.107 | rh 10743 | exp 12662 | 524288 | no |
| 1941.93 (1941-12-07) | 9.51 | 0.130 | rh 10767 | exp 12700 | 540672 | no |
| 1941.94 (1941-12-09) | 9.32 | 0.143 | rh 10773 | exp 12709 | 524288 | no |

### Group 2: 1921.73-1921.80, max +1.15 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1921.73 (1921-09-24) | 9.57 | 0.101 | ac 24137 | exp 5539 | 524288 | no |
| 1921.80 (1921-10-21) | 9.42 | 0.100 | i 40585 | exp 5576 | 8912896 | no |

### Group 3: 1946.72-1947.00, max +1.08 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1946.72 (1946-09-21) | 9.51 | 0.116 | rh 14053 | exp 15106 | 524288 | no |
| 1946.77 (1946-10-09) | 9.56 | 0.116 | rh 14094 | exp 15177 | 524288 | no |
| 1947.00 (1946-12-31) | 9.49 | 0.168 | ac 40030 | exp 15457 | 524288 | no |

### Group 4: 1917.64-1918.10, max +1.77 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1917.64 (1917-08-21) | 9.49 | 0.101 | ac 19045 | exp 4348 | 524288 | no |
| 1917.75 (1917-10-02) | 9.36 | 0.143 | ac 19224 | exp 4397 | 524288 | no |
| 1917.84 (1917-11-05) | 8.80 | 0.127 | ac 19391 | exp 4468 | 524288 | no |
| 1917.86 (1917-11-10) | 9.24 | 0.093 | ac 19429 | exp 4478 | 524288 | no |
| 1917.94 (1917-12-09) | 8.87 | 0.082 | ac 19566 | exp 4518 | 524288 | no |
| 1917.94 (1917-12-10) | 9.38 | 0.085 | ac 19567 | exp 4520 | 524288 | no |
| 1917.98 (1917-12-24) | 8.90 | 0.145 | ac 19624 | exp 4533 | 540672 | no |
| 1918.10 (1918-02-04) | 8.97 | 0.120 | ac 19772 | exp 4549 | 524288 | no |

### Group 5: 1943.48-1943.60, max +1.20 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1943.48 (1943-06-26) | 9.37 | 0.144 | ac 37861 | exp 13347 | 524288 | no |
| 1943.60 (1943-08-06) | 9.55 | 0.106 | ac 37912 | exp 13427 | 524288 | no |

### Group 6: 1919.86-1919.86, max +1.11 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1919.86 (1919-11-09) | 9.45 | 0.134 | ac 21976 | exp 5090 | 524288 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 9): type ZAND, period 759 d, mag range 7.7 - 11.3 V, outburst field --, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag Yes, outburst type Z And.
- Nearest APASS refcat neighbor: N012002321713 at 18.4 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 1.26; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 60; corroborated groups: 3.

