# Candidate Dossier: V627 Cas (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star V627 Cas: eruption group 1944.76-1947.76: 40 points, 2 series (ir, mc), 17 nights, max +4.71 mag; eruption group 1934.64-1935.69: 3 points, 2 series (ma, mc), 3 nights, max +4.20 mag; eruption group 1940.98-1941.90: 4 points, 2 series (ma, mc), 3 nights, max +3.94 mag.

## 1. Target identity
- Name: V627 Cas; NODSV tier: possible; NODSV outbursts flag: Yes?, type: SyN?.
- Coordinates (NODSV): RA 344.4207 deg, Dec 58.8201 deg.
- DASCH APASS source: APASS_J225741.0+584913 (ref 422574101584913), stdmag 15.26, color 2.74; separation from NODSV position 0.49 arcsec; refcat extract 2929 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 5855; measured detections: 477; non-detection (limiting-mag) rows: 5378.
- Time span of surviving detections: 1894.93 to 1981.65.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 128 of 477 detections rejected (26.8%).
- Separation > 15 arcsec from mean position: 0 rejected.
- SUSPECTED_DEFECT: 34 rejected.
- Surviving detections: 315 (detection rejection rate 34.0%).

## 4. Post-cut statistics
- Median 14.183 mag; MAD 0.425; robust sigma 0.630; full range 9.38 to 15.40.
- Chi-square vs constant: reduced chi2 857.4 on 76 error-bearing points (of 315 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1944.76-1947.76, max +4.71 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1944.76 (1944-10-05) | 10.40 | 0.063 | mc 33625 | exp 18365 | 524416 | no |
| 1945.66 (1945-08-31) | 10.74 | 0.083 | mc 34152 | exp 18723 | 524416 | no |
| 1945.74 (1945-09-27) | 10.70 | 0.072 | mc 34210 | exp 18802 | 524416 | no |
| 1945.77 (1945-10-10) | 9.90 | n/a | ir 8091 | exp 18872 | 524416 | no |
| 1945.77 (1945-10-10) | 9.99 | n/a | ir 8092 | exp 18875 | 524416 | no |
| 1945.77 (1945-10-10) | 9.95 | n/a | ir 8096 | exp 18882 | 524416 | no |
| 1945.79 (1945-10-18) | 10.69 | 0.169 | mc 34273 | exp 18916 | 524416 | no |
| 1945.85 (1945-11-06) | 10.06 | 0.080 | ir 8194 | exp 18985 | 524416 | no |
| 1945.85 (1945-11-06) | 10.02 | 0.084 | ir 8200 | exp 18990 | 524416 | no |
| 1945.85 (1945-11-07) | 10.16 | 0.176 | ir 8214 | exp 19002 | 524416 | no |
| 1945.85 (1945-11-07) | 10.11 | n/a | ir 8216 | exp 19005 | 524416 | no |
| 1945.90 (1945-11-26) | 11.30 | 0.107 | ir 8271 | exp 19063 | 524416 | no |
| 1945.90 (1945-11-26) | 9.82 | n/a | ir 8272 | exp 19065 | 524416 | no |
| 1945.90 (1945-11-26) | 9.95 | 0.088 | ir 8274 | exp 19067 | 524416 | no |
| 1945.94 (1945-12-08) | 9.47 | 0.152 | ir 8308 | exp 19094 | 524416 | no |
| 1945.94 (1945-12-09) | 9.94 | 0.138 | ir 8311 | exp 19099 | 524416 | no |
| 1945.94 (1945-12-09) | 10.09 | 0.128 | ir 8312 | exp 19107 | 524416 | no |
| 1945.95 (1945-12-13) | 9.92 | 0.091 | ir 8344 | exp 19128 | 524416 | no |
| 1946.76 (1946-10-04) | 10.89 | n/a | ir 9154 | exp 19516 | 524416 | no |
| 1946.76 (1946-10-04) | 11.02 | n/a | ir 9161 | exp 19519 | 524416 | no |
| 1946.76 (1946-10-04) | 10.95 | 0.088 | ir 9165 | exp 19521 | 524416 | no |
| 1946.76 (1946-10-05) | 11.03 | n/a | ir 9182 | exp 19532 | 524416 | no |
| 1946.76 (1946-10-05) | 11.02 | n/a | ir 9190 | exp 19535 | 524416 | no |
| 1946.76 (1946-10-05) | 11.02 | n/a | ir 9198 | exp 19539 | 524416 | no |
| 1946.76 (1946-10-05) | 11.06 | 0.055 | ir 9205 | exp 19543 | 524416 | no |
| 1946.79 (1946-10-17) | 10.97 | 0.067 | ir 9254 | exp 19706 | 524416 | no |
| 1946.81 (1946-10-22) | 11.03 | n/a | ir 9269 | exp 19729 | 524416 | no |
| 1946.81 (1946-10-22) | 10.99 | n/a | ir 9275 | exp 19737 | 524416 | no |
| 1946.81 (1946-10-23) | 11.01 | n/a | ir 9295 | exp 19745 | 524416 | no |
| 1946.81 (1946-10-25) | 11.10 | 0.125 | ir 9335 | exp 19773 | 524416 | no |
| 1946.85 (1946-11-06) | 11.10 | 0.114 | ir 9389 | exp 19820 | 524416 | no |
| 1946.85 (1946-11-07) | 11.22 | 0.103 | ir 9412 | exp 19829 | 524416 | no |
| 1946.85 (1946-11-07) | 11.27 | 0.168 | ir 9416 | exp 19830 | 524416 | no |
| 1946.85 (1946-11-07) | 11.34 | 0.079 | ir 9420 | exp 19832 | 524416 | no |
| 1946.85 (1946-11-07) | 11.06 | 0.096 | ir 9423 | exp 19834 | 524416 | no |
| 1946.91 (1946-11-28) | 11.04 | 0.102 | ir 9486 | exp 19872 | 524416 | no |
| 1946.91 (1946-11-29) | 11.18 | 0.123 | ir 9507 | exp 19875 | 524416 | no |
| 1946.91 (1946-11-30) | 10.97 | 0.075 | ir 9512 | exp 19878 | 524416 | no |
| 1946.91 (1946-11-30) | 11.09 | 0.064 | ir 9527 | exp 19884 | 524416 | no |
| 1947.76 (1947-10-05) | 10.47 | 0.079 | mc 35686 | exp 20334 | 524416 | no |

### Group 2: 1934.64-1935.69, max +4.20 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1934.64 (1934-08-22) | 10.16 | n/a | mc 27396 | exp 12195 | 524416 | no |
| 1935.63 (1935-08-18) | 9.98 | n/a | ma 4671 | exp 12495 | 524416 | no |
| 1935.69 (1935-09-11) | 10.52 | n/a | mc 27851 | exp 12532 | 524416 | no |

### Group 3: 1940.98-1941.90, max +3.94 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1940.98 (1940-12-24) | 10.25 | n/a | ma 8563 | exp 16093 | 524416 | no |
| 1940.98 (1940-12-24) | 10.33 | n/a | ma 8564 | exp 16097 | 524416 | no |
| 1941.06 (1941-01-21) | 10.37 | n/a | ma 8635 | exp 16152 | 524416 | no |
| 1941.90 (1941-11-25) | 10.43 | 0.103 | mc 31797 | exp 16742 | 524416 | no |

### Group 4: 1922.69-1922.69, max +4.80 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1922.69 (1922-09-08) | 9.38 | 0.043 | mc 18972 | exp 7751 | 524416 | no |
| 1922.69 (1922-09-09) | 9.52 | n/a | mc 18982 | exp 7760 | 540800 | no |

### Group 5: 1939.85-1939.95, max +4.35 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1939.85 (1939-11-09) | 9.83 | n/a | rh 9283 | exp 15250 | 524416 | no |
| 1939.87 (1939-11-16) | 9.93 | 0.125 | rh 9296 | exp 15284 | 524416 | no |
| 1939.95 (1939-12-15) | 9.94 | 0.150 | rh 9373 | exp 15387 | 524416 | no |

### Group 6: 1949.63-1949.63, max +3.87 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1949.63 (1949-08-17) | 10.32 | n/a | mc 36474 | exp 21653 | 524416 | no |

### Group 7: 1951.88-1951.88, max +3.63 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1951.88 (1951-11-19) | 10.55 | n/a | ma 10955 | exp 23552 | 524416 | no |

### Group 8: 1943.63-1943.63, max +3.52 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1943.63 (1943-08-20) | 10.66 | n/a | mc 33040 | exp 17770 | 524416 | no |

### Group 9: 1967.75-1967.75, max +3.39 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1967.75 (1967-10-03) | 10.79 | 0.128 | dnr 65 | exp 24030 | 1589376 | no |

### Group 10: 1936.81-1936.91, max +3.34 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1936.81 (1936-10-24) | 10.85 | n/a | mc 28537 | exp 13001 | 524416 | no |
| 1936.82 (1936-10-25) | 11.00 | 0.127 | mc 28556 | exp 13010 | 524416 | no |
| 1936.91 (1936-11-29) | 10.91 | n/a | mc 28631 | exp 13070 | 524416 | no |

### Group 11: 1978.83-1978.83, max +3.11 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1978.83 (1978-10-30) | 11.07 | 0.133 | dnr 994 | exp 24181 | 1572992 | no |

### Group 12: 1921.62-1921.62, max +2.77 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1921.62 (1921-08-16) | 11.41 | 0.063 | mc 17750 | exp 7435 | 524416 | no |

### Group 13: 1926.95-1927.76, max +2.71 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1926.95 (1926-12-14) | 11.48 | 0.069 | mc 22266 | exp 9115 | 524416 | no |
| 1927.76 (1927-10-07) | 11.52 | 0.088 | mc 22756 | exp 9348 | 8929408 | YES |

### Group 14: 1966.61-1966.61, max +1.35 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1966.61 (1966-08-12) | 12.83 | 0.133 | dny 1352 | exp 24019 | 524416 | no |

## 7. Plate cutouts
- ir 8308 (1945-12-08, mag 9.47): cutout `cutouts/19094_ir08308m0s0.fits`; central 11x11 median 6310, border median 3982, central excess 2328, peak near center 7552 ADU.
- mc 33625 (1944-10-05, mag 10.40): cutout `cutouts/18365_mc33625m0s0.fits`; central 11x11 median 7533, border median 3677, central excess 3856, peak near center 7707 ADU.
- CONTROL mc 25592 (1931-08-20, mag 14.32, at the median): central excess 549, peak 5534 ADU.

## 8. Comparison stars
- N012331115802 (stdmag 15.21, LC median 13.56): 3 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [3.4, 3.37, 3.35].
- N012331115803 (stdmag 15.91, LC median 13.93): 2 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [2.65, 2.75].

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 6958): type SR:, period 380 d, mag range 12.4 - 13.24 V, outburst field --, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier possible, outbursts flag Yes?, outburst type SyN?.
- Nearest APASS refcat neighbor: N012331115726 at 17.6 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 2.74; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 64; corroborated groups: 3.

