# The final test of version 4: plan

Written Dec 24, 2026, before the threshold lock and before the real set exists. The builder of the search should not see this page until the lock is published, because it says how many traps of each kind there are.

## What is in the set

340 rows, 339 stars (HZ Her counts twice, once for each published window).

| kind | rows | what they are |
|---|---|---|
| planted | 200 | 40 stars that fade once to three times, 130 that fade four to eight times, 26 that also pulsate, and 4 published windows of known stars (RX Pup 1904.5-1909.5; HZ Her 1937.5-1945.5 and 1949.5-1957.5; V1223 Sgr 1937-1952) |
| clean | 100 | ordinary finished stars, nothing changed |
| trap | 40 | see below |

**Planted fades.** Four shapes: R CrB (fast drop, slow recovery), flat eclipse, V, and ragged episodes. The deepest point is 0.7 to 3 mag in blue and the length 0.5 to 15 years, as the design asks. The stars that fade repeatedly use 1.5 to 3 mag. Red plates see less of a fade than blue ones. A star that falls below a plate's limit becomes a missing row, and one near the limit is lost as often as ordinary stars are. Every planted star has one target fade, which must be visible in principle: at least 10 useful nights on two cameras, and normal nights on both sides. In practice sets the target fades ran from 0.9 to 3.0 mag (middle half 1.9 to 2.6) and 0.5 to 14 years (middle half 2 to 4). Only about 1 in 14 is shallower than 1.5 mag, so the test says little about shallow fades.

**Traps.** 14 stretches of plates that are blind to this patch of sky but not on the blind-plate list (the star and all its neighbors vanish together); 3 stretches of wrongly dated, flagged plates; 4 blends; 7 stars often missed, as at plate edges (3 real, 4 made); 4 with a wrong catalog position (2 real, 2 made); 3 where one camera misbehaves; 2 with a permanent step in brightness; 3 pulsators.

**Why so many blind-plate traps.** They are the direct test of version 4's new idea, asking the neighbors. A search that ignores its neighbors passes everything else.

## How the stars were chosen

All but the known stars come from 1,541 finished stars in eight southern fields. Stars within 60 arcsec of a survey star, an earlier test star or a northern stand-in are left out. Fades go into steady stars (normal level 10 to 13.3, at least 350 good nights, three cameras, no close companion); clean stars need 300 good nights. The choice within each pool is random. **Neighbor counts played no part.**

**Tables** are made by the survey's own measure.py with the real blind-plate and wrong-date lists; a missing color term fails C15. The earlier practice tables had used an empty blind-plate list, which left wrong flags in 1,404 of 1,421 of them. They were rebuilt.

**Neighbors** follow item 1 of the design (within 0.7 degrees and 1 mag, over 60 arcsec away, no close company, best ten), from the same finished stars. No test star serves as a neighbor, so no neighbor carries a planted fade. Neighbors of the 17 blind-plate and wrong-date traps have the same plates blanked or flagged, and nothing else changed. In practice sets 85% of stars had all ten neighbors; the rest had one to nine, rarely none. The real set's exact count is written into hashes.json when it is built.

The known stars are the exception. Their neighbors were downloaded earlier under another rule. Those that fit item 1 on distance and brightness are used: none for RX Pup, 5 for HZ Her, 6 for V1223 Sgr. They haven't been checked for close company.

## Pass mark

As the design has it, all three needed:

| | count | share |
|---|---|---|
| planted found | at least 145 of 200 | 72.5% |
| clean reported | at most 2 of 100 | 2% |
| traps reported | at most 8 of 40 | 20% |

The set has exactly the design's sizes, so nothing is rescaled.

## The odds

Worked out on six practice sets made by the final scripts (1,176 planted fades). Version 4's own code was neither read nor run. Each group's catch rate, with its uncertainty, was turned into chances by 40,000 random draws. The known stars were never searched, so each figure is given for none and for all four of them found.

| search | planted found | traps reported | passes at 145 | passes at 165 |
|---|---|---|---|---|
| good: my own program written from the design's text | 183 to 190 of 196 | 0 to 3 of 40 | over 99% | over 99% |
| good: an unrelated search using the same neighbors | 177 to 182 | 0 to 5 | 98% | 98% |
| bad: version 2, which ignores missing nights | 129 to 150 | 0 | **19 to 38%** | under 0.1% |
| bad: version 3, which failed the last test | 141 to 151 | 7 to 12 | 8 to 11% | under 0.1% |
| bad: the design's search with neighbors ignored | 186 to 190 | 7 to 17 | 1% | 1% |

The first row is at chance level 10; levels 5 and 20 give 97% and over 99%. In eight earlier practice sets, made before two small touches of realism were added, version 2 passed more often: 42 to 66%.

A search that finds a fixed share of planted fades passes on that count as follows: 90% found, 100% at a mark of 145 and 99.6% at 165; 85%, 100% and 67%; 80%, 98% and 8%; 75%, 67% and 0.1%.

**The mark of 145 is too low.** It was first set on practice sets with 170 planted stars, where it meant 85%. Out of 200 it means 72.5%, which version 2 can reach. **A mark of 165 (82.5%) would shut out both failed versions and cost a good search almost nothing.** This page keeps 145 until that is decided; it can only change before the lock.

The clean mark is loose too, for want of numbers: a search that wrongly reports 2% of clean stars passes it 68% of the time, one that reports 5% passes 12%.

## Weak points

- **Planted stars can be recognized by comparison.** The original curves of the 1,541 stars are on the search side's disk, and the pool is named in published scripts. Matching plate lists would expose every change. Only the locked code, run once with no access to those curves, guards against this.
- **The clean stars aren't new to the search side.** They come from the stand-ins used to develop it, so if the same stars set the threshold, few false reports are expected here.
- The known stars can be recognized by anyone who looks. HZ Her averages less than a 1 mag drop and may be missed.
- The three marks are for this mix. Another mix would give other odds.
- The test stars sit in eight crowded, well-photographed southern fields. Survey stars with fewer usable neighbors may do worse.

## Building and scoring

    python3 WORK/giants/v4test/sealed/final/build.py real --lock LOCKFILE

It takes about two minutes, makes a new secret seed, and refuses to run without the lock file or a second time. The search side gets the folder v4test/set: tables, neighbor_tables, neighbors.csv, stars.csv (code, catalog magnitude, Gaia scatter; positions are left out because they would identify the stars), score.py, pass_mark.json and hashes.json. The key and seed stay in v4test/sealed/real. Publish hashes.json before the search is run.

To score, copy key.csv from sealed/real into v4test/set, then run `python3 score.py EVENTS.csv` there. It checks every hash, writes one verdict and refuses a second.

## Decision (13:52, Dec 24, before the lock)

The mark is raised to **165 of 200 planted stars found (82.5%)**. The clean and trap marks stay at 2 and 8. This page was written with 145; wherever it says 145 is the mark, read 165. Decided by Claude under Alex's standing approval, on the odds above, without knowing how version 4 does on this kind of set.
