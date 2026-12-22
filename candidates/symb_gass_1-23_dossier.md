# Candidate Dossier: GaSS 1-23 (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star GaSS 1-23: eruption group 1970.42-1971.65: 11 points, 3 series (dsb, dsr, dsy), 7 nights, max +3.53 mag.

## 1. Target identity
- Name: GaSS 1-23; NODSV tier: possible; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 257.8516 deg, Dec -12.2389 deg.
- DASCH APASS source: S2233000468 (ref 122233000468), stdmag 14.56, color 2.54; separation from NODSV position 0.16 arcsec; refcat extract 1478 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 2670; measured detections: 330; non-detection (limiting-mag) rows: 2340.
- Time span of surviving detections: 1899.53 to 1971.65.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 106 of 330 detections rejected (32.1%).
- Separation > 15 arcsec from mean position: 16 rejected.
- SUSPECTED_DEFECT: 68 rejected.
- Surviving detections: 140 (detection rejection rate 57.6%).

## 4. Post-cut statistics
- Median 15.371 mag; MAD 0.266; robust sigma 0.394; full range 11.84 to 16.34.
- Chi-square vs constant: reduced chi2 45.9 on 38 error-bearing points (of 140 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1970.42-1971.65, max +3.53 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1970.42 (1970-06-02) | 13.01 | n/a | dsy 41 | exp 10604 | 1572992 | no |
| 1970.43 (1970-06-05) | 12.83 | 0.120 | dsy 49 | exp 10607 | 1572992 | no |
| 1970.57 (1970-07-29) | 12.85 | 0.148 | dsy 90 | exp 10636 | 1572992 | no |
| 1970.64 (1970-08-23) | 13.08 | 0.174 | dsy 111 | exp 10662 | 1572992 | no |
| 1970.65 (1970-08-24) | 13.16 | 0.162 | dsy 113 | exp 10665 | 1572992 | no |
| 1971.55 (1971-07-21) | 13.59 | 0.164 | dsy 270 | exp 10690 | 1572992 | no |
| 1971.61 (1971-08-12) | 14.03 | 0.149 | dsb 284 | exp 10697 | 9961472 | no |
| 1971.61 (1971-08-12) | 11.84 | n/a | dsr 284 | exp 10695 | 1572992 | no |
| 1971.64 (1971-08-23) | 12.69 | n/a | dsy 298 | exp 10710 | 1572992 | no |
| 1971.64 (1971-08-23) | 14.16 | 0.126 | dsb 298 | exp 10712 | 1572864 | no |
| 1971.65 (1971-08-24) | 11.88 | n/a | dsr 301 | exp 10713 | 270008448 | no |

### Group 2: 1938.28-1938.28, max +2.56 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1938.28 (1938-04-12) | 12.81 | n/a | mf 24577 | exp 5985 | 524416 | no |

### Group 3: 1967.51-1967.51, max +2.27 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1967.51 (1967-07-07) | 13.10 | n/a | dny 58 | exp 10588 | 1572992 | no |

### Group 4: 1916.28-1916.28, max +2.24 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1916.28 (1916-04-11) | 13.13 | n/a | mc 10697 | exp 2424 | 524416 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 68060): type L:, period 49 d, mag range n/a, outburst field --, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier possible, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: S223300012378 at 14.1 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 2.54; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 14; corroborated groups: 1.

