# Candidate dossier for adversarial critique

Dossier file: symb_v840_cen_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: V840 Cen (symbiotic screen)

**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star V840 Cen: eruption group 1916.42-1916.63: 9 points, 2 series (am, b), 5 nights, max +4.01 mag.

## 1. Target identity
- Name: V840 Cen; NODSV tier: confirmed; NODSV outbursts flag: Yes, type: -.
- Coordinates (NODSV): RA 200.2060 deg, Dec -55.8374 deg.
- DASCH APASS source: APASS_J132049.1-555012 (ref 413204912555012), stdmag 15.42, color 1.28; separation from NODSV position 4.02 arcsec; refcat extract 3302 sources.
- Bright-end regime (stdmag < 9): no.
- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.

## 2. Light curve, pre-cut
- Rows returned: 3302; measured detections: 385; non-detection (limiting-mag) rows: 2917.
- Time span of surviving detections: 1896.43 to 1986.18.

## 3. Rejection summary (counts on detections, in cut order)
- Standard AFLAGS (bits 7/12/13/14/16, 1-based): 219 of 385 detections rejected (56.9%).
- Separation > 15 arcsec from mean position: 4 rejected.
- SUSPECTED_DEFECT: 24 rejected.
- Surviving detections: 138 (detection rejection rate 64.2%).

## 4. Post-cut statistics
- Median 15.197 mag; MAD 0.209; robust sigma 0.309; full range 8.83 to 15.68.
- Chi-square vs constant: reduced chi2 216.9 on 43 error-bearing points (of 138 survivors).

## 5. Masking record (applied BEFORE flagging)
- Documented windows masked for this star: [[1931.5, 1933.5], [1983.5, 1985.5]]. Source: Outbursts in 1932 and probably 1984, found by hand on this star's DR7 curve (RNAAS 2025 note, DOI 10.3847/2515-5172/aec2de; also this project's candidate-menu.md). Masking these is the control case: the screen should NOT report them as new.
- Points removed from flagging by masking: 41.

## 6. Flagged points - EVERY group, corroborated first
### Group 1: 1916.42-1916.63, max +4.01 mag - CORROBORATED (>=2 series, >=2 nights)
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1916.42 (1916-06-04) | 12.28 | n/a | b 47071 | exp 1497 | 75497600 | YES |
| 1916.43 (1916-06-08) | 11.99 | n/a | am 11911 | exp 1500 | 0 | no |
| 1916.44 (1916-06-09) | 12.25 | n/a | am 11923 | exp 1502 | 0 | no |
| 1916.55 (1916-07-20) | 11.24 | n/a | am 12224 | exp 1541 | 0 | no |
| 1916.55 (1916-07-21) | 11.21 | 0.114 | am 12231 | exp 1542 | 0 | no |
| 1916.56 (1916-07-23) | 11.19 | n/a | am 12238 | exp 1543 | 0 | no |
| 1916.59 (1916-08-05) | 11.66 | n/a | am 12302 | exp 1553 | 1048576 | no |
| 1916.60 (1916-08-06) | 11.46 | n/a | am 12307 | exp 1555 | 0 | no |
| 1916.63 (1916-08-17) | 11.56 | n/a | am 12336 | exp 1560 | 0 | no |

### Group 2: 1922.32-1922.32, max +6.37 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1922.32 (1922-04-28) | 8.83 | 0.220 | am 15714 | exp 2044 | 68157568 | no |

### Group 3: 1918.28-1918.35, max +5.50 mag - not corroborated
| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |
|---|---|---|---|---|---|---|
| 1918.28 (1918-04-12) | 9.82 | n/a | b 52424 | exp 1718 | 128 | no |
| 1918.28 (1918-04-13) | 9.77 | n/a | b 52459 | exp 1723 | 268435584 | no |
| 1918.33 (1918-05-02) | 9.70 | n/a | b 52704 | exp 1736 | 128 | no |
| 1918.35 (1918-05-10) | 9.92 | 0.101 | b 52805 | exp 1746 | 276824192 | YES |

## 7. Plate cutouts
- am 12238 (1916-07-23, mag 11.19): cutout `cutouts/01543_am12238m0s0.fits`; central 11x11 median 4343, border median 3556, central excess 787, peak near center 4512 ADU.
- b 47071 (1916-06-04, mag 12.28): cutout `cutouts/01497_b47071m0s0.fits`; central 11x11 median 3415, border median 2191, central excess 1224, peak near center 6409 ADU.
- CONTROL b 61157 (1936-08-05, mag 15.49, at the median): central excess 2250, peak 5403 ADU.

## 8. Comparison stars
- APASS_J132045.6-554942 (stdmag 15.53, LC median 15.23): 0 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [].
- S212312317854 (stdmag nan, LC median 15.47): 0 points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): [].

## 9. Catalog cross-match
- VSX (vsx.aavso.org detail.top, OID 8137): type ZAND, period 792 d, mag range n/a, outburst field 1986, epoch 31. (Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)
- NODSV: tier confirmed, outbursts flag Yes, outburst type -.
- Nearest APASS refcat neighbor: S212312317779 at 16.3 arcsec. Source-splitting risk is material only within ~15-30 arcsec.
- Candidate APASS color 1.28; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).

## 10. Look-elsewhere accounting
- Screen population: 1035 target stars attempted; 363 screened with >= 20 surviving detections; 73 stars have at least one corroborated post-masking group; this dossier's star is one of them.
- This star's flagged points (all groups): 14; corroborated groups: 1.

