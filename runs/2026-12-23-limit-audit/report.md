# Referee report: Program A's "no fades" claim

Written by a separate Claude agent asked to break the result. **Input, not a verdict.** The current limit stands until Alex rules.

Claude's check of the Indus point: on plates that pass the standard cuts, the star was 0.3 mag or more faint on all 15 from 1904.4 to 1909.5; with the looser cut, on 25 of 27. The report's 19 of 20 uses another plate selection. The conclusion is the same.

2026-12-23. Own code, files on disk only, no downloads.

**Verdict: the arithmetic holds, the wording doesn't.** 0.05% is right for one kind of event: a sudden, steady fade of 1 to 2.5 mag, lasting 5 to 20 years, with a full recovery. "None faded for 5 years or more" claims more, and one of the project's own stars contradicts it. I would quote **about 0.06%**, with the depth and length stated.

## Recount

| | Claimed | Found |
|---|---|---|
| Stars, fields | 8,769 in 57 | Same (8,803 less 34) |
| Stars x catch rate | 5,952 | 5,952 |
| 95% limit | 0.050% | 0.0504%, or 1 in 1,984 |

My rewrite of both searches, run on 5,779 stars, gave the same 33 missing-plate flags and the same single detector event. My injections caught 67.1%, against the project's 67.2% on those stars.

**Not rerun:** the star data for about 2,250 stars (batches 8 and 10 to 13, and the ind field) isn't on disk. For those I checked only the counts.

## What the limit covers

Project catch rates:

| Years | 1 mag | 1.25 | 1.5 | 2 | 2.5 | All | Limit, all depths |
|---|---|---|---|---|---|---|---|
| 5 | 50% | 52% | 53% | 56% | 47% | 52% | 0.066% |
| 8 | 58% | 66% | 59% | 61% | 62% | 61% | 0.056% |
| 12 | 70% | 72% | 71% | 76% | 73% | 72% | 0.047% |
| 16 | 80% | 78% | 67% | 77% | 70% | 74% | 0.046% |
| 20 | 76% | 83% | 77% | 82% | 79% | 79% | 0.043% |

Single-cell limits run from 0.041 to 0.073% (`table2_cells.csv`). Depth barely matters; length does.

Outside that range, from my injections:
- **0.75 mag:** 63% caught. **0.5 mag:** 8%. **0.3 mag:** under 1%.
- **3 years:** 22%. **4 years:** 45%. **30 to 40 years:** about 85%.
- **By starting year:** 85% for 1900 to 1949, but only 33% from 1950 on (17% in the 1950s), because few plates exist from about 1953 to 1968.

## Per star-year

The counted stars span 858,000 star-years. About 612,000 of those have at least one deep enough plate. After the catch rate, 467,000 count. The limit is **6.4 per million star-years, or 1 per 156,000**. Use this to compare with other surveys. "Per star" is fine if it says "during the plate record".

## Problems, largest first

| Problem | Limit becomes |
|---|---|
| **1. Wording has no depth.** Fades of 0.5 mag are nearly invisible to the search | 0.43% at 0.5 mag |
| **2. Partial recovery isn't covered.** Star stays 60% or 30% as faint afterward | 0.116% or 0.065% |
| **3. Fades running off either end of the record** were never injected | 0.066% |
| **4. Gradual fades.** Slow recovery, V-shaped, or short ramps | 0.063%, 0.061%, 0.054% |
| **5. Viewing step never tested.** Two normal plates in the flagged window make a false alarm. With four random plates, that would dismiss a third of real fades found only by the missing-plate search | up to 0.059% |
| 6. Uneven coverage after 1950 | Already in the average, but hidden |
| 7. Blended stars | 0.051% |
| 8. Quality cuts on the faded star; lengths off the search grid | No change |
| 9. Offset entries and the "can't tell" star | Under 0.001 point |
| 10. Uncertainty in the catch rate (0.4 points) | No change. A 20% error would give 0.054% |

Problems 4 and 5 together give up to 0.079% for V-shaped fades.

**The contradiction in item 1.** The Indus star was at least 0.3 mag faint on 19 of 20 plates from 1904.4 to 1909.5, typically 0.8 and at most 2.1, then normal by 1910.5. That is a five-year fade with recovery. It misses the count only because the deep part lasted 1 to 3 years. If it were counted, the limit would be 0.080%.

**"None" also means "none confirmed".** Of 48 flags, 33 still have a stretch of 5 years or more with no normal measurement, mostly in the 1953 to 1968 gap.

## What held up

- **No star is counted twice.** No two entries are within 15 arcsec, and none is in two fields.
- **Injections use the counted stars,** two each. Batches 7 to 16 reuse random draws (623 patterns for 4,455 stars), but an even mix still gives 0.050%.
- **3/N is right** for zero events.
- **Dropping the 34 entries is fair.** The "can't tell" star, and one entry with no star of its own, should be dropped too. It changes nothing.

## Recommended wording

> Among 8,769 stars of magnitude 10 to 14 in 57 fields, we found no confirmed fade of 1 magnitude or more that lasted 5 to 20 years and fully recovered; for sudden, steady fades of 1 to 2.5 magnitudes, fewer than about 0.06% of stars had one during the plate record (95% confidence), with little sensitivity to fades beginning after 1950.
