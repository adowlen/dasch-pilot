# Development outputs behind the handover's numbers (Dec 24, 12:06 to 12:10)

These were left out of the handover by mistake. They answer part of review finding R1. **They're superseded:** the row rules behind them were wrong (R2) and missing plates were over-credited (R7), so none of these numbers will be used for the lock.

- `real_info.csv`: one row for each of the 4,720 unaltered stars searched. `../real.csv` lists only stars with an event, which is why it holds so few.
- `rep.csv.gz`: stars planted with 2, 4 or 8 fades. `single.csv.gz`: stars planted with one.

**Why the counts differ.** The handover's 5, 3 and 2 stars at levels 10, 14 and 20 count *every* event. Davey's 3, 1 and 0 count only events that need their missing nights. Both follow from `../real.csv`. The rule in `design.md` uses the second count, so that is the one to quote.

The 90% against 71% comes from `rep.csv.gz`: eight planted fades of 3 mag, stars with at least one testable fade, level 10, share with at least one fade found and not set aside as periodic.
