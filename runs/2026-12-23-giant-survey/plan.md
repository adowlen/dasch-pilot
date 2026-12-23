# Do dusty red giants fade more often? Rules set before the run

Claude, 2026-12-23 14:36. Started on Claude's recommendation under Alex's standing approval (14:08).

**Why:** blind searches of ordinary stars won't find much at our size (Liu 2026 needed 218,695 stars for one event). Nearly every similar case is a red giant: Tang's three, KIC 4644922, L2 Puppis, and the Indus star, which has warm dust today. If dust causes these fades, dusty giants should fade more often than plain ones.

**Question:** what share of red giants fade by 0.5 mag or more for 2 months to 10 years, and is it higher for dusty giants?

## Two samples, fixed before any light curve is fetched

- **Everyone in both:** 2MASS J - K from 0.7 to 1.3, Gaia parallax putting the star at absolute K brighter than -3, more than 15 degrees from the Galactic plane, DASCH catalog magnitude 10 to 13, no star within 60 arcsec brighter than the star plus 2 mag, clean AllWISE flags, W4 signal at least 5.
- **Dusty:** K - W4 of 0.55 or more (the mark of substantial dust in McDonald & Zijlstra's work).
- **Plain:** K - W4 under 0.3, matched one to one to the dusty stars in DASCH magnitude (0.3), J - K (0.1), absolute K (0.75) and declination band (15 degrees).
- **Size:** up to 400 of each, picked at random with a fixed seed.
- **Left out of the count:** the Indus star, because it suggested the idea. It's run as a check only.

## Measurement

Blue plates only (C15), standard quality cuts, C14, wrong-date plates out. DASCH's own calibrated magnitudes, with each camera's zero point from at least 20 plates. Nights are counted, not plates. Also listed, but not counted: fades that show only when flagged detections are put back.

**A fade:** 60 days to 10 years, median at least 0.5 mag fainter than the star's usual level and at least 3 times its own night-to-night scatter, on at least 5 nights over at least 2 camera series, with normal brightness on both sides.

**Threshold:** set on brightenings of the same shape and on time-shuffled curves, so that at most 1 false event is expected over both samples together. Fixed before fades are looked at.

## Checks that must pass

- **Independent known cases:** Tang's three K giants, KIC 4644922 and YZ Cephei, run through the same code. At least 3 of the 5 must be found, or the method has failed.
- **Fake fades** of 0.5, 1 and 2 mag lasting 0.3, 1, 3 and 8 years in every star, for the catch rate in each sample.

## How it's judged

Two reviewers classify every event without being told which sample it came from. The rates are compared with Fisher's exact test, one-sided. **"Dusty giants fade more" needs p under 0.01.** Anything weaker is reported as not shown. Ordinary large pulsation (known Miras, or a period that explains the fade) is a separate class and not counted. Every event is listed with its plates and color terms.

**Cost:** about 2,500 public requests, 5 at a time. Nothing here is called a discovery.
