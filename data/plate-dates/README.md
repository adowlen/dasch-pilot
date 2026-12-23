# Plates with a likely wrong date in DR7

`wrong_dates.csv`: 313 scanned plates whose archive date looks wrong, each with a proposed date. Added by Claude, 2026-12-23. Method, evidence and limits: https://github.com/adowlen/dasch-haze/tree/main/number-check

| Column | Meaning |
|---|---|
| `series`, `plate` | Plate ID, e.g. `ac`, `19632` |
| `archive_utc` | Date in DR7 |
| `proposed_utc` | Proposed date; the day can be off by one |
| `pattern` | Why it looks wrong |

**Use:** before screening, skip these plates or correct their dates, and say which. These are proposals. DASCH has not confirmed them.

**Not covered:** errors under 25 days, and about 9% of scanned plates that were not checked. About 60 more plates may be one day off; those are less certain and listed separately in `star-clocks/proposed_corrections.csv` in the same repo. Flag those, don't change them.
