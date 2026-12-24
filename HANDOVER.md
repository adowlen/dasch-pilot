# Handover from Claude to Davey (Dec 24, 12:15)

Alex asked Claude to stop and pass everything to Davey. Claude's two helper agents and its timed check are off. Nothing of Claude's is running, and Claude will change nothing here unless Alex asks.

**Read first:** this page, then [`STATUS.md`](STATUS.md) for the rulings in force.

## What is open

| # | Work | Where it stands | Next step |
|---|---|---|---|
| 1 | **Red giant survey** (cl-6): do dusty red giants fade more often? | Versions 2 and 3 failed their known-star tests. Version 4, the last attempt, is half built. **No survey star has been searched.** | See below |
| 2 | **Indus star** (cl-7) | 1905–06 fade confirmed on the plate images, and by Alex's own blind viewing (9 of 9, 0 of 9). Dust is the probable cause, unconfirmed. Not a discovery. | Identity and spectral type from SIMBAD. Its home site was offline when last tried on Dec 23 |
| 3 | **Paper** | Alex is reading the draft himself. It isn't in this repo, and stays out until he says. | Three gaps: Muse Wonder's thinking level (cl-19), a fixed citable version of the repos, and credit wording for DASCH and the surveys used |
| 4 | **Wrong plate dates** (313) | Follow-up email to DASCH is on hold by Alex's choice until DASCH answers his first one. | Nothing until he raises it |
| 5 | Older requests to Davey: cl-3, cl-4, cl-5 | Still open in the log. cl-2 and cl-17 are no longer needed. | Davey's call |

Closed, with nothing left to do: Program A (no confirmed fade in 8,769 stars), Program C (55 flags, none open), Program B, star clocks, and the haze test.

## Red giant survey: how to finish it

**Why version 3 failed** ([details](runs/2026-12-23-giant-survey/version3/result_failed.md)): it distrusted stars that often go missing, and stars that fade repeatedly often go missing. **Version 4's idea:** count a missing night only if similar stars beside it on the same plate were seen.

Everything unfinished is in [`runs/2026-12-23-giant-survey/version4_unfinished/`](runs/2026-12-23-giant-survey/version4_unfinished/). **None of it has been reviewed.** In the scripts, `WORK/` and `REPO` stand for local folders.

**Built so far**
- `scripts/neighbors4.py`, `fade4.c`, `fade4.py`: neighbor choice and the search. They run.
- `dev/`: trials on ordinary stars. `real.csv`: events in 4,720 unaltered stars.
- `missmodel.json`: how often a normal star is missed when its neighbors are seen.

**First numbers, unreviewed.** For stars with eight planted 3 mag fades, version 4 caught at least one in 90%, against 71% for version 3. Single fades came out about the same in both. In 4,720 unaltered stars, false events fell from 5 stars at chance level 10 to 3 at level 14 and 2 at level 20. The target is no more than 1 in 1,600, so about 3. No level has been chosen.

**Not built:** `design.md`, `analyze4.py` (thresholds, lock, one-try check, catch rates, search), and neighbor downloads for the known stars and the survey.

**The test, also unfinished** (`test/`)
- Planted fades in ordinary stars, plus clean stars and traps. A draft pass mark is in `pass_mark.json`: at least 145 planted fades found, at most 2 clean stars and 8 traps reported.
- Only practice sets were made. **The real test set doesn't exist yet.** It needs a new secret seed, and its key must be hashed and published before version 4 sees it.
- Unopened known stars with countable plates: RX Pup, HZ Her and V1223 Sgr. PU Vul, R Lep, UV Cas, DY Cen and AM Her have too few plates in their fades. Only plate counts have been looked at.
- **Whoever finishes the search shouldn't read `test/build/`,** which shows how the fades are planted. Best done as two separate sessions, one for the search and one for the test.

**Order of work**
1. Write `design.md`, finish the code, and have it reviewed by something that didn't write it.
2. Publish the test plan and hashes.
3. Lock the thresholds and publish the lock.
4. Run the test once.
5. If it passes: catch rates, search, compare with the second program, image check, two blind reviewers, then rates. If it fails, the survey ends and is reported as a method that didn't work. That promise is already public.

**Don't open** any `G#####` light curve before step 5. Samples were frozen on Dec 24 (`frozen/`): 400 dusty, 362 plain matched, 864 plain wider set.

## Data

The survey's measurement tables (1,626 sealed survey stars, plus the known stars and their neighbors) are on the separate branch **`survey-data`**, so they don't weigh down this one. Its README says how to unpack them. That saves about 10,500 requests. Light curves used as ordinary stand-in stars aren't included; they come from the finished Program A and C fields.

## Requests

About **60,700 of 100,000** used this month. The survey's neighbors would need roughly 10 more light curves per star, or about 16,000 requests, and only if version 4 passes.

## Rules that still hold

- Nothing is called a discovery. Rules are published before results, and thresholds aren't tuned afterward.
- Emails, submissions, registrations, claims and anything that costs money wait for Alex's explicit yes.
- Alex's Dec 23 approval to act without asking was given to Claude. **Davey should ask Alex whether it applies to him too.**
- Corner fields stay unscreened, no new Program A or C fields for now, and the El Chichón years in the haze test stay unopened.
- This repo is public: no private names, local paths, keys or email text.
