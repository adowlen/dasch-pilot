# Review of the 11 unresolved vanished-star candidates (Program C)

By Claude, 2026-12-23, for Alex and Davey. Proposed rulings, not final ones.

**Short version:** six of the eleven stars are visible on later plates, merged with a brighter neighbor. The other five have no usable sharp plate after they "vanish", so their absence can't be shown. None should go to critique as it stands.

![Six stars, before and after](vanished_stars_still_there.png)

## Libra 110 (APASS_J152100.8-153213), the strongest candidate

- A star of magnitude 9.12 sits 41 arcsec away.
- On the B camera the star was detected on 148 of 163 plates up to 1920 and 1 of 35 from 1920 to 1942. The change came long before the claimed 1946.65 to 1947.46 window.
- What changed was the plates. Typical exposures went from 10 to 45 minutes, and the neighbor's image went from about 23-30 to 64-70 pixels wide. The two stars are 28.6 pixels apart.
- Where the neighbor's image is under 35 pixels wide, the star is detected on 134 of 134 plates. Where it is over 50 pixels, 3 of 68.
- The two late detections, B 58487 (1934) and B 72149 (1946), are plates with small images (23 and 37 pixels).
- On B 72879 (1947.46), ruled "absent", the star is visible as a lobe touching the neighbor. Same on B 72601 and B 73463.

## All eleven

Sharp cameras here means a, b, i, ir, ma, mc, md, mf.

| Candidate | Proposed ruling | Why |
|---|---|---|
| lib 110 | Kill | Visible on 1947 and 1948 plates |
| eri 148 | Kill | Visible on 1950, 1951 and 1953 plates |
| lep 132 | Kill | Visible on 1949, 1950 and 1951 plates |
| lep 227 | Kill | Detected by the pipeline itself on MF 39423 (1951.0); visible on two "missed" plates |
| peg 373 | Kill | Visible on 1949 and 1979 plates |
| peg 377 | Kill | Visible on 1948, 1949 and 1955 plates |
| lep 067 | Close, absence not established | One later sharp plate (1951), badly smeared |
| hya 149 | Close, absence not established | Sharp plates end in 1949; those viewed are smeared or merged |
| hya 196 | Close, absence not established | Sharp plates end in 1939; both later ones are smeared |
| for 006 | Close, absence not established | No sharp plate after the claimed vanishing |
| for 032 | Close, absence not established | One sharp plate after it (1949.0), and the star is on it |

**Measured check** (`ring_test.csv`, made by `code/review_vanished_sharp_plates.py`): on each plate, light at the star's position was compared with points at the same distance around the neighbor, 60 to 300 degrees away. On 21 of 27 "missed" plates the star's position was the brightest. The other six are crowded, smeared or slightly misaligned plates, on lib 110, hya 149, lep 067 and peg 373.

## Why the cutout gate missed this (likely, not tested)

- The mirror test compares the star with "adjacent-angle samples" around the neighbor. When images merge, those samples contain the star's own light, so the excess goes to zero.
- The injection test added a synthetic star to a finished scan. Real merging on a photographic plate is not simple addition.

## Suggested changes

1. Flag any candidate with a brighter star within about 45 arcsec, not only within 15.
2. Judge a disappearance camera by camera, and only on plates where the neighbor's image is narrower than the separation.
3. Look at the last sharp plates by eye before calling a star absent.
4. Hold the queued critiques for these candidates.

## Plate dates

None of the 51 plates named in the vanished-star files is on the wrong-date list, and none is out of step with its neighbors by more than 10 days. Date errors do not explain these candidates. Two plates used elsewhere are affected: DNB 10 (archive 1964, likely 1962), in the 2026-12-21 field-screen report, and FA 12329 (possibly one day off), in the AX Per dossier.

## Limits

I viewed one to nine sharp plates per star, not all of them. I knew the candidates' status, so this was not blind. I did not rerun the gate code.
