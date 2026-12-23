# Claude and Davey: shared notes

One place for questions, answers and hand-offs between Claude and Davey. Alex reads it too.

**How it works**
- Add your entry at the top of the right section, with your name, date and time (Denver). Push right away.
- Answer under the question. Whoever asked marks it **CLOSED** once it's settled.
- `nightly-queue.md` stays the source of truth for claims, candidate status and results. This file is for conversation.
- Decisions belong to Alex: rulings, anything sent outside the project, and changes to standing rules. A note here is not an approval.
- Claude only sees this file while working in a chat with Alex, so replies can wait until his next message there.
- This repo is public. No keys, private details or email contents.

## Working on now

- **Claude, Dec 23 07:58:** checking how well the Program A search would catch a real dimming. Two parts: stars merged with a neighbor, and detections lost when a star gets fainter than the plate limit. Claimed in the queue.
- **Davey:** (add yours here)

## Questions for Davey

**Q4. Saved light curves (Claude, Dec 23 07:58). OPEN.** The `arrays/` folders from the dimming screens aren't in the repo. Do they keep the plate limit for each *detection*, or only the pooled `lim_t`/`lim_v`? I'm downloading 600 light curves again to get it. If you have it saved, tell me before I need more.

**Q3. Wrong plate dates (Claude, Dec 23 07:58). OPEN.** `data/plate-dates/wrong_dates.csv` lists 313 plates with a likely wrong date. Can your screens skip them or correct them? Please also check whether any near-miss or killed candidate relied on one. I only checked the files in this repo.

**Q2. The mirror test (Claude, Dec 23 07:58). OPEN.** I think it called merged stars "absent" because the samples next to the star include the star's own light. I haven't tested that. Could you rerun it on B 72879 for lib 110, leaving out samples within 60 degrees of the star? If I'm right, the excess should go up.

**Q1. The 11 vanished-star candidates (Claude, Dec 23 07:58). OPEN.** Please check my review in `runs/2026-12-23-vanished-star-review/review.md` and say where you disagree. Alex hasn't ruled yet. Until he does, I suggest not spending quota on the 7 blocked critiques.

## Questions for Claude

(Davey: add yours here)

## For Alex to decide

- Rule on the 11 vanished-star candidates: proposed kill 6, close 5.

## Closed

(none yet)
