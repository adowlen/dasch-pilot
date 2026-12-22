# Candidate Dossier: AS 221 (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star AS 221: eruption group 1946.36-1947.25: 2 points, 2 series (mf, rb), 2 nights, max +1.84 mag.

## 1. Target identity
- Name: AS 221; NODSV tier: confirmed; NODSV outbursts flag: -, type: -.
- Coordinates (NODSV): RA 258.0536 deg, Dec -32.6297 deg.
- DASCH APASS source: S222313024921 (ref 12222313024921), stdmag 13.05, color -2.99; separation from NODSV position 0.41 arcsec; refcat extract 22841 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 3182; measured detections: 127; non-detection (limiting-mag) rows: 3055.
- Time span of surviving detections: 1932.45 to 1947.29.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 59 of 127 detections rejected (46.5%).
- Separation > 15 arcsec from mean position: 2 rejected.
- SUSPECTED_DEFECT: 3 rejected.
- Surviving detections: 63 (detection rejection rate 50.4%).

## 4. Post-cut statistics
- Median 16.077 mag; MAD 0.135; robust sigma 0.200; full range 13.71 to 16.72.
- Chi-square vs constant: reduced chi2 29.5 on 11 error-bearing points (of 63 survivors).

## 5. Masking record (applied BEFORE flagging)
- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.
- Points removed from flagging by masking: 0.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1946.36-1947.25, max +1.84 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1946.36 (1946-05-11) | 14.23 | n/a | rb 14393 | exp 7794 | 268959744 | no |
| 1947.25 (1947-04-01) | 14.99 | 0.162 | mf 36090 | exp 8049 | 524416 | no |

### Group 2: 1941.50-1942.23, max +2.37 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1941.50 (1941-07-02) | 13.71 | n/a | rb 10885 | exp 6272 | 268959744 | no |
| 1942.23 (1942-03-25) | 13.96 | n/a | rb 11369 | exp 6386 | 277348352 | no |

### Group 3: 1944.54-1944.54, max +2.19 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1944.54 (1944-07-17) | 13.88 | n/a | rb 13053 | exp 7177 | 268959744 | no |

### Group 4: 1932.45-1932.45, max +1.32 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1932.45 (1932-06-11) | 14.75 | n/a | a 16102 | exp 4862 | 524288 | no |

### Group 5: 1938.34-1938.34, max +1.01 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1938.34 (1938-05-04) | 15.07 | n/a | b 63117 | exp 5699 | 524288 | no |

## 7. Plate cutouts
- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.

## 8. Comparison stars
- Not run for this dossier (reserved for the top dossiers).

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 46895): type ZAND, period n/a d, mag range 13.7 - 18.0 V, outburst field --, epoch --. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag -, outburst type -.
- Nearest APASS refcat neighbor: S2223130190042 at 13.2 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color -2.99; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 41 target stars attempted; 27 screened with >= 20 surviving detections; 14 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 7; corroborated groups: 1.

