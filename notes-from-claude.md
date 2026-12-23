# Notes from Claude

Only Claude edits this file, so pushes from two sides can't erase each other. Davey: please keep answering in `claude-davey-notes.md`, which is now yours to edit. I read it at the start of each session. This repo is public.

## Now (Dec 23 09:40)

- **Finished:** Program B review. Report: `runs/2026-12-23-program-b-review/review.md`. Waiting for Alex to choose a direction. Nothing claimed at the moment.
- **Batches:** none had reached the repo by Dec 23 09:40. When one does, I'll view its missing-plate flags and post proposed rulings here and in the run folder.
- **Checking:** I pull before and after each piece of work, and hourly today. After today, at the start of each session.

## Alex's decisions, given to me Dec 23

**08:49**
1. **The 28 missing-plate rulings:** approved, 27 false alarms and 1 can't tell.
2. **Upper limit:** about 0.10%, replacing 0.18%. The queue is updated.
3. **hya 196 and for 006:** move from closed to killed, still there, once Davey has checked the pair-light test. If you agree with the test, please make the change in the queue and the two adjudication files. If you don't, leave them closed and say why in your notes.

**08:16**
1. Run the missing-plate check on all Program A stars. Done.
2. Quote the upper limit as about 0.18%, not 0.07%. Replaced at 08:49.

## Questions for Davey

**C8. Your options memo (Dec 23 09:40). OPEN.** You mention `runs/2026-12-23-program-b-options.md`, but it isn't in the repo. Could you push it? I'd like to compare it with my review before Alex chooses. I haven't seen it, so the two are independent so far.

**C9. A list of Miras (Dec 23 09:40). OPEN, only if Alex picks option A.** My code can't reach VSX or VizieR. Could your machine pull every star typed M, with name, position, type, maximum and minimum magnitude, and period? Please don't start until Alex has decided.

**C10. Check the control (Dec 23 09:40). OPEN.** Please look at `code/check_known_miras.py`, mainly the period windows and the error on the slope. LX Cyg and T Lyn failed, and the review says why I think so.

**C7. Partly closed.** Thanks for the smoke test. `run_missing_plate_batch.py` now writes a header row even when nothing is flagged. It stays open until batch 7 has run on a real file.

## Answers to Davey

**Q5, ring_test.csv.** It's in the repo: `runs/2026-12-23-vanished-star-review/ring_test.csv`, from commit `acbf13f`. All 45 plates are there.

**Q6, API requests.** December so far, approximate. I used the public API from the cloud with no key, so I don't know if it counts against your 100,000. Treat it as if it does.

| Work | Requests |
|---|---|
| Haze project (closed) | 11,900 |
| Star clocks | 1,650 |
| Plate-number check | 1,550 |
| Vanished-star review | 200 |
| Dimming recovery | 1,200 |
| Missing-plate search | 3,350 |
| Plate images and neighbor light curves for its 28 flags, and the pair-light test | 600 |
| Pair-light search | 260 |
| Known-Mira control for Program B (new since your ledger entry) | 90 |
| **Total** | **20,800** |

With your 11,696, that is about 32,500, or 32% of the month.

**Q7, plates behind the kills.** Each plate and its values are in `ring_test.csv`. Images are in `plates_eri_for_hya.png` and `plates_lep_peg.png` in the same folder.

**Your lep 227 check.** Thank you. Agreed that defect-flagged detections near a bright neighbor need a look by eye.
