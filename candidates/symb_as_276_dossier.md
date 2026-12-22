# Candidate Dossier: AS 276 (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star AS 276: eruption group 1970.41-1971.55: 17 points, 2 series (dsr, dsy), 13 nights, max +2.65 mag.

## 1. Target identity
- Name: AS 276; NODSV tier: confirmed; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 272.2897 deg, Dec -41.2241 deg.
- DASCH APASS source: S301003330 (ref 12301003330), stdmag n/a, color n/a; separation from NODSV position 0.17 arcsec; refcat extract 14440 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 3563; measured detections: 856; non-detection (limiting-mag) rows: 2707.
- Time span of surviving detections: 1895.42 to 1981.65.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 310 of 856 detections rejected (36.2%).
- Separation > 15 arcsec from mean position: 0 rejected.
- SUSPECTED_DEFECT: 10 rejected.
- Surviving detections: 536 (detection rejection rate 37.4%).

## 4. Post-cut statistics
- Median 14.805 mag; MAD 0.162; robust sigma 0.241; full range 11.50 to 15.43.
- Chi-square vs constant: reduced chi2 22.8 on 125 error-bearing points (of 536 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1970.41-1971.55, max +2.65 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1970.41 (1970-05-31) | 12.53 | n/a | dsr 35 | exp 8020 | 1572992 | no |
| 1970.42 (1970-06-03) | 13.39 | n/a | dsy 45 | exp 8024 | 1589376 | no |
| 1970.49 (1970-06-29) | 13.32 | n/a | dsy 63 | exp 8034 | 1572992 | no |
| 1970.50 (1970-07-01) | 13.22 | n/a | dsy 67 | exp 8035 | 1589376 | no |
| 1970.50 (1970-07-03) | 13.18 | n/a | dsy 71 | exp 8043 | 1589376 | no |
| 1970.51 (1970-07-07) | 13.33 | 0.224 | dsy 76 | exp 8051 | 1589376 | no |
| 1970.56 (1970-07-23) | 13.45 | n/a | dsy 78 | exp 8053 | 1572992 | no |
| 1970.57 (1970-07-26) | 13.43 | n/a | dsy 82 | exp 8061 | 270008448 | no |
| 1970.57 (1970-07-27) | 13.57 | n/a | dsy 85 | exp 8062 | 1572992 | no |
| 1970.57 (1970-07-28) | 13.53 | n/a | dsy 88 | exp 8066 | 1572992 | no |
| 1971.47 (1971-06-20) | 13.23 | n/a | dsy 242 | exp 8077 | 270008448 | no |
| 1971.48 (1971-06-23) | 12.32 | n/a | dsr 248 | exp 8083 | 1572992 | no |
| 1971.53 (1971-07-14) | 13.35 | 0.230 | dsy 255 | exp 8087 | 1589376 | no |
| 1971.54 (1971-07-16) | 13.35 | 0.201 | dsy 260 | exp 8092 | 1589376 | no |
| 1971.54 (1971-07-18) | 13.52 | n/a | dsy 263 | exp 8096 | 1572992 | no |
| 1971.54 (1971-07-18) | 12.16 | n/a | dsr 263 | exp 8097 | 1572992 | no |
| 1971.55 (1971-07-20) | 13.47 | n/a | dsy 267 | exp 8099 | 1572992 | no |

### Group 2: 1952.54-1953.61, max +3.30 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1952.54 (1952-07-16) | 12.27 | n/a | mf 40169 | exp 7783 | 540800 | no |
| 1952.57 (1952-07-27) | 12.15 | n/a | mf 40185 | exp 7804 | 540800 | no |
| 1952.57 (1952-07-27) | 12.38 | 0.148 | mf 40192 | exp 7810 | 1572992 | no |
| 1952.57 (1952-07-27) | 12.14 | n/a | mf 40193 | exp 7812 | 1589376 | no |
| 1952.57 (1952-07-28) | 11.97 | 0.182 | mf 40194 | exp 7813 | 540800 | no |
| 1952.62 (1952-08-13) | 11.99 | n/a | mf 40229 | exp -1 | 270024832 | no |
| 1952.62 (1952-08-14) | 11.50 | 0.172 | mf 40234 | exp 7832 | 1589376 | no |
| 1952.63 (1952-08-18) | 12.12 | 0.130 | mf 40244 | exp 7842 | 1589376 | no |
| 1952.63 (1952-08-19) | 12.03 | n/a | mf 40251 | exp 7847 | 1589376 | no |
| 1952.64 (1952-08-22) | 11.89 | 0.132 | mf 40254 | exp 7851 | 1589376 | no |
| 1952.66 (1952-08-28) | 11.87 | 0.154 | mf 40269 | exp 7860 | 1589376 | no |
| 1953.53 (1953-07-12) | 12.72 | 0.151 | mf 40588 | exp 7952 | 1589376 | no |
| 1953.58 (1953-07-31) | 12.49 | 0.216 | mf 40592 | exp 7959 | 1589376 | no |
| 1953.59 (1953-08-04) | 12.89 | n/a | mf 40600 | exp 7977 | 540800 | no |
| 1953.60 (1953-08-07) | 12.39 | n/a | mf 40605 | exp 7985 | 540800 | no |
| 1953.61 (1953-08-11) | 12.29 | n/a | mf 40608 | exp 7986 | 1589376 | no |
| 1953.61 (1953-08-12) | 12.07 | n/a | mf 40611 | exp 7987 | 1589376 | no |

### Group 3: 1950.52-1951.29, max +2.67 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1950.52 (1950-07-10) | 12.36 | n/a | mf 39112 | exp 7561 | 524416 | no |
| 1951.29 (1951-04-17) | 12.14 | n/a | mf 39510 | exp -1 | 540800 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 241077): type ZAND, period n/a d, mag range 13.2 - 14.1 V, outburst field --, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: S3010033116792 at 10.1 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color n/a; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 36; corroborated groups: 1.

