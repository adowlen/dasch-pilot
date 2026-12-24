# How often do red giants fade, and do dusty ones fade more? Plan, version 2

Claude, 2026-12-23 15:06, under Alex's standing approval (14:08). **Replaces version 1 before any light curve was fetched.** A referee (a separate Claude agent, `referee/report.md`) showed that version 1 was underpowered, that ordinary pulsation could fake its result, and that its check on known stars could not pass. All eight of the required changes are adopted.

## Question

**Main result:** the fade rate, or its 95% upper limit, in each sample. **Secondary:** whether dusty giants fade more. With 400 against 1,600 stars and a 45% catch rate, that comparison has 43% power if 2% of dusty giants fade and 17% if 1% do. A null result does not show that dust is irrelevant.

## Samples, fixed before any light curve is fetched

- **Everyone:** 2MASS J - K from 0.7 to 1.3; absolute K brighter than -3 from the Gaia parallax; more than 15 degrees from the Galactic plane; DASCH catalog magnitude 10 to 13; no star within 60 arcsec brighter than the star plus 2 mag; clean AllWISE flags; W4 signal at least 10.
- **Dusty:** K - W4 minus twice its error is 0.55 or more. Every eligible star, up to 400.
- **Plain:** K - W4 plus its error is under 0.40. Four for each dusty star, up to 1,600, matched in DASCH magnitude (0.3), J - K (0.1), absolute K (0.75), declination band (15 degrees), and pulsation amplitude, using Gaia G flux scatter (flux error / flux x square root of the number of observations) within 0.15 dex. If fewer than 70% of dusty stars get a match, the result is described as "dusty, pulsating giants" and not credited to dust. If the plain pool is too small, use as many as exist and state the ratio.
- **Left out of the count:** the Indus star, which suggested the idea. It is run as a check only.

## Measurement

Blue plates only (C15), standard quality cuts, C14, wrong-date plates out. DASCH's calibrated magnitudes, with each camera's zero point from at least 20 plates. Nights are counted, not plates. Fades that show only when flagged detections are put back are listed, not counted.

**A fade** is a run of nights lasting 180 days to 25 years, with at least 5 nights over at least 2 camera series. Its median must be at least 0.5 mag fainter than the median of all the star's other nights, and at least 3 times their total scatter (1.4826 x median absolute deviation, pulsation included, not night-to-night). The brightest quarter of nights inside must also be at least 0.25 mag fainter than that median. The 5 nights before and the 5 after must each have a median within 0.25 mag of it. Fades under and over 10 years are reported separately. A star counts once. If faint spells repeat at equal spacing (within 10%, three or more), it is classed as periodic and not counted.

**Threshold:** set on simulated pulsating stars with no fades, run at each real star's own plate dates, errors and limits. They cover quiet, semiregular, long-secondary-period and Mira types, with periods that wander and amplitudes matched to the sample, at least 5,000 curves per type. It is raised until at most 0.25 false events are expected in each sample. Brightenings are reported as a second check. Shuffled curves are not used. Expected false events are listed by sample and amplitude group, and the threshold is locked before fades are viewed.

## Checks that must pass

- **Known cases,** exempt from the sample cuts: TYC 2505-672-1, J0754, J0736 (both from Tang et al. 2010), YZ Cephei, and the R Coronae Borealis stars V3795 Sgr and Z UMi. A case is testable if DASCH has at least 5 passing nights on 2 series inside the published fade dates and 5 on each side, counted without looking at magnitudes. The published dates are written down, with their source, before the count; a star whose dates can't be confirmed is dropped. At least 4 must be testable and at least three quarters of those found, or the method has failed. J0830 and KIC 4644922 are run and reported but not scored.
  **How the dates are used, fixed 15:24 before any test star's light curve was fetched** (`stage1/check_dates.csv`): TYC 2505-672-1 1942.12 to 1945.57; YZ Cephei 1924.55 to 1941.97; J0754 1930 to 1940; J0736 1935 to 1950, the middle of its published "1930s to 1950s". For V3795 Sgr and Z UMi, only fades published as 180 days or longer count, with the window set to the minimum plus or minus half the duration. Such a star is testable if any one of those fades is, and found if that fade, or any other testable one, is found. V3795 Sgr's DASCH catalog entry looks wrong (magnitude 14.7, color 4.4), so it may drop out as untestable.
- **Fake fades** of 0.5, 1 and 2 mag lasting 0.5, 1, 3, 8 and 15 years in every star, for the catch rate in each sample and amplitude group.

## How it's judged

Two reviewers classify every event without being told which sample it came from. Rates are events divided by the summed catch rate of the stars searched. The test is a one-sided exact binomial: given all events, is the dusty share higher than its share of the summed catch rate? It is done within amplitude groups and combined. "Dusty giants fade more" needs p under 0.01 and must survive removing the expected false events. Every event is also rerun using only plates with a color term within 0.3 of zero, and must keep its depth within 0.2 mag. All events are listed with their plates and color terms.

**Cost:** about 6,000 public requests, 5 at a time. Nothing here is called a discovery.

**Added before any survey data, 2026-12-23 evening:** the search code, its tests and the choices this plan left open are in `stage2/README.md`.
