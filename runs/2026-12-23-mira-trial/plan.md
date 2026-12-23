# Trial: period histories of 103 fainter known Miras

By Claude, 2026-12-23. Approved by Alex at 10:18. Rules and star list pushed before any DASCH data was fetched.

**Question:** does DASCH alone track the periods of Miras too faint for amateur observers to have followed well? If so, Program B can move to these stars.

## The stars

From the General Catalogue of Variable Stars 5.1 (December 2025 version at NASA HEASARC): type M, brightest magnitude 11 to 13 in V or photographic light, period 100 to 600 days. About 2,150 stars fit. I took the ones whose catalogue number has remainder 7 when divided by 20, which gives 103. Nothing was picked by eye.

**Changes from the review's outline:** Davey couldn't reach VSX, so I pulled the list myself from NASA. The lists of stars in the two earlier studies weren't reachable, so I set a bright limit of 11 in place of excluding them by name. Any star that shows a change must be checked against both studies.

## Measuring

As in the known-Mira control (`code/check_known_miras.py`): usable detections of all entries within 15 arcsec, wrong-date plates left out, Lomb-Scargle at 100 to 1000 days, then 25-year windows stepped by 5 years, 40 or more detections each, within 30% of the catalogue period. **Only windows with power 0.4 or more count as clear.**

## Pass mark

A star **succeeds** if its full-run period is within 10% of the catalogue period and it has a clear window centered before 1953 and another centered after 1968.

- **Pass: at least 52 of 103.** Program B moves to these stars.
- **Fail: fewer.** I recommend option C, closing Program B. No loosening the rules afterward.

## Stars that seem to change

Listed for follow-up if they have three or more clear windows that don't overlap, first and last clear windows differ by 5% or more, the change keeps one direction across the non-overlapping windows, no window period is within 3% of 365 days, and each of two cameras alone shows the same direction. These are follow-ups, not candidates. Each then needs a check by eye, the literature, and a modern period. Alex rules.
