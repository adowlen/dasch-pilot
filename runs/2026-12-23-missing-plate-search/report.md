# Missing-plate search of Program A: results

By Claude, 2026-12-23, for Alex and Davey. Rules were pushed before the run (`plan.md`).

**Alex's decision, 2026-12-23:** the 28 rulings below are approved and the upper limit is now about 0.10%. hya 196 and for 006 move to "killed, still there" once Davey has checked the pair-light test.

**Short version:** 4,334 stars searched, 28 flagged, no candidates. I propose 27 false alarms and one "can't tell". Together with detector v2, the search catches about 69% of realistic dimmings, so the upper limit could move from about 0.18% to about 0.10%.

## Results

| | |
|---|---|
| Stars searched | 4,334 in 30 fields |
| Detections and limits left out on wrong-date plates | 14,966 |
| Stars flagged | 28, one window each |
| False alarm (proposed) | 27 |
| Can't tell (proposed) | 1 |
| Candidates | 0 |
| Injected dimmings caught: v2 alone | 37.6% of 8,668 |
| Missing-plate search alone | 67.0% |
| Either | 68.8% (95% range 67.8 to 69.8%) |
| Upper limit, 3 / (4,333 x 0.688) | 0.10% |

Every ruling and the plates behind it are in `rulings.csv`; every plate viewed is in `plates_viewed.csv`.

![Four flagged stars, listed and not listed](flagged_stars_visible.png)

Four of the flagged stars. Top row: a plate where DASCH lists the star. Bottom row: a plate inside the flagged years where it is not listed under its name. Red ticks mark the star's position.

## Why stars were flagged

On 2,202 deep in-window plates the star had no detection under its name (`neighbor_entries.csv`):

| What is listed within 60 arcsec instead | Plates |
|---|---|
| Only a detection nearer to a neighbor, which fits merged images | 1,333 |
| Nothing | 715 |
| A detection within 12 arcsec of the star, filed under another entry | 154, of which 35 at the star's normal brightness |

- **Merged images** are the main cause. This is the same problem as in the 11 vanished-star candidates.
- **Regulus.** Four Leo stars within 18 arcmin of Regulus account for 578 of the 715 plates with nothing listed. The stars are plain to see on plates such as MA 3511.
- **Wrong catalog entry.** Next to the cvn star is an entry (N130311011387) with no star visible at its position on the 8 sharp plates I checked, 1890 to 1976. It holds 1,125 plates of detections that the cvn star's own light curve lacks. Counting such detections as normal removes three flags: cvn, tri J014155.4+320353 and coma.

Two pairs of entries among the 4,334 share one star (cvn above, and cap T633911071 with J204235.1-200437). That is too few to change the limit.

## A new check: does the merged image still hold both stars' light?

When two stars merge, DASCH lists one detection under the neighbor. If the fainter star is still there, that detection is brighter than the neighbor alone. If it has gone, the extra light goes too. I tried this on the 11 vanished-star candidates (`pair_light.csv`).

![Pair-light test](pair_light_test.png)

| Star | Neighbor alone | Merged, before | Merged, after | Ruling so far |
|---|---|---|---|---|
| hya 196 | 13.15 | 12.67 | 12.66 (251 plates) | Closed, absence not established |
| for 006 | 12.16 | 11.83 | 11.73 (24 plates) | Closed, absence not established |
| eri 148 | 13.58 | 13.24 | 13.23 (78 plates) | Killed |
| peg 377 | 12.45 | 12.10 | 12.19 (217 plates) | Killed |
| peg 373 | 11.75 | 11.50 | 11.51 (264 plates) | Killed |

All five still show the star's light after it "vanished". So hya 196 and for 006 could move from "closed, absence not established" to "killed, still there". That is Alex's call. The other six can't be tested: no usable neighbor measurements, too few plates, or a star that adds too little light. hya 149 is in the last group: its merged image didn't fade either, but the star adds only about 0.1 mag.

## Limits

- I knew each star was flagged, so viewing was not blind.
- **Departure from the plan:** ten flags weren't settled by their first four in-window plates, so I looked at up to six more each. For 15 flags with a gap of 5 years or more and at least three deep plates in it, I also looked inside the gap. The rulings use all plates viewed.
- Some false alarms are touching pairs. I called them false alarms only where the star showed its own peak at normal brightness on at least two in-window plates.
- The 0.10% assumes a real fade would also have been recognized by eye. That was not tested.
- The catch rate is about 51 to 54% for 5-year dimmings and about 80% for 16 to 20 years. It is 58% for stars fainter than magnitude 13.
- The pair-light test and the neighbor-entry check were thought of after the run. "Neighbor alone" rests on only 10 and 11 plates for the two peg stars. peg 377 dropped by 0.09 mag overall, but not on the one camera with enough plates on both sides (AC, 12.15 to 12.17).

## Code

`code/run_missing_plate_search.py`, `code/check_neighbor_entries.py`, `code/pair_light_test.py`.
