# Candidate Dossier: Hen 3-40 (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star Hen 3-40: eruption group 1919.10-1920.36: 11 points, 2 series (am, mf), 9 nights, max +3.40 mag.

## 1. Target identity
- Name: Hen 3-40; NODSV tier: suspected; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 112.9197 deg, Dec -41.5891 deg.
- DASCH APASS source: APASS_J073140.7-413521 (ref 407314072413521), stdmag 13.06, color 0.69; separation from NODSV position 0.1 arcsec; refcat extract 1997 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 1719; measured detections: 806; non-detection (limiting-mag) rows: 913.
- Time span of surviving detections: 1895.82 to 1989.43.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 189 of 806 detections rejected (23.4%).
- Separation > 15 arcsec from mean position: 19 rejected.
- SUSPECTED_DEFECT: 91 rejected.
- Surviving detections: 507 (detection rejection rate 37.1%).

## 4. Post-cut statistics
- Median 12.949 mag; MAD 0.331; robust sigma 0.490; full range 9.55 to 15.12.
- Chi-square vs constant: reduced chi2 32.0 on 212 error-bearing points (of 507 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1919.10-1920.36, max +3.40 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1919.10 (1919-02-05) | 9.64 | 0.354 | am 14571 | exp 840 | 268959872 | no |
| 1919.13 (1919-02-18) | 10.39 | n/a | am 14576 | exp 843 | 524288 | no |
| 1919.25 (1919-04-01) | 10.10 | 0.091 | am 14593 | exp 849 | 524416 | no |
| 1919.25 (1919-04-01) | 10.07 | n/a | am 14594 | exp 850 | 524416 | no |
| 1919.25 (1919-04-02) | 9.55 | n/a | am 14596 | exp 851 | 1572864 | no |
| 1919.26 (1919-04-05) | 9.89 | n/a | am 14601 | exp 852 | 1572864 | no |
| 1919.26 (1919-04-07) | 10.00 | 0.262 | am 14608 | exp 853 | 524288 | no |
| 1920.19 (1920-03-10) | 11.28 | 0.116 | am 15080 | exp 874 | 524288 | no |
| 1920.28 (1920-04-14) | 11.30 | 0.111 | am 15096 | exp 881 | 524288 | no |
| 1920.30 (1920-04-20) | 11.04 | 0.069 | mf 5293 | exp 888 | 524416 | no |
| 1920.36 (1920-05-10) | 11.55 | 0.107 | am 15162 | exp 894 | 524288 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 83761): type UXOR:, period n/a d, mag range 11.6 - 13.3 V, outburst field --, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier suspected, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: APASS_J073141.2-413451 at 30.6 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 0.69; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 11; corroborated groups: 1.

