# Candidate dossier for adversarial critique

Dossier file: src_251_vanished_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Dossier: vanished-star candidate, DASCH source T139529631 (local_id 251)

## 1. Target identity and claim

- Reference catalog: APASS (DASCH DR7 refcat extract, RY Cnc field, 517 sources).
- Coordinates (APASS): RA 130.09201 deg, Dec 19.67013 deg.
- APASS stdmag 7.70, color 1.17; refcat proper motion 68.7 mas/yr.
- Nearest refcat neighbor: 52.6 arcsec (N231222016218) - source-splitting check per pilot-design.md cut 6.
- **Claim**: the source was solidly detected early in the plate record (median mag 8.16 from 53 good detections, 30.2 yr span) and is absent from every late plate (year >= 1950) despite 583 plates reaching at least 1 mag deeper than that brightness. Last good detection: 1946.23.

## 2. Light curve, pre-cut

- Total rows 4585: 4324 detections, 261 non-detection rows, all 261 non-detections with a finite limiting_mag_local.
- Detection span 1903.88 to 1946.23.

## 3. Rejection summary (detections only, in order)

- DASCH standard AFLAGS: 4051 removed.
- Separation > 15 arcsec: 141 removed.
- SUSPECTED_DEFECT: 55 removed.
- Surviving good detections: 77 of 4324 (1.8%).

## 4. Era detection statistics (the vanishing evidence)

| Decade | Rows | Good detections | Deep opportunities (lim >= M_early + 1) | Detections on deep rows |
|---|---|---|---|---|
| 1880s | 4 | 0 | 4 | 0 |
| 1890s | 57 | 0 | 57 | 0 |
| 1900s | 660 | 14 | 644 | 14 |
| 1910s | 836 | 23 | 824 | 23 |
| 1920s | 573 | 13 | 564 | 13 |
| 1930s | 1040 | 15 | 1035 | 15 |
| 1940s | 828 | 12 | 822 | 12 |
| 1950s | 303 | 0 | 299 | 0 |
| 1960s | 25 | 0 | 25 | 0 |
| 1970s | 125 | 0 | 125 | 0 |
| 1980s | 134 | 0 | 134 | 0 |

- Early median magnitude M_early = 8.16 (MAD 0.294); early detection fraction on deep plates: 0.02.
- **Late-window cut autopsy**: the late window contains 514 raw detections (median mag 8.87). Of those, 8 survive the standard AFLAGS mask, 7 of the survivors are then removed by the separation cut, and 0 survive all cuts. The vanishing statistic counts only post-cut detections.
- Late window: 587 rows, 583 deep opportunities on 583 plates / 21 series spanning 39.9 yr; 583 of them after the last detection. Late detections: 0 (bright 0, faint 0).

## 5. Load-bearing plates

- **last_detection**: series bi plate 2521, year 1946.23, mag 8.44, limiting mag 10.90, AFLAGS 1572864 (CASE_B_BLEND, UNCERTAIN_CATALOG_MAG).
  Cutout: center median 3337 vs border 3462 (contrast -125), peak near center 3573, centroid offset [17.83645781943759, 9.503206709422791] px.
- **first_deep_absence**: series ac plate 41466, year 1950.03, mag 9.12, limiting mag 14.80, AFLAGS 647501888 (CASE_B_BLEND, HIGH_BACKGROUND, LARGE_DRAD, LARGE_ISO_RMS, LARGE_LOCAL_SMOOTH_RMS, SUSPECTED_DEFECT, SXT_BLEND, TOO_BRIGHT, UNCERTAIN_CATALOG_MAG).
  Cutout: center median 5434 vs border 4876 (contrast 558), peak near center 6307, centroid offset [-7.29947858194247, -8.037434822742808] px.

## 6. Plate cutout references

- last_detection: session cutout cutouts/10556_bi02521m1s0.fits
- first_deep_absence: session cutout cutouts/11517_ac41466m1s0.fits

## 7. Comparison-star behavior

On the first deep-absence plate, comparison sources of similar APASS magnitude:

- N231222016218 (APASS stdmag nan): no detection row on the plate
- N231222016215 (APASS stdmag nan): no detection row on the plate
- N231222016296 (APASS stdmag nan): no detection row on the plate

## 8. Catalog cross-match

- Cross-match verdict: **KILLED** - APASS stdmag is within 1.0 mag of the early DASCH brightness: the star is at its early brightness in a modern catalog, so the plate-era absence is a plate-data artifact.
- APASS stdmag 7.70 vs M_early 8.16 (difference -0.46 mag).
- Nearest Gaia DR3 source: 1.1 arcsec, G 6.18, source_id 661297080936069632.
- VSX check: {"ok": false, "error": "<HTTPError 403: 'Forbidden'>"}
- Bright-end regime (stdmag < 9): True.

## 9. Look-elsewhere accounting

- The screen ran over 517 sources; 105 had strong early detections and were screenable for vanishing. This candidate is one of 1 vanished-class flags and 0 faded-class flags in the field.

