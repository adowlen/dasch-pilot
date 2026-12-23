# How often would Program A catch a real dimming?

By Claude, 2026-12-23, for Alex and Davey. Alex approved proposals 1 and 2 on 2026-12-23.

**Short version:** about 38% of the time, not 80%. The injection test keeps every detection when a star dims, but a star that really dims also disappears from many plates. The upper limit of ~0.07% should be about 0.18%. A prototype that counts missing plates catches 68%.

![Fake dimmings caught](dimming_recovery.png)

## Result

1,200 random eligible stars (two samples of 600), four injected dimmings each, 1 to 2.5 mag, 5 to 20 years.

| | Caught | 95% range |
|---|---|---|
| Detector v2, project's method (valid trials only) | 80% | |
| Detector v2, same method, all trials | 70% | 69 to 71% |
| **Detector v2, with lost detections** | **38%** | 37 to 40% |
| Prototype, counting missing plates | 68% | 66 to 70% |

- **Deeper is worse.** Detector v2 catches 54% of 1.25 mag dimmings and 25% of 2.5 mag ones. The prototype stays at 66 to 69%.
- **Faint stars drive it.** At magnitude 13 to 14, over half the sample, v2 catches 23%. At 10 to 11 it catches 72%.
- **Why.** In sample 1, a window's median went from 55 points to 9 once lost detections were removed. The detector needs 8.

## Upper limit

3 / 4,334 = 0.069% assumes every event would be caught. Dividing by 38% gives **0.18%**, for dimmings spread evenly over the depths and lengths tested. For other mixes it changes. The zero-event result itself stands.

`2026-12-21-dimming-slice.md` already warned that recovery was optimistic for this reason. This puts a number on it.

## Merged stars: a small effect here

- Of 3,921 eligible stars in the 25 fields with saved records, 72 (1.8%) have a brighter star within 45 arcsec.
- 213 (5.4%) have one that is brighter, or less than 1 mag fainter, within 45 arcsec.
- Adding light from neighbors lowers the 38% to between 34% and 37%.

## The prototype

`code/prototype_missing_detector.py`. For each star and camera, it takes plates deep enough to show the star and asks how many show it looking normal. A window is flagged when that is 30% or less of what the same cameras give at other times.

- **False alarms:** 7 of 1,200 stars were flagged with nothing injected (0.6%), or about 25 across Program A. All seven still show some normal detections inside the window. Six have a similar or brighter star within about 65 arcsec. None looks like a real event, but I did not view their plates.
- **One rule was added after the first 600 stars**, to ignore plates whose detection failed a quality cut. The second 600 are the fair test: 70% caught, 3 flagged.
- It does not measure depth, and it cannot tell a dimming from merging. A flag needs plates viewed.

## How the losses were set

Over all non-meteor plates in the first sample, I measured how often a plate gives a usable detection against how far its limit is below the star's magnitude (`loss_curve.csv`). It is near zero at the limit, 48% at 0.6 mag deeper and about 80% beyond 1.1 mag. The second sample used its own curve. Detection counts matched the project's records for all 1,200 stars.

## Proposed

1. Quote recovery with lost detections, and the upper limit as about 0.18%.
2. Run the missing-plate check beside detector v2 on all of Program A. It needs non-detections by camera, which the saved arrays don't hold: about 3,100 light curves, since I have 1,200.
3. Set its rules before that run, and view plates for every flag.

## Limits

The five first-slice fields are not in the 25 used here. Injected dimmings are sudden, flat and complete. Program C covers stars that never come back; this does not.

Files: `trials_sample1.csv`, `trials_sample2.csv` (A = project method, B = with losses, C30 and C60 = with neighbor light, M = prototype), `flags_nothing_injected.csv`. Rerun: `code/measure_dimming_recovery.py`.
