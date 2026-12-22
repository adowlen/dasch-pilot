# Candidate Dossier: Bl 3-2 (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star Bl 3-2: eruption group 1941.46-1942.42: 2 points, 2 series (b, mf), 2 nights, max +3.58 mag.

## 1. Target identity
- Name: Bl 3-2; NODSV tier: suspected; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 266.4799 deg, Dec -26.9697 deg.
- DASCH APASS source: APASS_J174555.2-265811 (ref 417455522265811), stdmag 15.72, color 1.31; separation from NODSV position 0.12 arcsec; refcat extract 7468 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 2538; measured detections: 289; non-detection (limiting-mag) rows: 2249.
- Time span of surviving detections: 1901.28 to 1972.66.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 102 of 289 detections rejected (35.3%).
- Separation > 15 arcsec from mean position: 11 rejected.
- SUSPECTED_DEFECT: 13 rejected.
- Surviving detections: 163 (detection rejection rate 43.6%).

## 4. Post-cut statistics
- Median 15.613 mag; MAD 0.139; robust sigma 0.207; full range 11.60 to 16.27.
- Chi-square vs constant: reduced chi2 257.8 on 24 error-bearing points (of 163 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1941.46-1942.42, max +3.58 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1941.46 (1941-06-16) | 12.13 | n/a | mf 29227 | exp 5872 | 9437312 | YES |
| 1942.42 (1942-06-02) | 12.03 | n/a | b 67537 | exp 6162 | 8388736 | YES |

### Group 2: 1953.68-1953.68, max +4.02 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1953.68 (1953-09-05) | 12.09 | n/a | mf 40627 | exp 9898 | 9453696 | YES |
| 1953.68 (1953-09-06) | 11.60 | n/a | mf 40630 | exp 9899 | 344998016 | YES |

### Group 3: 1945.54-1945.54, max +3.78 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1945.54 (1945-07-18) | 11.83 | 0.116 | b 70910 | exp 7295 | 276824192 | YES |

### Group 4: 1943.45-1944.42, max +3.75 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1943.45 (1943-06-15) | 12.01 | n/a | b 68641 | exp 6608 | 8388736 | YES |
| 1943.55 (1943-07-21) | 11.89 | n/a | b 68776 | exp 6663 | 8388736 | YES |
| 1944.42 (1944-06-01) | 11.87 | n/a | b 69410 | exp 6837 | 8388736 | YES |

### Group 5: 1952.34-1952.58, max +3.58 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1952.34 (1952-05-03) | 12.15 | n/a | mf 40026 | exp 9399 | 76546176 | YES |
| 1952.54 (1952-07-16) | 12.25 | 0.102 | mf 40171 | exp 9492 | 8388736 | YES |
| 1952.57 (1952-07-27) | 12.28 | 0.090 | mf 40187 | exp 9537 | 8388736 | YES |
| 1952.57 (1952-07-28) | 12.17 | 0.101 | mf 40196 | exp 9545 | 8388736 | YES |
| 1952.57 (1952-07-28) | 12.04 | 0.145 | mf 40200 | exp 9547 | 76546176 | YES |
| 1952.58 (1952-07-29) | 12.10 | n/a | mf 40204 | exp 9552 | 9437312 | YES |
| 1952.58 (1952-07-30) | 12.04 | n/a | mf 40211 | exp 9560 | 277889152 | YES |

### Group 6: 1950.51-1950.52, max +3.49 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1950.51 (1950-07-05) | 14.42 | n/a | mf 39098 | exp 9078 | 0 | no |
| 1950.52 (1950-07-10) | 12.12 | 0.151 | mf 39114 | exp 9094 | 8388736 | YES |

### Group 7: 1938.50-1938.50, max +2.22 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1938.50 (1938-07-01) | 13.39 | n/a | rb 8089 | exp 5340 | 277872640 | no |

### Group 8: 1972.66-1972.66, max +1.45 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1972.66 (1972-08-29) | 14.16 | n/a | dsy 385 | exp 9992 | 269484160 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 453479): type GCAS:, period n/a d, mag range 13.42 - 13.84 G, outburst field --, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier suspected, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: S22213301360 at 19.7 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 1.31; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 19; corroborated groups: 1.

