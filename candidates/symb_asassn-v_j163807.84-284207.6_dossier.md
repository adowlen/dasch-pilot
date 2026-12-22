# Candidate Dossier: ASASSN-V J163807.84-284207.6 (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star ASASSN-V J163807.84-284207.6: eruption group 1970.36-1971.47: 17 points, 3 series (dsb, dsr, dsy), 11 nights, max +2.43 mag.

## 1. Target identity
- Name: ASASSN-V J163807.84-284207.6; NODSV tier: confirmed; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 249.5326 deg, Dec -28.7021 deg.
- DASCH APASS source: APASS_J163807.8-284208 (ref 416380782284208), stdmag 14.98, color 1.22; separation from NODSV position 0.18 arcsec; refcat extract 4006 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 2690; measured detections: 264; non-detection (limiting-mag) rows: 2426.
- Time span of surviving detections: 1901.28 to 1989.49.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 133 of 264 detections rejected (50.4%).
- Separation > 15 arcsec from mean position: 1 rejected.
- SUSPECTED_DEFECT: 4 rejected.
- Surviving detections: 126 (detection rejection rate 52.3%).

## 4. Post-cut statistics
- Median 16.258 mag; MAD 0.268; robust sigma 0.397; full range 13.83 to 16.74.
- Chi-square vs constant: reduced chi2 44.9 on 27 error-bearing points (of 126 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1970.36-1971.47, max +2.43 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1970.36 (1970-05-11) | 13.93 | n/a | dsb 15 | exp 9051 | 524288 | no |
| 1970.36 (1970-05-11) | 14.06 | n/a | dsr 17 | exp 9054 | 268959872 | no |
| 1970.36 (1970-05-11) | 14.05 | n/a | dsb 17 | exp 9055 | 524288 | no |
| 1970.41 (1970-05-29) | 13.83 | 0.151 | dsb 30 | exp 9057 | 524288 | no |
| 1970.41 (1970-05-31) | 14.02 | n/a | dsb 34 | exp 9059 | 524288 | no |
| 1970.43 (1970-06-05) | 14.22 | n/a | dsb 48 | exp 9063 | 524288 | no |
| 1970.43 (1970-06-05) | 14.49 | 0.158 | dsy 48 | exp 9062 | 524416 | no |
| 1970.43 (1970-06-07) | 14.01 | 0.157 | dsb 51 | exp 9066 | 524288 | no |
| 1970.44 (1970-06-08) | 14.09 | n/a | dsb 53 | exp 9068 | 524288 | no |
| 1970.49 (1970-06-29) | 14.05 | n/a | dsb 62 | exp 9074 | 524288 | no |
| 1970.50 (1970-06-30) | 14.04 | n/a | dsb 65 | exp 9079 | 524288 | no |
| 1970.56 (1970-07-23) | 14.23 | n/a | dsb 77 | exp 9082 | 524288 | no |
| 1970.57 (1970-07-26) | 14.54 | 0.168 | dsy 81 | exp 9086 | 524416 | no |
| 1971.41 (1971-05-28) | 14.90 | 0.168 | dsy 226 | exp 9103 | 524416 | no |
| 1971.45 (1971-06-15) | 14.16 | 0.195 | dsb 232 | exp 9105 | 524288 | no |
| 1971.47 (1971-06-20) | 14.90 | 0.154 | dsy 241 | exp 9107 | 524416 | no |
| 1971.47 (1971-06-22) | 14.75 | 0.175 | dsy 244 | exp 9111 | 524416 | no |

### Group 2: 1989.49-1989.49, max +1.90 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1989.49 (1989-06-30) | 14.35 | 0.191 | dsb 2848 | exp 9285 | 524288 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 800662): type SR, period 516 d, mag range 13.74 - 13.87 V, outburst field --, epoch 17. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: S222232370109 at 29.2 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 1.22; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 18; corroborated groups: 1.

