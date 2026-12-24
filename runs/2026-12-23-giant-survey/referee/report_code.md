# Second referee report: the fade search code

2026-12-24. No survey star or check star was looked at.

**Verdict: change four things before the threshold is locked.** The worst is the camera zero-point rule. It invents fades, which the stage 2 notes say it cannot do.

**How it was tested.** Made-up curves on the real plate dates, errors and limits of 640 stars of magnitude 10 to 13 from an earlier, finished search. The search code was run unchanged. Most rates rest on 80 to 200 curves, so they are good to about 3 to 5 points. All 640 stars are in one field near declination +15; the all-sky sample will differ. Stand-ins had no color-term cut.

## Must fix

### 1. The camera zero point invents fades

Each camera is shifted to the star's overall median. The cameras before 1954 and after 1968 are different ones, so any lasting change is cut into pieces and each piece is moved separately. None of the curves below holds a fade of 25 years or less.

| Made-up star (100 each) | Plan's rule | No shift | Shift capped at 0.2 | Shift from overlaps |
|---|---|---|---|---|
| Permanently 1 mag fainter from some year | **52%** | 0 | 0 | 0 |
| Permanently 1 mag brighter | **49%** | 0 | 0 | 0 |
| 1 mag brighter for 30 to 50 years | **56%** | 0 | 0 | 0 |
| 1 mag fainter for 30 to 50 years | **48%** | 9% | 8% | 9% |
| 1 mag brighter for 3 to 15 years | 4% | 0 | 0 | 0 |
| Drift, 2 mag brighter per century | 9% | 0 | 0 | 0 |
| Drift, 1 mag per century, either way | 0 to 1% | 0 | 0 | 0 |

In a separate run, a permanent step gives a false fade in 5% of stars at 0.5 mag, 21% at 0.75 and 33% at 1.0. The false fades are nearly as deep as the step (median 0.89 mag for 1.0), so raising the threshold does little.

It also hides real fades: catch for a 1 mag, 15-year fade is 89%, against 98 to 100% with the other rules. Where over 30% of the in-fade plates come from cameras used mostly during the fade, it is 82% against 97 to 100%.

**Effect on the survey:** if 1% of 2,000 giants changed level by 1 mag for good, about 7 to 10 false fades would result, against 0.25 allowed. The simulated pulsators have no lasting changes, so the threshold step cannot see this.

**Smallest fix:** measure each camera's shift only against other cameras' plates of the same star within 200 days (at least 5 such plates for a plate to count, at least 20 such plates for a camera). With too few, leave the camera unshifted. On real magnitudes of 300 finished stars this gave 0 fades and 0 brightenings. With 0.1 mag camera offsets added, and together with fix 2, it found 102 of 150 true fades against 103 for the plan's rule, and cut false events from 50 to 0 (step) and 81 to 0 (40-year brightening).

**Its weak point:** if cameras are off by 0.3 mag (1 sigma), it finds 58 of 65 true fades against 65 for the plan's rule, with 1 false fade in 80. In the stand-ins 98% of camera offsets are under 0.2. Survey giants are redder, so report their offsets, without looking at curves, before the lock.

### 2. One bad camera can make a fade

"At least 2 camera series" is met by a single plate from a second camera, even if that plate shows the star at normal brightness. Made-up test: one camera reads faint for 1 to 5 years and all others are normal.

| | False fades |
|---|---|
| Camera 0.6 mag faint | 13% |
| Camera 1.0 mag faint | 33 to 34% |
| 1.0 mag, after the fix | 1% |

**Smallest fix:** pool the plates inside the fade from every camera except the most used one. Their median must be fainter than normal by at least half the fade's depth. It keeps 88% of the true fades found (114 of 129). Requiring 2 full nights on each of 2 cameras is too strict: it keeps 72%. The catch rate must be measured with the rule on.

### 3. Long-secondary-period stars will break the threshold, and that is unequal between samples

Share of these simulated stars with a false fade (450 per row):

| Gaia scatter | over 0.5 mag | 0.9 | 1.1 | 1.3 | 1.5 |
|---|---|---|---|---|---|
| 0.03 to 0.08 | 1.8% | 0 | 0 | 0 | 0 |
| 0.08 to 0.15 | 13% | 4.7% | 2.4% | 0.9% | 0.2% |
| 0.15 to 0.25 | 20% | 17% | 12% | 5.3% | 3.3% |

- **Example:** 100 stars at 0.08 to 0.15, 30% of them long-secondary, threshold 0.9 mag: 1.4 false events. The threshold would have to be about 1.5 mag, and above that for larger scatter.
- **Unequal:** such stars are said to have a mid-infrared excess (first referee report), so the dusty sample should hold more of them at the same Gaia scatter. The same type mix is assumed for both. If the true share is 60% in dusty stars, their false events are twice the number stated.
- **The equal-spacing rule doesn't help:** it flagged 1% of these false events. Most such stars (114 of 155) show only one.
- **Most false events are short:** median 0.8 years. Counting only those of a year or more leaves 0.2%, 1.1% and 3.1% by row; 2 years or more leaves 0, 0.2% and 1.1%. (Only each star's deepest event was checked.)
- **5,000 curves per type is too few:** zero false fades in 5,000 still allows 0.96 false events in 1,600 stars, four times the allowance.

**Smallest fix:** (a) above Gaia scatter 0.08, count only fades of at least 2 years; (b) run at least 50,000 curves for the long-secondary type; (c) state false events with 30% long-secondary in plain stars and 60% in dusty ones, and set the threshold on the worse case.

### 4. Dusty stars with no match stay in the comparison

The matching itself works. But unmatched dusty stars stay in the dusty sample, and dusty stars with four matches count four times on the plain side. Made-up catalog with dusty stars 1.5 mag more luminous and four times more variable, and fades that depend only on luminosity or only on variability, never on dust:

| | Plain pool 3,000 | Plain pool 20,000 |
|---|---|---|
| Dusty stars with a match | 19% | 47% |
| False "dusty" ratio, all stars, fades follow luminosity | **3.1** | **2.4** |
| Same, fades follow variability | **2.9** | **2.2** |
| Matched stars only, weighted: luminosity / variability | 1.07 / 1.07 | 1.17 / 1.10 |

The plan's amplitude groups reduce the variability part but not the luminosity part. The 70% rule changes only the wording, not the number. The size depends on my made-up catalog; the direction does not.

**Smallest fix:** make the dusty-against-plain test on dusty stars with at least one match, comparing within matched sets. Use all 400 only for the dusty rate.

## Should fix (one line each)

- **The equal-spacing rule throws out stars that fade often.** Randomly timed fades are called periodic 5% of the time with 3 fades, 17% with 4, 37% with 5, 58% with 6 and 87% with 8. R Coronae Borealis stars would be lost. Require all spells to fit one spacing, and list set-aside stars.
- **2 mag fades are missed near the limit.** Catch by magnitude, 10-11 / 11-12 / 12-12.5 / 12.5-13: 81, 64, 56, 44% at 2 mag; 75, 72, 67, 65% at 1 mag. Sum catch rates star by star, and list runs of deep plates where the star should appear and doesn't.
- **K and W4 were taken years apart.** With no dust at all, 0.06% of stars with K scatter 0.1 mag are labeled dusty, 2.6% at 0.2 and 9% at 0.3. Large-amplitude stars leak into the dusty sample. Report dusty rates with and without Gaia scatter over 0.15.
- **Bright stars with poor K** (error 0.25) can be neither dusty (at K - W4 = 0.9) nor plain. State a K limit.

## Nice to have

- **The 1950s-60s gap:** catch for a 1 mag, 3-year fade is 80% for starts in 1905-45, 43% in 1951-55 and 3% in 1955-65. Give the rate per star-year watched. When a fade ends at the gap, the next night is about 3 years later, so report its end as a range.
- **Night boundary:** nights change at noon UT, which is the middle of the night for one southern camera (dsb). That adds 2.6% extra nights there. Shift the boundary for that camera.
- **Catch by variability:** 65, 72, 56 and 24% at Gaia scatter 0.02, 0.05, 0.10 and 0.15 (1 mag, 5 years). Keep the plan's catch rates by amplitude group; an average would mislead.

## Held up

- **Ordinary DASCH noise.** Real magnitudes of 640 finished stars: 0 false fades and 2 brightenings (0.55 and 0.60 mag). Zero in 640 still allows up to 0.5% of stars.
- **Errors shared by a camera for a year.** Excess measured in real stars is about 0.015 mag. Even 0.2 mag gave 0 false fades in 150 quiet stars and 1 in 150 semiregular ones.
- **Random fixed camera offsets.** 0 false fades in 80 at both 0.15 and 0.3 mag under the plan's rule.
- **Plate limits don't distort depth.** A 1 mag fade measures 0.95 to 0.99, a 2 mag one 1.94 to 1.98. The limit loses fades; it doesn't invent them.
- **Fade shape.** The brightest-quarter and 5-nights rules cope with gradual fades: 63 to 75% catch at 1 mag for four shapes, box 75%.
- **The last-digit 7 rule.** 9.99% of made-up positions, with no trend in declination.
- **Night value as the median of cameras.** No separate failure found, but it was not tested alone.
