# Candidate Dossier: AG Dra (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star AG Dra: eruption group 1967.43-1969.51: 11 points, 2 series (dnr, dny), 7 nights, max +1.91 mag.

## 1. Target identity
- Name: AG Dra; NODSV tier: confirmed; NODSV outbursts flag: Yes, type: Z And.
- Coordinates (NODSV): RA 240.4208 deg, Dec 66.8028 deg.
- DASCH APASS source: APASS_J160141.0+664810 (ref 416014101664810), stdmag 11.20, color -88.80; separation from NODSV position 0.13 arcsec; refcat extract 350 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 3787; measured detections: 3684; non-detection (limiting-mag) rows: 103.
- Time span of surviving detections: 1893.16 to 1989.65.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 962 of 3684 detections rejected (26.1%).
- Separation > 15 arcsec from mean position: 98 rejected.
- SUSPECTED_DEFECT: 104 rejected.
- Surviving detections: 2520 (detection rejection rate 31.6%).

## 4. Post-cut statistics
- Median 10.956 mag; MAD 0.169; robust sigma 0.251; full range 8.13 to 11.77.
- Chi-square vs constant: reduced chi2 7.6 on 1553 error-bearing points (of 2520 survivors).

## 5. Masking record (applied BEFORE flagging)
- Documented windows masked for this star: [[1932.0, 1939.5], [1949.0, 1955.5], [1963.0, 1966.5], [1980.0, 1986.5], [1994.0, 1996.5], [2006.0, 2008.5]]. Source: Active stages 1932-39, 1949-55, 1963-66 (Hric et al. 2014, MNRAS 443, 1103); major outbursts 1936, 1951, 1966, 1980, 1994, 2006 with ~1 yr-spaced minors inside each stage (Galis et al. 2017; Leedjarv et al. 2016).
- Points removed from flagging by masking: 913.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1967.43-1969.51, max +1.91 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1967.43 (1967-06-06) | 9.04 | 0.206 | dnr 53 | exp 20558 | 524416 | no |
| 1967.43 (1967-06-06) | 9.69 | 0.059 | dny 57 | exp 20559 | 524416 | no |
| 1968.24 (1968-03-28) | 9.82 | 0.113 | dny 98 | exp 20562 | 524416 | no |
| 1968.40 (1968-05-26) | 9.79 | 0.096 | dny 113 | exp 20567 | 524416 | no |
| 1968.40 (1968-05-26) | 9.40 | 0.070 | dnr 101 | exp 20568 | 524416 | no |
| 1969.35 (1969-05-07) | 9.54 | 0.136 | dnr 170 | exp 20583 | 268959872 | no |
| 1969.36 (1969-05-12) | 9.41 | 0.188 | dny 173 | exp 20586 | 524416 | no |
| 1969.36 (1969-05-12) | 9.60 | 0.162 | dnr 172 | exp 20587 | 524416 | no |
| 1969.46 (1969-06-17) | 9.65 | 0.123 | dny 178 | exp 20594 | 524416 | no |
| 1969.46 (1969-06-17) | 9.16 | 0.106 | dnr 178 | exp 20595 | 524416 | no |
| 1969.51 (1969-07-07) | 9.73 | 0.101 | dny 180 | exp 20598 | 524416 | no |

### Group 2: 1975.35-1976.33, max +2.83 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1975.35 (1975-05-09) | 9.39 | 0.153 | dnr 660 | exp 20653 | 524416 | no |
| 1975.44 (1975-06-11) | 8.13 | n/a | dnr 667 | exp 20658 | 524416 | no |
| 1975.51 (1975-07-06) | 9.04 | 0.218 | dnr 682 | exp 20664 | 524416 | no |
| 1975.61 (1975-08-10) | 9.37 | 0.136 | dnr 691 | exp 20668 | 524416 | no |
| 1976.18 (1976-03-08) | 9.18 | n/a | dnr 770 | exp 20677 | 524416 | no |
| 1976.33 (1976-05-01) | 9.21 | 0.120 | dnr 798 | exp 20685 | 524416 | no |

### Group 3: 1978.25-1978.52, max +1.87 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1978.25 (1978-04-03) | 9.26 | n/a | dnr 960 | exp 20728 | 524416 | no |
| 1978.52 (1978-07-08) | 9.09 | 0.113 | dnr 977 | exp 20742 | 268959872 | no |

### Group 4: 1974.21-1974.21, max +1.76 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1974.21 (1974-03-18) | 9.20 | n/a | dnr 630 | exp 20620 | 524416 | no |

### Group 5: 1928.76-1928.76, max +1.55 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1928.76 (1928-10-06) | 9.41 | 0.166 | ai 26677 | exp 9125 | 524288 | no |

### Group 6: 1962.44-1962.44, max +1.47 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1962.44 (1962-06-11) | 9.49 | 0.113 | dnr 10 | exp 20547 | 524416 | no |

### Group 7: 1970.52-1970.52, max +1.21 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1970.52 (1970-07-08) | 9.75 | 0.127 | dny 227 | exp 20601 | 524416 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 13733): type ZAND, period 548.65 d, mag range 7.9 - 10.3 V, outburst field --, epoch 22. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag Yes, outburst type Z And.
- Nearest APASS refcat neighbor: N113122133693 at 39.6 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color -88.80; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 23; corroborated groups: 1.

