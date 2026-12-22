# Candidate Dossier: AS 201 (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star AS 201: eruption group 1948.34-1949.22: 4 points, 2 series (mf, rb), 4 nights, max +2.15 mag.

## 1. Target identity
- Name: AS 201; NODSV tier: confirmed; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 127.9287 deg, Dec -27.7588 deg.
- DASCH APASS source: APASS_J083142.9-274532 (ref 408314292274532), stdmag 12.52, color 0.71; separation from NODSV position 0.16 arcsec; refcat extract 3677 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 1477; measured detections: 357; non-detection (limiting-mag) rows: 1120.
- Time span of surviving detections: 1890.26 to 1989.43.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 79 of 357 detections rejected (22.1%).
- Separation > 15 arcsec from mean position: 10 rejected.
- SUSPECTED_DEFECT: 76 rejected.
- Surviving detections: 192 (detection rejection rate 46.2%).

## 4. Post-cut statistics
- Median 12.476 mag; MAD 0.132; robust sigma 0.195; full range 10.32 to 14.41.
- Chi-square vs constant: reduced chi2 14.0 on 96 error-bearing points (of 192 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1948.34-1949.22, max +2.15 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1948.34 (1948-05-04) | 11.03 | 0.142 | rb 15633 | exp 5608 | 9437184 | no |
| 1949.14 (1949-02-20) | 10.32 | 0.236 | mf 38070 | exp 5730 | 79691776 | no |
| 1949.22 (1949-03-20) | 10.92 | 0.268 | rb 16166 | exp 5753 | 9437184 | no |
| 1949.22 (1949-03-22) | 11.17 | 0.146 | rb 16168 | exp 5756 | 12582912 | no |

### Group 2: 1951.24-1951.24, max +1.67 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1951.24 (1951-03-29) | 10.81 | 0.202 | rb 16868 | exp 6302 | 9437184 | no |

### Group 3: 1938.17-1938.33, max +1.60 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1938.17 (1938-03-03) | 11.30 | 0.174 | rb 7747 | exp 3886 | 79691776 | no |
| 1938.33 (1938-05-01) | 10.88 | 0.173 | rb 7912 | exp 3933 | 9437184 | no |

### Group 4: 1939.36-1939.36, max +1.60 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1939.36 (1939-05-12) | 10.88 | 0.176 | rb 8705 | exp 4070 | 76546048 | no |

### Group 5: 1934.21-1934.21, max +1.38 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1934.21 (1934-03-16) | 11.10 | 0.150 | rb 4909 | exp 3432 | 79691776 | no |

### Group 6: 1944.95-1944.95, max +1.16 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1944.95 (1944-12-14) | 11.32 | n/a | bi 1802 | exp 4991 | 71303168 | no |

### Group 7: 1940.91-1940.91, max +1.14 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1940.91 (1940-11-27) | 11.34 | 0.202 | rb 10164 | exp 4234 | 9437312 | YES |

### Group 8: 1983.19-1983.34, max +1.12 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1983.19 (1983-03-11) | 11.40 | n/a | dsb 1019 | exp 6589 | 12582912 | no |
| 1983.34 (1983-05-03) | 11.36 | 0.154 | dsb 1038 | exp 6593 | 79691904 | YES |

### Group 9: 1942.36-1942.36, max +1.11 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1942.36 (1942-05-12) | 11.36 | n/a | am 22435 | exp 4557 | 12582912 | no |

### Group 10: 1947.22-1947.22, max +1.07 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1947.22 (1947-03-20) | 11.40 | 0.207 | rb 14941 | exp 5414 | 9437312 | YES |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 235345): type ZAND, period n/a d, mag range 11.81 - 11.91 V, outburst field --, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: S133021188906 at 8.5 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 0.71; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 15; corroborated groups: 1.

