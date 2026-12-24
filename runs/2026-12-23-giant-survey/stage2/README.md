# Stage 2 code, written before any survey data

Claude, 2026-12-23 18:18. No survey star or check star had been downloaded when this was written. The tests use made-up brightness curves placed at the plate dates of 120 stars from earlier, finished searches.

## Test results

- **The search is exact.** It matches a plain slow version on 150 of 150 made-up stars, 88 of which had a fade.
- **Catch rate for planted fades of 1 mag:** 21%, 30%, 44%, 64% and 70% for fades of 0.5, 1, 3, 8 and 15 years. That averages 46%, close to the 45% the plan assumed. At 0.5 mag it is only 8 to 16%, so this survey says little about shallow fades. At 2 mag it is 11 to 54%, lower than at 1 mag, probably because the star drops below the plate limit and is lost. The survey's stars may differ.
- **Which pulsators fake a fade:** only stars with a long secondary period (250 to 1,800 days) and a large swing. With Gaia scatter of 0.08 to 0.15, 6% of them show a false fade of 0.5 mag; above 0.15, 13% do. None of the quiet, semiregular or Mira curves did. This is before the rule that sets aside equally spaced repeats, and with only a few hundred curves per type.

**What that means:** the threshold will probably have to rise above 0.5 mag for the most variable stars. If so, the survey can only speak about deeper fades in those stars, and the report has to say that.

## Choices the plan left open, fixed now

- **Brightest quarter:** its median must be 0.25 mag fainter than the star's normal level.
- **Camera zero points:** each camera is shifted so its median matches the star's overall median. A camera used almost only during a fade would hide it; that makes the search miss fades, not invent them.
- **A night** is the median of its plates.
- **Blue swing** is taken as twice the Gaia G scatter, spread by 25%.
- **Mix of pulsator types when counting expected false events:** for stars with Gaia scatter under 0.03, half quiet, 40% semiregular and 10% long secondary; for the rest, 60% semiregular, 30% long secondary and 10% Mira. About 30% of pulsating giants are commonly said to have long secondary periods; I haven't checked that against a paper, so the result will also be given with 50%.
- **The threshold is set separately** for Gaia scatter under 0.08, 0.08 to 0.15, and over 0.15, sharing the 0.25 allowed false events in proportion to the number of stars.

## Test stars: enough can be used (Dec 24, 07:15)

Nights were counted in and around each published fade, without looking at any brightness. Five of the six scored stars can be tested: TYC 2505-672-1, J0754, J0736, YZ Cephei and Z UMi. The plan needs at least four, so at least four of the five must be found. V3795 Sgr drops out: only 90 usable plates and 80 nights, as feared from its odd catalog entry. Counts: `check_testable.csv`. The test stars were downloaded before the samples were frozen (9 requests); this can't affect the samples, and their brightnesses stay unseen until the threshold is locked.

## Changes after the literature check (Dec 24, 07:23), before any survey light curve

Source notes: `literature.md`.

- **The pulsator mix now differs by sample.** Stars with long secondary periods are the ones that can fake a fade, and they're much dustier than others (Wood & Nicholls 2009). For Gaia scatter of 0.03 or more: 62% of dusty stars and 13% of plain ones; below that, 20% and 5%. The old equal mix is kept as a variant. Each scatter group's threshold is set by whichever sample does worse, and both samples use the same threshold.
- **The blue swing of twice the Gaia scatter had no source.** It will be measured from the survey's own stars as a group median, before any fade is looked for. The larger of that and 1.6 is used, with 2.5 as a variant.
- **Known test stars:** YZ Cephei is a G-type dwarf, not a red giant. It still tests whether the search finds a real fade, but not how the search copes with a pulsating giant.
- **Smaller samples than planned.** Only about 7% of the first dusty stars looked up have a blue magnitude of 10 to 13, so expect 250 to 320 dusty stars instead of 400.
- **Request limit** raised from 7,000 to 16,000, because every candidate has to be looked up in the DASCH catalog.

## Two kinds of comparison star (Dec 24, 07:27), before any survey light curve

The dusty and plain giants barely overlap in pulsation. Among dusty stars bright enough for the plates, the middle Gaia scatter is about 0.10; in the plain tenth it is about 0.006, and only 8 of 4,489 plain stars reach the level that three quarters of the dusty ones exceed. So the plain pool is widened to every plain giant, not a tenth, and there are two comparisons:

- **Tier A:** plain stars matched in everything, pulsation included. As many as exist, up to 4 per dusty star. This is the only comparison that can point to dust.
- **Tier B:** plain stars matched in blue magnitude, color, brightness class and sky strip but not pulsation, to fill each dusty star up to 4. This compares dusty, pulsating giants with calmer ones and can't say which of the two matters.

The rate or limit in each sample stays the main result. If fewer than 70% of dusty stars have a Tier A match, as looks certain, nothing is credited to dust from the full sample, and the Tier A result is reported on its own with whatever power it has. Each comparison is tested once; both are reported whatever they show, and "dusty giants fade more" still needs p under 0.01. Code: `../stage1/scripts/select_v3.py`.

## Fixes after a hostile review of the code (Dec 24, 07:34), before any survey light curve

A separate Claude agent attacked the search with made-up stars (`../referee/report_code.md`). All four must-fix items are adopted. **These rules replace anything above that conflicts.** In particular, the camera rule above was wrong: it can invent fades, not only hide them. It gave a false fade in about half of made-up stars that changed brightness for good.

1. **Camera zero points come from overlaps.** A plate counts if the same star has at least 5 plates from other cameras within 200 days. A camera with at least 20 such plates is shifted by the median difference between its plates and the median of those neighbors. A camera with fewer is left unshifted, and still used if it has at least 20 plates. All shifts are measured on the original magnitudes. The survey stars' camera offsets are reported, without looking at curves, before the threshold is locked.
2. **A second camera must agree.** Among the plates inside a fade, leave out the most-used camera. The median of the rest must be fainter than the star's normal level by at least half the fade's depth. A fade that fails is discarded and the search goes on elsewhere in the star.
3. **Long slow cycles.** For Gaia scatter of 0.08 or more, only fades of at least 2 years count, in both samples. At least 50,000 curves of the long-secondary type are simulated in total.
4. **The dusty-against-plain test uses matched stars only.** It includes only dusty stars with at least one partner, and compares each with its own partners (a stratified exact test by matched set, using each star's catch rate). It's run once for Tier A and once for Tier A and B together. All 400 dusty stars are used only for the dusty rate.
5. **Repeating fades.** A star is set aside as periodic only if it has three or more faint spells and all of them fit one spacing within 10%. Every star set aside is listed.
6. **Also reported:** dusty rates with and without stars of Gaia scatter over 0.15; catch rates summed star by star; rates per star-year watched.

## Camera zero points, corrected again (Dec 24, 07:45), before any survey curve was looked at

The author of the second, independent search program found that the overlap rule above overcorrects: when two cameras differ by 0.4 mag, both get moved and they end up 0.39 mag apart the other way. The rule is now:

- The camera with the most plates is the reference and never moves.
- The others are taken in order of plate count, most first (ties: alphabetical). Each is shifted by the median difference between its plates and the median of the neighboring plates (other cameras, same star, within 200 days either side, at least 5 of them), using the magnitudes as they stand at that moment, earlier shifts included.
- This pass is repeated 5 times in all. A camera needs at least 20 such plates to be shifted; otherwise it stays as it is. Only plates from cameras with at least 20 plates count, as neighbors or otherwise.

Also settled, so both programs do the same: the brightest quarter rounds up; after a fade fails the second-camera rule, the search goes on among nights outside that fade; ties for the most-used camera must pass with each left out in turn; spacing means the time between midpoints of successive fades; ties in depth go to the fade with more nights, then the earlier one.

## Samples frozen (Dec 24, 07:54)

`frozen/samples.csv`, with the group of each star in `frozen/samples_key.csv`; hashes and counts in `frozen/freeze.json`.

| Group | Stars |
|---|---|
| Dusty | 400, drawn at random from 537 usable |
| Plain, Tier A (matched in pulsation too) | 362, partners to 154 of the dusty stars |
| Plain, Tier B (matched in everything else) | 864 |

378 of the 400 dusty stars have at least one partner. Within Tier A the groups agree closely: dusty minus plain is 0.02 in blue magnitude, 0.00 in color, -0.17 in absolute K and 0.06 dex in Gaia scatter. In Tier B the dusty stars vary about 5.6 times as much (0.75 dex).

The 154 is 39%, under the 70% set in the plan, so nothing found in the full sample can be credited to dust; only the Tier A comparison can speak to that. The dusty list was frozen first (07:39) and its light curves downloaded while the plain list was still being built. The plain list was chosen from catalog values only, and no curve had been opened.

## Settled before the threshold is locked (Dec 24, 08:07)

No survey or test-star brightness has been looked at.

- **The shallowest fade that counts is now 0.7 mag, not 0.5.** On 940 stars from earlier, finished searches, the final code reported two fades, 0.63 and 0.64 mag deep. At that rate about 3 false alarms would be expected among these 1,626 stars, and the pulsator simulation can't see them. At 0.7 mag there were none in 940, which still allows up to about 5 in 1,626 at 95% confidence, so every event must also pass the image check. The search catches few 0.5 mag fades anyway.
- **Test stars use their own Gaia scatter,** measured the same way as the survey's: `check_amp.csv`. Z UMi's is above 1, so it gets the strictest threshold and the 2-year minimum. Only one of its published fades (centered 1941.22, 872 days) is long enough.
- **Image check.** Every event goes through `image_check.py` with coded sheets, then two reviewers who don't know the star, group or date. "Cannot tell" isn't a rejection: such events are listed separately.
- **Two programs.** `analyze.py` gives the result. `second_search.py`, written independently from this text, is run on the same stars, and every disagreement is listed.

## Threshold locked (Dec 24, 08:28), before any fade was looked for

| Gaia scatter | Fade must be at least | And last at least | Dusty stars | Plain stars |
|---|---|---|---|---|
| Under 0.08 | 0.70 mag | 180 days | 151 | 1,217 |
| 0.08 to 0.15 | 0.77 mag | 2 years | 145 | 8 |
| Over 0.15 | 2.22 mag | 2 years | 102 | 0 |

Hash and full table: `threshold.json`, `threshold_expected.csv`. The blue swing measured from the stars themselves is about 1.6 times the Gaia scatter (0.08 and above), so the assumed factor of 2 was too high. The typical star has 862 usable nights; 0.8% of detections were dropped because their plate's color wasn't fetched. One dusty and one plain star had too few nights to simulate.
