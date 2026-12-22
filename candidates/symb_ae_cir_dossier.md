# Candidate Dossier: AE Cir (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star AE Cir: eruption group 1950.43-1952.21: 11 points, 2 series (am, ax), 9 nights, max +3.14 mag.

## 1. Target identity
- Name: AE Cir; NODSV tier: confirmed; NODSV outbursts flag: Yes, type: Z And.
- Coordinates (NODSV): RA 221.2138 deg, Dec -69.3930 deg.
- DASCH APASS source: S21330229737 (ref 1221330229737), stdmag 12.77, color -0.51; separation from NODSV position 0.23 arcsec; refcat extract 10944 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 3741; measured detections: 1563; non-detection (limiting-mag) rows: 2178.
- Time span of surviving detections: 1893.34 to 1989.68.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 512 of 1563 detections rejected (32.8%).
- Separation > 15 arcsec from mean position: 70 rejected.
- SUSPECTED_DEFECT: 245 rejected.
- Surviving detections: 736 (detection rejection rate 52.9%).

## 4. Post-cut statistics
- Median 13.141 mag; MAD 0.550; robust sigma 0.815; full range 10.00 to 16.36.
- Chi-square vs constant: reduced chi2 44.9 on 294 error-bearing points (of 736 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1950.43-1952.21, max +3.14 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1950.43 (1950-06-06) | 12.11 | 0.181 | am 27923 | exp 7271 | 9961472 | no |
| 1950.44 (1950-06-09) | 11.95 | 0.152 | am 27934 | exp 7282 | 9961472 | no |
| 1950.47 (1950-06-19) | 12.07 | 0.157 | am 27943 | exp 7288 | 9961472 | no |
| 1950.47 (1950-06-19) | 11.81 | 0.187 | am 27944 | exp 7289 | 1572864 | no |
| 1950.52 (1950-07-09) | 12.04 | 0.216 | am 27961 | exp 7298 | 9961472 | no |
| 1950.52 (1950-07-09) | 12.00 | 0.224 | am 27962 | exp 7300 | 1572864 | no |
| 1950.53 (1950-07-11) | 11.95 | 0.138 | am 27968 | exp 7304 | 278396928 | no |
| 1950.54 (1950-07-17) | 11.97 | 0.219 | am 27980 | exp 7309 | 9961472 | no |
| 1950.59 (1950-08-02) | 11.77 | 0.198 | am 28001 | exp 7319 | 9961472 | no |
| 1951.24 (1951-03-30) | 11.96 | 0.132 | am 28167 | exp 7357 | 9961472 | no |
| 1952.21 (1952-03-18) | 10.00 | 0.200 | ax 4685 | exp 7407 | 9961600 | YES |

### Group 2: 1942.56-1942.56, max +1.65 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1942.56 (1942-07-24) | 11.49 | 0.107 | mf 30758 | exp 4858 | 1572992 | no |

### Group 3: 1981.19-1981.19, max +1.18 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1981.19 (1981-03-09) | 11.96 | 0.144 | dsb 699 | exp 7674 | 9961472 | no |

### Group 4: 1954.33-1954.33, max +1.14 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1954.33 (1954-05-01) | 12.00 | 0.205 | ax 4830 | exp 7508 | 9961472 | no |

### Group 5: 1939.39-1940.27, max +1.06 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1939.39 (1939-05-24) | 12.08 | 0.135 | am 19775 | exp 3973 | 9961472 | no |
| 1940.27 (1940-04-09) | 12.09 | 0.140 | am 20486 | exp 4162 | 9961472 | no |

### Group 6: 1926.45-1926.45, max +1.06 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1926.45 (1926-06-13) | 12.11 | 0.141 | ax 1692 | exp 2502 | 9961472 | no |
| 1926.45 (1926-06-16) | 12.08 | 0.173 | ax 1703 | exp 2516 | 9961472 | no |

### Group 7: 1928.15-1928.37, max +1.04 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1928.15 (1928-02-26) | 12.13 | 0.187 | ax 2193 | exp 2572 | 1572864 | no |
| 1928.37 (1928-05-15) | 12.10 | 0.185 | ax 2367 | exp 2597 | 9961472 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 9458): type ZAND+ELL:, period n/a d, mag range 11.5 - 15.5 V, outburst field --, epoch 14. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag Yes, outburst type Z And.
- Nearest APASS refcat neighbor: APASS_J144450.7-692336 at 3.7 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color -0.51; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 20; corroborated groups: 1.

