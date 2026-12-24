# Did APASS_J220044.7-542312 really fade in 1904 to 1909? An image-level check

2026-12-24. **Verdict: CONFIRMED AT THE IMAGE LEVEL, by the rule fixed before any image was downloaded.** The star's image was really fainter: about 1.5 to 1.9 magnitudes in 1905.4 to 1906.5. This says nothing about the cause, and it is not a discovery claim. The pass on the full 1904.4 to 1909.5 window is narrow in one camera and depends on aperture choice; the 1905 to 1906 part does not.

![Brightness against year](figure.png)

Top: the star. Bottom: 26 steady stars on the same plates, including one nearly as red. Each star is compared with its own median on plates from 1895 to 1904.4 and 1910 to 1935, for each camera. Camera AM is left out of the figure because it rarely reaches the star.

## The rule and the result

| Test, fixed in advance | Result |
|---|---|
| Fade at least 0.30 mag and at least 3 times its uncertainty, in two camera series separately | **Pass.** A: 1.85 +/- 0.46 (7 plates against 14). B: 0.58 +/- 0.18 (16 against 29) |
| No control star does the same | **Pass.** 0 of 26 pass in even one series. Largest: 0.07 in A, 0.12 in B |
| Red control under a third of the star's fade | **Pass.** -0.02 +/- 0.03, against 0.76 +/- 0.17 |
| No nearby star could cause it | **Pass.** See below |

**Series AM did not pass:** 0.29 +/- 0.21. Most of its plates are too shallow, so its value is held down by limits. Its detections do agree. The star was undetected on all 8 AM plates from 1905.3 to 1906.6, against 7 of 22 comparison plates (Fisher p = 0.001). The red control was undetected on 1 of the 8 and 5 of the 22.

## Shape

Magnitudes fainter than normal, cameras A and B:

| Years | Plates | Star, median (range) | Red control |
|---|---|---|---|
| 1902.0-1904.4 | 5 | 0.00 (-0.27 to 0.24) | 0.00 |
| 1904.4-1904.6 | 4 | 0.35 (0.21 to 0.52) | -0.02 |
| **1905.3-1906.6** | 9 | **1.85 (1.13 to 1.97)** | -0.02 |
| 1907.5-1907.7 | 5 | 0.63 (0.15 to 0.93) | -0.02 |
| 1908.5-1908.8 | 4 | 0.35 (0.27 to 0.55) | -0.01 |
| 1909.5 | 1 | 0.86, a weak detection | 0.09 |
| 1910.4-1914.7 | 4 | -0.10 (-0.30 to 0.06) | 0.05 |

- **Start:** slightly faint by mid-1904, deep by 1905.39. No usable A or B plates between, so the speed of the drop is unknown.
- **Depth in 1905.3-1906.6:** 1.93 +/- 0.17 in A (5 plates), 1.49 +/- 0.19 in B (4 plates).
- **End:** partly recovered by 1907.6 and normal by 1910.5. The recovery looks gradual, over about three years.
- **Other faint spells:** 0.4 to 0.7 mag on three plates in 1895 to 1896, and 1.2 mag on one plate in 1922. This star varies; 1905 to 1906 is its deepest spell here, not its only one.

## Color and neighbors

- **Color:** the star's color is 1.53. The red control (APASS_J215721.0-543032, magnitude 13.43, color 1.41) did not move. Among all controls, fade barely depends on color; extended to 1.53 it predicts -0.08 in A and -0.03 in B.
- **Neighbors within 60 arcsec:** magnitudes 15.2 (40 arcsec), 16.6 (43) and 18.9 (26). None reaches into the aperture's core, and added light would hide a fade, not make one.
- **By eye, after unblinding:** on A 7498 and A 7501 the star looks about as faint as the magnitude 15.2 neighbor. On ordinary plates it plainly outshines it, and the two magnitude 13.6 to 13.7 stars beside it.

## How firm is it?

Same data, other apertures. Only the first row counts for the rule; its aperture was chosen blind.

| Aperture | Full window, A | Full window, B | 1905.3-1906.6, A | 1905.3-1906.6, B |
|---|---|---|---|---|
| **1.0 x image width (main)** | 1.85 +/- 0.46 | 0.58 +/- 0.18 | 1.93 +/- 0.17 | 1.49 +/- 0.19 |
| 0.6 x image width | 2.05 +/- 0.71 | 0.52 +/- 0.17 | 2.14 +/- 0.14 | 1.43 +/- 0.20 |
| Fixed 8 pixels | 0.98 +/- 0.73 | 0.50 +/- 0.17 | 2 plates only | 1.42 +/- 0.18 |
| Re-centered on each star | 1.84 +/- 0.45 | 0.44 +/- 0.18 | 1.94 +/- 0.17 | 1.43 +/- 0.17 |

**Strongest argument against this verdict:** the full-window rule passes only with the main aperture. The other three each miss 3 times the uncertainty in at least one camera, and B passes by a hair (3.0 to 3.2 times, depending on the random seed). The reason is that the window mixes deep and nearly normal plates, which widens the uncertainty. The clear signal is the 1905.3 to 1906.6 part, at 7 to 16 times its uncertainty wherever there are enough plates. But that narrower window came from earlier work on the same star, and it rests on 9 plates, two of them from one night.

**Other limits**
- The analyst knew the earlier claims. The measuring code was blind, the analyst was not.
- The red control is slightly less red than the star (1.41 against 1.53) and was picked as calm using DASCH's own magnitudes over all years.
- These are the same plates as before. An independent measurement is not an independent observation.
- AM has 21 fade plates and 22 comparison plates, short of the planned two to one.

## Method

Two 20 arcmin cutouts per plate, one on the star and one on the red control 30 arcmin away, for 116 plates in series A, B and AM. All have solution number 0, a color term within 0.6 of zero, and no entry on the wrong-date list. Plates were chosen without asking whether the pipeline detected the star. Cutouts and stars got random codes, and the measuring code saw no dates, plate names or star names. Brightness was summed in an aperture and turned into magnitudes with a curve fitted to neighbors on the same plate (typically 23), never including the star being measured. One plate (A 3238, at the plate edge) was dropped because its curve scattered by 0.73 mag, over the 0.40 limit. The figure omits 10 control values where the star fell off the usable image or gave no light; the statistics keep them. DASCH's calibrated magnitudes of the star were not used. Signals under 3 times the noise count as limits, which understates a fade. Uncertainties are the larger of a bootstrap over plates and a scatter-based estimate.

**Change to the plan, made blind:** the aperture was picked from two sizes by the smaller error on all stars together. It was logged with file hashes before unblinding.

**Requests:** 242 of 250 (232 cutouts, 2 retries, 1 exposure list, 2 star catalogs, 5 refused catalog calls with too large a radius).

Data: `measurements.csv` (every star, every plate), `fades_main.csv` (fade per star and camera).
