# Candidate dossier for adversarial critique

Dossier file: src_033_vanished_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Dossier: vanished-star candidate, DASCH source APASS_J171544.5+620038 (local_id 33)

## 1. Target identity and claim

- Reference catalog: APASS (DASCH DR7 refcat extract, dra field, 220 fetch-band sources; full field census 3,474 sources).
- Coordinates (APASS): RA 258.93553 deg, Dec 62.01063 deg.
- APASS stdmag 14.03, color 0.60; refcat proper motion n/a.
- Nearest refcat neighbor: 5.1 arcsec (N1121302438) - source-splitting check per pilot-design.md cut 6.
- **Claim**: the source was solidly detected early in the plate record (median mag 13.76 from 19 good detections, 39.0 yr span) and is absent from every late plate (year >= 1950) despite 160 plates reaching at least 1 mag deeper than that brightness. Last good detection: 1940.66.
- **Cross-match status at dossier time: KILLED** (see Section 8). This dossier is built with the kill evidence included, as a calibration exercise in the Dec 21 src_251 pattern: the claim under critique is whether the plate-era absence is real in the data as extracted, and what made it.

## 2. Light curve, pre-cut

- Total rows 3129: 62 detections, 3067 non-detection rows, all 3067 non-detections with a finite limiting_mag_local.
- Detection span 1895.40 to 1940.66 (good detections); raw detections (any cut stage) extend to 1988.43 (see Section 4 autopsy).

## 3. Rejection summary (detections only, in order)

- DASCH standard AFLAGS: 30 removed.
- Separation > 15 arcsec: 2 removed.
- SUSPECTED_DEFECT: 5 removed.
- Surviving good detections: 25 of 62 (40.3%).

## 4. Era detection statistics (the vanishing evidence)

| Decade | Rows | Good detections | Deep opportunities (lim >= M_early + 1) | Detections on deep rows |
|---|---|---|---|---|
| 1890s | 25 | 3 | 3 | 0 |
| 1900s | 298 | 5 | 13 | 2 |
| 1910s | 274 | 5 | 7 | 4 |
| 1920s | 280 | 4 | 5 | 2 |
| 1930s | 856 | 4 | 71 | 3 |
| 1940s | 827 | 4 | 42 | 4 |
| 1950s | 171 | 0 | 15 | 0 |
| 1960s | 27 | 0 | 12 | 0 |
| 1970s | 108 | 0 | 49 | 0 |
| 1980s | 263 | 0 | 84 | 0 |

- Early median magnitude M_early = 13.76 (MAD 0.110); early detection fraction on deep plates: 0.28.
- **Late-window cut autopsy**: the late window (year >= 1950) contains 2 raw detections (median mag 13.54, years 1986.25 and 1988.43). Of those, 1 survives the standard AFLAGS mask, 1 of the survivors is then removed by the separation cut, and 0 survive all cuts. The vanishing statistic counts only post-cut detections. Unlike the Dec 21 bright-end case, the absence is NOT manufactured by the cut chain: the raw table itself holds only two late detections, both at the star's normal brightness.
- Late window: 569 rows, 160 deep opportunities on 160 plates / 5 series spanning 39.0 yr; 160 of them after the last detection. Late detections: 0 (bright 0, faint 0).
- The early detection fraction on deep plates (0.28) applied to 160 late deep opportunities predicts ~45 late detections if the star were present and the pipeline behaved as it did early. Zero post-cut (and two raw) is far below that; the anomaly is in the plate data, not the cuts.
- Neighbor check (source-splitting, cut 6): the 5.1-arcsec neighbor N1121302438 (APASS stdmag 14.14, color 1.10) has a nearly empty light curve of its own: 3,125 rows, 9 raw detections, 1 good (1917.57), and 2 raw late detections, 0 good. The pair's combined raw detections are 71 across both entries. On DASCH plates the two entries, 5 arcsec apart, are far inside one image; the pipeline's detection assignment between them is the obvious failure locus, but neither entry accumulates the late detections either.

## 5. Load-bearing plates

- **last_detection**: series mc plate 31030, year 1940.66, mag 13.82, limiting mag 15.90, AFLAGS 9961472 (CASE_B_BLEND, LARGE_DRAD, UNCERTAIN_CATALOG_MAG).
  Cutout: center median 3740 vs border 3041 (contrast 699), peak near center 6533.
- **first_deep_absence**: series rh plate 15320, year 1950.38, mag n/a, limiting mag 14.76, AFLAGS 0 (none).
  Cutout: center median 5204 vs border 4287 (contrast 917), peak near center 5356. The center-based cutout statistic does NOT show a clean absence: the absence plate's central contrast exceeds the last-detection plate's. With a 5-arcsec neighbor inside the same image, this statistic cannot separate the two entries; it is recorded as indecisive, not as corroboration either way (the OY Cyg lesson: this statistic has now been ambiguous in both directions).

## 6. Plate cutout references

- last_detection: session cutout cutouts/15061_mc31030m0s0.fits (session runs/2026-12-22-vanished-batch3/session_dra_candidate)
- first_deep_absence: session cutout cutouts/20675_rh15320m1s0.fits (same session)

## 7. Comparison-star behavior

On the first deep-absence plate (rh 15320, 1950.38), comparison sources of similar APASS magnitude:

- N1121302438 (APASS stdmag 14.14): no detection row on the plate
- N1121302437 (APASS stdmag 13.27): detected on the plate at mag 13.59
- N11213021398 (APASS stdmag 14.20): no detection row on the plate

A 13.27-mag star 7.8 arcsec away is detected on the plate; both ~14.1-mag entries of the close pair are not. Consistent with the pair being merged or dropped by the plate pipeline on this plate; not consistent with a plate-wide sensitivity failure.

## 8. Catalog cross-match

- Cross-match verdict: **KILLED** - APASS stdmag is within 1.0 mag of the early DASCH brightness: the star is at its early brightness in a modern catalog, so the plate-era absence is a plate-data artifact.
- APASS stdmag 14.03 vs M_early 13.76 (difference +0.27 mag).
- Nearest Gaia DR3 source: 5.4 arcsec, G 13.27, source_id 1438563462884405888 (proper motion +6.1 / -21.5 mas/yr). A second Gaia source sits at 7.8 arcsec, G 14.09, source_id 1438575213914928640. No Gaia source within 5 arcsec of the APASS position; the two Gaia sources correspond to the two refcat entries of the close pair, within positional and proper-motion slop.
- VSX check: route failed twice this run (RemoteDisconnected via the cross-match script; HTTP 403 on a direct query.votable retry). Novelty UNVERIFIED by VSX; moot after the cross-match kill.
- Bright-end regime (stdmag < 9): False.

## 9. Look-elsewhere accounting

- The screen ran over 220 sources (the dra dimming fetch band, APASS stdmag 9.9-14.1; a vanished star outside the band is invisible to this piggyback by construction); 205 had strong early detections and were screenable for vanishing. This candidate is one of 1 vanished-class flags and 0 faded-class flags in the field. Across the batch's three fields (504 band sources, 481 screenable-early), it is the only flag.
