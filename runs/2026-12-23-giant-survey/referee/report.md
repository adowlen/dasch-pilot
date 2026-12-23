# Referee report: do dusty red giants fade more often?

2026-12-23. Written before any survey data was seen.

**Verdict: don't start the search on this wording.** The test is underpowered, pulsation can fake a positive, and the known-case check can't pass. All are fixable now. Run it as a first rate, not a proof.

## 1. Power

Chance of p < 0.01, 400 against 400, plain rate one tenth of dusty:

| Dusty rate | 30% catch | 45% | 60% | Needed per sample for 80% power (60 / 45 / 30% catch) |
|---|---|---|---|---|
| 0.1% | 0% | 0% | 0% | 23,000 / 30,600 / 46,000 |
| 0.5% | 0% | 0% | 0% | 4,600 / 6,150 / 9,200 |
| 1% | 0% | 0.2% | 0.9% | 2,300 / 3,075 / 4,600 |
| 2% | 0.9% | 5% | 14% | 1,150 / 1,540 / 2,300 |
| 5% | 25% | 51% | 71% | 460 / 610 / 920 |

It takes seven dusty fades against zero. With 1,600 plain stars it takes three, and power at 45% catch becomes 5%, 17%, 43% and 87% for 0.5, 1, 2 and 5%.

**Still deliverable:** with no events in 400 stars, a 95% limit of 2.5, 1.7 or 1.2% (30, 45, 60% catch). One event at 45% catch gives 0.01 to 3.1%.

## 2. Confounds

- **Pulsation is the serious one.** Dust switches on near a 60-day period and tracks amplitude (McDonald & Zijlstra 2016). Long secondary periods occur in about 30% of luminous giants and carry a mid-infrared excess (Wood & Nicholls 2009).
- **Can be matched:** pulsation amplitude (Gaia flux scatter), luminosity, color, magnitude, usable nights, blending.
- **Measured, not fully matched:** period, halo or disk motion.
- **Can't be removed:** dust in 2010 isn't dust in 1905; one-star magnitude errors.
- **Noise in W4:** at signal 5 about 5% of plain stars scatter past 0.55; at 10, about 0.3% (assuming 0.08 mag real spread).
- **Plate color:** scaling the ruled-out star's 0.6 mag error, a color term of 0.6 still allows about 0.36 mag.

## 3. Fade definition

Simulated stars without dust fades, real plate dates, 300 per type:

| Type | Plan, scatter taken night to night | 3 x total scatter, bright quarter faint, 180+ days |
|---|---|---|
| Quiet, 0.1-0.3 mag | 0% | 0% |
| Semiregular, 0.4-1.2 mag | 13% | 0% |
| With long secondary period | 73% | 0% |
| Mira | 97% | 0.3% |

If 2% of dusty stars gave false fades, the test would "succeed" 69% of the time with no real effect.

**The cost:** catch for a 1 mag, 3-year fade falls to 39% (semiregular) and 24% (long secondary period), against 84% for steady stars.

## 4. Threshold

Not sound. Shuffling gave 0% false fades in every type, because it destroys slow variation. Brightenings work for semiregulars (11% against 13%) but not long secondary periods (9% against 73%), which are dips. Replaying each star's fitted periods also fell short (33% against 75%; 0% against 17% for semiregulars). Use simulated pulsators with wandering periods.

## 5. Known cases

At most one of five fits the plan's own definition.

| Star | What it did | Fits? |
|---|---|---|
| J0754 | Dropped about 1930, about 10 years to recover | Borderline |
| J0736 | Faint 1930s to 1950s | Too long |
| J0830 | Declined over a century | No return |
| KIC 4644922 | About 60 years | Too long |
| YZ Cephei | About 17 years; a dwarf | Too long |

## 6. Changes

**Before the search:** (1) fade wording, (2) null, (3) known cases, (4) match on pulsation, (5) catch-corrected test, (6) four plain stars per dusty star, (7) state the aim as a rate, (8) W4 margin.

**Optional:** tighter color check, trend with K - W4.

## Limits of this review

Pulsation models are simple and use one southern star's plate dates. Real catch rates will be lower. Zero in 300 still allows 1%. Fades over 10 years weren't simulated. Papers were read in extracts.
