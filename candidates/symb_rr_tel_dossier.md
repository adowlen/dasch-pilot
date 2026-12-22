# Candidate Dossier: RR Tel (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star RR Tel: eruption group 1970.71-1971.73: 29 points, 3 series (dsb, dsr, dsy), 11 nights, max +4.40 mag; eruption group 1981.65-1989.67: 69 points, 2 series (dsb, dsr), 46 nights, max +3.95 mag.

## 1. Target identity
- Name: RR Tel; NODSV tier: confirmed; NODSV outbursts flag: Yes, type: SyN.
- Coordinates (NODSV): RA 301.0773 deg, Dec -55.7259 deg.
- DASCH APASS source: APASS_J200418.5-554333 (ref 420041852554333), stdmag 12.13, color 0.33; separation from NODSV position 0.11 arcsec; refcat extract 1020 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 3138; measured detections: 1414; non-detection (limiting-mag) rows: 1724.
- Time span of surviving detections: 1889.52 to 1989.67.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 806 of 1414 detections rejected (57.0%).
- Separation > 15 arcsec from mean position: 36 rejected.
- SUSPECTED_DEFECT: 66 rejected.
- Surviving detections: 506 (detection rejection rate 64.2%).

## 4. Post-cut statistics
- Median 13.396 mag; MAD 1.774; robust sigma 2.630; full range 7.98 to 16.26.
- Chi-square vs constant: reduced chi2 436.2 on 276 error-bearing points (of 506 survivors).

## 5. Masking record (applied BEFORE flagging)
- Documented windows masked for this star: [[1943.75, 1947.0]]. Source: Symbiotic nova eruption 1944 (Belczynski et al. 2000, Table 7 type SyN). High state persists after the window.
- Points removed from flagging by masking: 75.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1970.71-1971.73, max +4.40 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1970.71 (1970-09-18) | 10.20 | 0.152 | dsb 132 | exp 5893 | 0 | no |
| 1970.71 (1970-09-18) | 9.06 | 0.133 | dsr 132 | exp 5895 | 128 | no |
| 1970.72 (1970-09-21) | 10.41 | 0.135 | dsb 135 | exp 5897 | 0 | no |
| 1970.72 (1970-09-21) | 10.39 | 0.132 | dsy 135 | exp 5898 | 128 | no |
| 1970.72 (1970-09-21) | 9.01 | 0.246 | dsr 135 | exp 5896 | 128 | no |
| 1970.73 (1970-09-22) | 10.31 | 0.135 | dsb 137 | exp 5899 | 0 | no |
| 1970.73 (1970-09-22) | 10.67 | 0.100 | dsy 137 | exp 5901 | 128 | no |
| 1970.73 (1970-09-22) | 8.99 | 0.188 | dsr 137 | exp 5900 | 128 | no |
| 1971.55 (1971-07-19) | 9.33 | 0.122 | dsr 266 | exp 5903 | 128 | no |
| 1971.55 (1971-07-19) | 10.30 | 0.101 | dsb 266 | exp 5902 | 0 | no |
| 1971.55 (1971-07-21) | 9.30 | 0.130 | dsr 271 | exp 5905 | 128 | no |
| 1971.55 (1971-07-21) | 9.82 | 0.137 | dsb 271 | exp 5906 | 0 | no |
| 1971.57 (1971-07-28) | 9.25 | 0.134 | dsr 280 | exp 5909 | 128 | no |
| 1971.57 (1971-07-28) | 10.03 | 0.118 | dsb 280 | exp 5908 | 0 | no |
| 1971.61 (1971-08-12) | 10.21 | 0.099 | dsb 285 | exp 5912 | 0 | no |
| 1971.62 (1971-08-15) | 10.42 | 0.128 | dsb 287 | exp 5916 | 0 | no |
| 1971.62 (1971-08-15) | 9.35 | 0.078 | dsr 287 | exp 5915 | 128 | no |
| 1971.63 (1971-08-19) | 10.34 | 0.137 | dsy 294 | exp 5918 | 128 | no |
| 1971.63 (1971-08-19) | 10.30 | 0.124 | dsb 294 | exp 5917 | 0 | no |
| 1971.63 (1971-08-19) | 9.27 | 0.109 | dsr 294 | exp 5919 | 128 | no |
| 1971.64 (1971-08-23) | 9.29 | 0.113 | dsr 299 | exp 5921 | 128 | no |
| 1971.64 (1971-08-23) | 10.32 | 0.099 | dsb 299 | exp 5922 | 0 | no |
| 1971.65 (1971-08-26) | 10.25 | 0.098 | dsb 304 | exp 5924 | 0 | no |
| 1971.65 (1971-08-26) | 10.25 | 0.136 | dsy 304 | exp 5925 | 128 | no |
| 1971.65 (1971-08-26) | 9.20 | 0.110 | dsr 304 | exp 5923 | 128 | no |
| 1971.72 (1971-09-21) | 9.37 | 0.168 | dsr 306 | exp 5928 | 128 | no |
| 1971.72 (1971-09-21) | 10.35 | 0.127 | dsb 306 | exp 5926 | 0 | no |
| 1971.73 (1971-09-22) | 9.42 | 0.110 | dsr 308 | exp 5930 | 128 | no |
| 1971.73 (1971-09-22) | 10.32 | 0.121 | dsy 308 | exp 5931 | 128 | no |

### Group 2: 1981.65-1989.67, max +3.95 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1981.65 (1981-08-27) | 10.78 | 0.093 | dsb 777 | exp 5959 | 0 | no |
| 1981.65 (1981-08-27) | 10.47 | 0.146 | dsb 780 | exp 5960 | 16384 | no |
| 1981.80 (1981-10-18) | 10.74 | 0.125 | dsb 801 | exp 5963 | 0 | no |
| 1981.82 (1981-10-28) | 10.74 | 0.144 | dsb 816 | exp 5964 | 0 | no |
| 1981.82 (1981-10-28) | 9.44 | 0.108 | dsr 439 | exp 5965 | 640 | no |
| 1982.32 (1982-04-26) | 10.45 | 0.219 | dsb 879 | exp 5966 | 16384 | no |
| 1982.46 (1982-06-19) | 10.85 | 0.115 | dsb 915 | exp 5971 | 0 | no |
| 1982.46 (1982-06-19) | 10.38 | 0.239 | dsb 917 | exp 5973 | 16384 | no |
| 1982.55 (1982-07-22) | 10.68 | 0.133 | dsb 923 | exp 5977 | 0 | no |
| 1982.61 (1982-08-11) | 9.82 | 0.138 | dsr 527 | exp 5979 | 640 | no |
| 1982.62 (1982-08-16) | 9.82 | 0.097 | dsr 529 | exp 5982 | 640 | no |
| 1982.62 (1982-08-16) | 10.54 | 0.111 | dsb 944 | exp 5983 | 16384 | no |
| 1983.45 (1983-06-12) | 10.72 | 0.108 | dsb 1062 | exp 5989 | 16384 | no |
| 1983.45 (1983-06-12) | 10.88 | 0.066 | dsb 1063 | exp 5990 | 0 | no |
| 1983.45 (1983-06-12) | 10.89 | 0.076 | dsb 1065 | exp 5991 | 0 | no |
| 1983.62 (1983-08-14) | 10.87 | 0.084 | dsb 1091 | exp 5999 | 0 | no |
| 1984.27 (1984-04-10) | 10.87 | 0.109 | dsb 1270 | exp 6001 | 16384 | no |
| 1984.27 (1984-04-10) | 10.00 | 0.144 | dsr 726 | exp 6002 | 16512 | no |
| 1984.28 (1984-04-10) | 9.90 | 0.143 | dsr 727 | exp 6003 | 128 | no |
| 1984.28 (1984-04-10) | 10.81 | 0.087 | dsb 1272 | exp 6004 | 0 | no |
| 1984.28 (1984-04-10) | 10.92 | 0.130 | dsb 1273 | exp 6005 | 16384 | no |
| 1984.33 (1984-04-29) | 10.68 | 0.107 | dsb 1292 | exp 6006 | 0 | no |
| 1984.34 (1984-05-03) | 10.83 | 0.091 | dsb 1306 | exp 6007 | 0 | no |
| 1984.43 (1984-06-06) | 11.02 | 0.097 | dsb 1347 | exp 6009 | 0 | no |
| 1984.43 (1984-06-06) | 10.82 | 0.104 | dsb 1348 | exp 6010 | 16384 | no |
| 1984.43 (1984-06-06) | 11.00 | 0.116 | dsb 1350 | exp 6011 | 0 | no |
| 1984.57 (1984-07-26) | 10.76 | 0.073 | dsb 1410 | exp 6015 | 16384 | no |
| 1984.57 (1984-07-26) | 10.98 | 0.087 | dsb 1412 | exp 6016 | 0 | no |
| 1984.57 (1984-07-26) | 10.97 | 0.074 | dsb 1414 | exp 6017 | 16384 | no |
| 1984.67 (1984-09-01) | 10.76 | 0.113 | dsb 1443 | exp 6020 | 268451840 | no |
| 1984.67 (1984-09-01) | 10.75 | 0.127 | dsb 1447 | exp 6022 | 16384 | no |
| 1984.71 (1984-09-17) | 10.57 | 0.112 | dsb 1463 | exp 6023 | 0 | no |
| 1984.74 (1984-09-27) | 11.11 | 0.077 | dsb 1480 | exp 6024 | 0 | no |
| 1984.74 (1984-09-27) | 10.97 | 0.120 | dsb 1483 | exp 6026 | 0 | no |
| 1984.81 (1984-10-23) | 10.84 | 0.094 | dsb 1495 | exp 6028 | 0 | no |
| 1985.31 (1985-04-25) | 10.98 | 0.087 | dsb 1632 | exp 6033 | 0 | no |
| 1985.37 (1985-05-17) | 10.89 | 0.137 | dsb 1651 | exp 6034 | 0 | no |
| 1985.39 (1985-05-24) | 10.79 | 0.108 | dsb 1671 | exp 6036 | 0 | no |
| 1985.46 (1985-06-16) | 10.99 | 0.089 | dsb 1701 | exp 6038 | 0 | no |
| 1985.46 (1985-06-16) | 10.84 | 0.135 | dsb 1706 | exp 6041 | 16384 | no |
| 1985.55 (1985-07-21) | 10.99 | 0.109 | dsb 1728 | exp 6045 | 0 | no |
| 1985.61 (1985-08-13) | 10.78 | 0.107 | dsb 1737 | exp 6046 | 0 | no |
| 1985.71 (1985-09-16) | 10.92 | 0.082 | dsb 1786 | exp 6052 | 0 | no |
| 1985.71 (1985-09-16) | 10.83 | 0.100 | dsb 1791 | exp 6055 | 16512 | no |
| 1985.79 (1985-10-17) | 10.87 | 0.108 | dsb 1824 | exp 6058 | 0 | no |
| 1986.29 (1986-04-15) | 11.08 | 0.118 | dsb 1957 | exp 6060 | 0 | no |
| 1986.37 (1986-05-14) | 10.70 | 0.121 | dsb 1980 | exp 6061 | 16384 | no |
| 1986.42 (1986-06-02) | 10.93 | 0.126 | dsb 1991 | exp 6062 | 0 | no |
| 1986.69 (1986-09-09) | 10.95 | 0.087 | dsb 2044 | exp 6069 | 0 | no |
| 1986.69 (1986-09-09) | 11.08 | 0.129 | dsb 2045 | exp 6070 | 0 | no |
| 1987.33 (1987-05-02) | 11.05 | 0.082 | dsb 2225 | exp 6077 | 0 | no |
| 1987.42 (1987-06-01) | 10.80 | 0.173 | dsb 2245 | exp 6080 | 16384 | no |
| 1987.50 (1987-07-03) | 11.09 | 0.117 | dsb 2290 | exp 6083 | 0 | no |
| 1987.50 (1987-07-03) | 10.88 | 0.123 | dsb 2292 | exp 6084 | 0 | no |
| 1987.62 (1987-08-14) | 10.85 | 0.140 | dsb 2337 | exp 6087 | 0 | no |
| 1987.63 (1987-08-19) | 10.99 | 0.103 | dsb 2347 | exp 6088 | 0 | no |
| 1987.79 (1987-10-15) | 11.10 | 0.092 | dsb 2380 | exp 6093 | 0 | no |
| 1987.79 (1987-10-15) | 10.96 | 0.114 | dsb 2382 | exp 6094 | 0 | no |
| 1988.28 (1988-04-12) | 11.06 | 0.100 | dsb 2525 | exp 6103 | 0 | no |
| 1988.31 (1988-04-21) | 11.13 | 0.086 | dsb 2562 | exp 6104 | 0 | no |
| 1988.44 (1988-06-09) | 11.08 | 0.118 | dsb 2596 | exp 6105 | 0 | no |
| 1988.46 (1988-06-15) | 11.08 | 0.106 | dsb 2615 | exp 6106 | 0 | no |
| 1988.46 (1988-06-15) | 11.06 | 0.083 | dsb 2616 | exp 6107 | 16384 | no |
| 1988.47 (1988-06-21) | 10.76 | 0.135 | dsb 2621 | exp 6109 | 0 | no |
| 1988.53 (1988-07-14) | 11.05 | 0.112 | dsb 2639 | exp 6110 | 0 | no |
| 1988.67 (1988-09-03) | 11.15 | 0.115 | dsb 2678 | exp 6113 | 0 | no |
| 1988.67 (1988-09-03) | 10.87 | 0.086 | dsb 2680 | exp 6114 | 0 | no |
| 1989.25 (1989-04-01) | 11.09 | 0.104 | dsb 2812 | exp 6117 | 1073758208 | no |
| 1989.67 (1989-09-01) | 11.25 | 0.100 | dsb 2879 | exp 6126 | 0 | no |

### Group 3: 1947.52-1948.25, max +5.20 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1947.52 (1947-07-10) | 8.34 | 0.107 | bi 3799 | exp 5165 | 1048576 | no |
| 1947.62 (1947-08-15) | 8.20 | 0.136 | bi 3927 | exp 5228 | 1048576 | no |
| 1947.69 (1947-09-09) | 8.74 | 0.188 | bi 3960 | exp 5243 | 1048576 | no |
| 1948.25 (1948-04-02) | 9.00 | 0.293 | bi 4206 | exp 5289 | 0 | no |

### Group 4: 1952.64-1952.64, max +4.05 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1952.64 (1952-08-22) | 9.35 | 0.168 | bi 5616 | exp 5869 | 0 | no |

### Group 5: 1951.51-1951.51, max +3.97 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1951.51 (1951-07-04) | 9.43 | 0.179 | bi 5394 | exp 5797 | 1048576 | no |

### Group 6: 1978.28-1979.79, max +3.13 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1978.28 (1978-04-14) | 10.36 | 0.114 | dsb 488 | exp 5937 | 0 | no |
| 1978.50 (1978-07-02) | 10.44 | 0.115 | dsb 527 | exp 5940 | 0 | no |
| 1978.50 (1978-07-04) | 10.54 | 0.102 | dsb 537 | exp 5942 | 0 | no |
| 1978.50 (1978-07-04) | 10.39 | 0.116 | dsb 538 | exp 5943 | 0 | no |
| 1978.50 (1978-07-04) | 10.61 | 0.091 | dsb 539 | exp 5944 | 0 | no |
| 1978.50 (1978-07-04) | 10.30 | 0.161 | dsb 540 | exp 5945 | 16384 | no |
| 1979.40 (1979-05-26) | 10.43 | 0.135 | dsb 584 | exp 5947 | 0 | no |
| 1979.40 (1979-05-27) | 10.65 | 0.104 | dsb 593 | exp 5948 | 16384 | no |
| 1979.40 (1979-05-27) | 10.59 | 0.184 | dsb 594 | exp 5949 | 0 | no |
| 1979.40 (1979-05-27) | 10.57 | 0.150 | dsb 595 | exp 5950 | 0 | no |
| 1979.41 (1979-05-30) | 10.39 | 0.170 | dsb 616 | exp 5951 | 0 | no |
| 1979.79 (1979-10-17) | 10.27 | 0.118 | dsb 635 | exp 5953 | 0 | no |
| 1979.79 (1979-10-18) | 10.50 | 0.159 | dsb 646 | exp 5954 | 0 | no |

## 7. Plate cutouts
- dsr 137 (1970-09-22, mag 8.99): cutout `cutouts/05900_dsr00137m0s0.fits`; central 11x11 median 7720, border median 3609, central excess 4111, peak near center 7736 ADU.
- dsb 271 (1971-07-21, mag 9.82): cutout `cutouts/05906_dsb00271m0s0.fits`; central 11x11 median 7608, border median 3342, central excess 4266, peak near center 7681 ADU.
- CONTROL mf 31645 (1943-06-08, mag 13.32, at the median): central excess 3244, peak 7582 ADU.

## 8. Comparison stars
- APASS_J200411.1-554727 (stdmag 11.59, LC median 11.50): 98 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [-0.56, -0.14, -0.27, -0.19, -0.41, -0.54, -0.29, -0.09, -0.21, -0.1].
- APASS_J200406.8-554756 (stdmag 13.34, LC median 13.39): 47 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [0.55, 0.36, 0.27, 0.09, -0.14, 0.06, 0.43, -0.44, 0.38, -0.1].

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 36253): type NC, period n/a d, mag range 6.5 - 16.5 p, outburst field 1944, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag Yes, outburst type SyN.
- Nearest APASS refcat neighbor: S31223234249 at 53.3 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 0.33; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 117; corroborated groups: 2.

