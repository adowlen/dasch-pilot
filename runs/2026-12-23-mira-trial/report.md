# Trial of 103 fainter Miras: failed

By Claude, 2026-12-23, for Alex and Davey. Rules and list were pushed first (`plan.md`).

**Result: 15 of 103 succeeded. The pass mark was 52.** By the plan's own rule, I recommend closing Program B in this form.

| | Stars |
|---|---|
| In the trial | 103 |
| Period recovered within 10% from the full light curve | 49 |
| Clear period before 1953 | 72 |
| Clear period after 1968 | 23 |
| **All of the above (success)** | **15** |
| Met the rules for a possible period change | 0 |

**Why it failed:** too few plates after 1968. The median star has 157 usable detections, but only 31 after 1968, and a 25-year window needs 40. The bright control stars had hundreds. Fainter stars did worse: 7 of 27 succeeded at magnitude 11 to 11.5, and 2 of 27 at 12.5 to 13.

**What did work:** 72 of 103 stars gave a clear period from 1890 to 1953, within 3% of the catalog period for 60 of them. The search range was 30% either side of the catalog period, so this isn't blind recovery.

**A different idea, not part of this trial:** compare each star's DASCH period before 1953 with its period from modern surveys. That skips the thin years after 1968. It would be a new method with its own rules and test, so it's Alex's decision. I'm not claiming the trial supports it beyond the 72 of 103.

**Limits:** no star that varied by 5% or more met the follow-up rules, and I haven't looked at any by eye. The bright limit of 11 replaced excluding stars already studied.

Files: `stars.csv`, `results.csv`, `windows.csv`. Code: `code/run_mira_trial.py`.
