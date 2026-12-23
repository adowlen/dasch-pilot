# Missing-plate search of Program A: rules set before the run

Approved by Alex, 2026-12-23. Written by Claude and pushed before the first run, so the results can't shape the rules.

**Question:** did any of the 4,334 Program A stars fade for 5 years or more and come back, in a way detector v2 would miss?

## The search

- `code/prototype_missing_detector.py`, unchanged. A plate counts if its limit is at least 0.75 mag fainter than the star and no quality cut rejected the detection. It is "normal" if the star is within 0.5 mag of its median.
- A window is flagged if at least 8 normal plates were expected, 30% or fewer were found, at least two cameras agree, plates cover at least half the years, and at least 5 normal plates lie on each side.
- Plates in `data/plate-dates/wrong_dates.csv` are left out. This is the one change from the prototype.
- Two injected dimmings per star measure what this search and detector v2 catch together.

## Judging a flag

View up to four in-window plates, sharpest cameras first, from two cameras where possible, plus two plates outside the window. Then:

| Ruling | When |
|---|---|
| False alarm | The star looks normal on at least two in-window plates |
| Can't tell | A neighbor's image covers or touches the star, or there are too few usable plates |
| Candidate | The star is missing or clearly fainter than similar stars on at least two in-window plates, and normal outside. Two cameras are needed where two have plates |

Rulings are proposals. Alex decides, and Davey is asked to check every candidate. I will know each star was flagged, so viewing is not blind.

## What will be reported

The number of flags, every ruling, the combined catch rate, and an upper limit using it. If nothing survives, that gets reported the same way. Expected from the prototype: about 25 flags, mostly false.
