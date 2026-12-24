# Version 3 of the fade search: a missing star counts as "at least this faint"

Written 2026-12-24, before version 3 was run on anything. Version 2 is unchanged and stands as failed. Anything not mentioned here is as in version 2 (stage2/README.md): camera zero points, 180 days to 25 years, at least 2 years where Gaia scatter is 0.08 or more, 5 nights before and after, brightest quarter, 3 times the scatter, periodic rule, pulsator mixes, blue-to-G ratio, matched-set test, 0.25 false events per sample.

**Data allowed for tuning:** finished stand-in stars (dimall/lc) and made-up curves. Not survey stars' real magnitudes, not CHK_ or NEW_ tables.

1. **Missing row.** No magnitude listed; the plate has no other row for the star with a magnitude; c14 and c15 hold; not a meteor camera; not a wrong date; the camera has 20 or more ok plates of the star; its limit, moved by the camera's shift, is at least 0.7 mag fainter than the star's normal level (median of ok detections after the camera correction). Its value is that limit. Camera shifts come from detections only.
2. **Nights.** A night with any ok detection is the median of its detections. A night with only missing rows is the median of their limits, a lower bound on how faint the star was.
3. **Same search** on all nights together. The answer is the deepest run that passes every rule, the two below included. (Version 2 checked the second camera afterward and gave up that stretch of time if it failed. That would lose deep fades here, because which stretch looks deepest depends on which camera reaches deepest.)
4. **Chance rule.** If more than half of a run's nights are detections fainter than normal by the depth asked for, missing nights aren't needed and this rule is skipped. Otherwise: for every camera and night with a deep enough plate, the star is either seen or missed. Outside the run this gives the star's missing rate for each camera, at least 2%. Inside, E misses are expected and K are seen. The chance of K or more is at most exp(-(K ln(K/E) - K + E)). The exponent must reach a level G.
5. **Second camera.** Without the most-used camera, the median of the other plates must be fainter than normal by at least half the depth. Missing plates agree with any depth. If the run needs its missing nights, at least 2 plates of other cameras must agree.
6. **G is set on real, unaltered stand-ins only:** the lowest level at which they give no more than about 1 false event per 1,600 stars, or as close as their number can show. Blind plates known from earlier work are NOT removed from the stand-ins, because no such list exists for most survey stars.
7. **Brightenings** use detections only, as in version 2. A missing star says nothing about brightening.
8. **Made-up curves.** Every plate, detected or missing, gets a made-up magnitude. Fainter than its limit: missing. Otherwise it can still be missed at the star's own rate for that camera, at random. Real missing rows of survey stars are therefore not used in place, since they could hold a real fade.
9. **Planted fades** of 0.7, 1, 2 and 3 mag lasting 0.5, 1, 3, 8 and 15 years are added to real stars. A point pushed past its plate's limit becomes a missing row; real missing rows stay.
10. **Color-term rerun.** If the depth rests on limits, the rerun must leave 5 nights and a depth of at least 0.5 mag, not a match within 0.2, because limits differ between plates.
11. **Checks** read v3/check_dates.csv (star, start, end, amp). Testable: at least 5 nights, detected or missing, on 2 cameras inside, and 5 on each side. Found: a fade overlapping any testable window passes. Survey magnitudes, `inject` included, stay off limits until the checks pass.

## Settings after tuning (2026-12-24 08:42), before the threshold run

- **Shallowest fade: 0.7 mag,** as already adopted for version 2 (README, 08:07). Item 10's 0.5 becomes 0.7 too. The two settings share one number in the code.
- **G = 10.** Real, unaltered stand-ins: 1,997 stars used to choose it, 639 other stars (southern, from other finished searches) used only afterward. Stars with a fade needing missing nights, first set / second set: G 3, 7 / 6; G 5, 4 / 4; G 7, 2 / 3; G 9, 0 / 2; G 10 to 20, 0 / 1. Raising G further removes nothing. All kinds of fade together at G = 10: 2 stars in 2,636, or 1 in 1,318, short of the 1 in 1,600 asked for. Two in 2,636 allows up to about 4.5 in 1,626 stars at 95% confidence.
- Five stand-ins that are also survey or check stars were removed from the lists.

## Changes after the hostile review and the second program (Dec 24, 09:08)

Made before the threshold was locked, before any test star's brightness was looked at, and before any survey star was searched. Numbers 12 to 18 continue the list above.

12. **Stars that are often missed anyway.** A run that needs its missing nights is refused if, outside the run, the star is missing on more than 10% of its deep-enough camera-nights (all cameras pooled), or if there are fewer than 20 such camera-nights. Why: real misses bunch in time, so the chance rule alone lets false fades through in such stars.
13. **Same-night contradiction.** If a plate rejected by our cuts (other than one on the wrong-date list) shows the star the same night less than 0.7 mag fainter than normal, all of that night's missing rows are dropped. Why: the second program's one false event was a star seen near normal on rejected plates during its "fade".
14. **When the chance rule applies.** Only to runs that include at least one night with nothing but missing rows, and in which no more than half the nights are detections fainter than normal by the depth asked for. Other runs are judged as in version 2.
15. **G stays 10,** and is not retuned. It is a cutoff set on real stars, not a probability.
16. **One try, enforced in code.** The lock records hashes of the fade code, the analysis code, the test dates and the test tables. The check refuses to run if any has changed or if a verdict already exists.
17. **Expected false events** will be reported as the simulated number plus the rate seen in unaltered stand-ins.
18. **Reporting.** Depths that rest on missing nights are given as "at least". Before the search, missing rates of dusty stars and their plain partners are published, as counts only. The check also reports, without scoring it, what the color-term rerun would have said.
