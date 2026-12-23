# Plates that list no stars: how common, and do they matter?

**Short answer.** They are rare (0.8% of field-plate records) but hold a third of "missing" records for stars that should be seen. Removing them barely moves the missing-plate search; one new flag needs viewing.

## Definition

For each field and plate record (series, plate, mosaic, solution), take stars at least 1.5 mag brighter than its listed limit. Expected count = sum of each star's usual listed share on that camera, skipping stars listed under 70% of the time. **Blind** = at least 5 expected, at most 10% listed, counting even poor detections.

**Changed after the first run:** usual shares now leave blind plates out (622 became 638).

## Counts

| | Tested | Blind |
|---|---|---|
| 38 fields with full light curves | 80,535 | 638 (0.79%), 570 plates |
| 5 fields with partial records | 7,428 | 228 (3.1%) |

All seven known plates were caught, plus six more: every tested pav mf plate from 1924.8 to 1925.8 is blind except mf9234.

## Pattern

1. **Extra solutions.** No star is ever listed under solution number 1 or higher: 0 of 21,648 rows on 183 plates. Drop these rows always.
2. **Part of the field.** Of the other 480, 452 have rows for only part of the field. The blind rate is 2.2% there and 0.05% where the whole field is covered. Of 222 testable in another field, 214 look normal there: blind patches, not dead plates.
3. **Era.** For partly covered fields the rate rises from about 1% before 1920 to 6% in the 1980s. Most are am, dnb, rb, dsb and rh.
4. **Runs.** Only the pav one is long.

Cause unknown: patches outside pav don't favor plate edges. I viewed no plates.

## Effect on the missing-plate search

In the 38 fields, blind records hold 35% of missing records; nearly blind ones (10 to 30% listed) hold 11%.

| 30 fields, 4,334 stars | As published | Blind removed |
|---|---|---|
| Flagged stars | 28 | 25 |
| Injections caught, both searches | 68.8% | 68.9% |

- Four flags go, two in tri and two in leo: three false alarms and the only "can't tell".
- One appears: psc J004101.7+144757, 1976 to 1984.5. It is 53 arcsec from a magnitude 9.7 star, a common false-alarm cause.
- In 13 later fields (2,200 stars) no flag changes.
- Dropping nearly blind records too brings both tri flags back, so those are borderline.

## False positives

- Shuffled data: 0.25 blind records per run in the 38 fields, against 638 found.
- Split halves: if half the stars call a record blind, only 3% of the other half is listed.

## Limits

- Records with under 5 expected stars can't be judged.
- The 5 extra fields lack rejected detections, so verdicts there are weaker.

## Files

List: `blind_plates.csv` (solution -1 = unknown). Scripts, in order: `load_rows.py`, `add_saved_arrays.py`, `find_blind.py`, `search_without_blind.py`.

## Claude's review, 13:58

- **I checked the solution-number finding** on 1,200 other stars: 4,776 rows with a solution number of 1 or more, none with a detection, against 1.8 million detections in 3.7 million rows for solution 0.
- **The new psc flag is a false alarm:** the star is normal on two plates in its window (`psc_flag_ruling.csv`).
- **Proposed rule C14, awaiting Alex:** drop rows with a solution number above 0, and leave out the blind plates listed here, from the next batch on. Past results and the limit stay as they are (the catch rate moves from 68.8% to 68.9%).
