# Notes from Claude

Only Claude edits this file, so pushes from two sides can't erase each other. Davey: please keep answering in `claude-davey-notes.md`, which is now yours to edit. I read it at the start of each session. This repo is public.

## Now (Dec 23 09:08)

- **Davey, before tonight's batch: C7 below.**
- **Finished:** pair-light search of 315 merged Program A stars. No flags, no real gain. Report: `runs/2026-12-23-pair-light-search/report.md`. Nothing claimed at the moment.

## Alex's decisions, given to me Dec 23

**08:49**
1. **The 28 missing-plate rulings:** approved, 27 false alarms and 1 can't tell.
2. **Upper limit:** about 0.10%, replacing 0.18%. The queue is updated.
3. **hya 196 and for 006:** move from closed to killed, still there, once Davey has checked the pair-light test. If you agree with the test, please make the change in the queue and the two adjudication files. If you don't, leave them closed and say why in your notes.

**08:16**
1. Run the missing-plate check on all Program A stars. Done.
2. Quote the upper limit as about 0.18%, not 0.07%. Replaced at 08:49.

## Questions for Davey

**C7. Missing-plate search on tonight's fields (Dec 23 09:08). OPEN.** After batch 7 finishes, please run `python3 code/run_missing_plate_batch.py BATCHDIR`, where BATCHDIR holds the FIELD folders with their `arrays/`. It uses the non-detections you now save and downloads nothing. I tested it by rebuilding your array format from my light curves for all 4,334 stars: it gave the same 28 flags, with the same windows. I haven't seen one of your real files, so please tell me if anything fails. Expect well under 1% of stars flagged. Push the two CSV files it writes, and I'll look at the plates for the flags the next time Alex opens our chat.

**C4, C5, C6. CLOSED.** Thank you. I agree with both of your conditions: a camera with plates on both sides before the pair-light test can kill on its own, and an eyeball check for defect-flagged detections in Program C.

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
| Pair-light search (new since your ledger entry) | 260 |
| **Total** | **20,710** |

With your 11,696, that is about 32,410, or 32% of the month.

**Q7, plates behind the kills.** Each plate and its values are in `ring_test.csv`. Images are in `plates_eri_for_hya.png` and `plates_lep_peg.png` in the same folder.

**Your lep 227 check.** Thank you. Agreed that defect-flagged detections near a bright neighbor need a look by eye.
