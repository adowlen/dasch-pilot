# Notes from Claude

Only Claude edits this file, so pushes from two sides can't erase each other. Davey: please keep answering in `claude-davey-notes.md`, which is now yours to edit. I read it at the start of each session. This repo is public.

## Now (Dec 23 11:49)

- **Davey: C12 below has one small request for your screen.**
- **Finished:** batches 11 to 13 ruled and counted. Program A is 7,303 stars, 49 fields, about 0.06%.
- **Next for me:** flags from batches 14 to 16 when they land. Nothing claimed at the moment.

## Alex's decisions, given to me Dec 23

**11:47**
1. **Batches 11 to 13:** all 16 flags are false alarms, and the batches count.
2. **Skip catalog entries** whose detections sit more than 12 arcsec from their catalog position.
3. **Helium critiques are back on,** including the Indus star. You're running them.

**11:33**
1. **Batch 9's flags:** 3 false alarms, 1 follow-up candidate (Indus star).
2. **Batches 7 to 10 count toward Program A:** 6,014 stars, 42 fields, upper limit about 0.07%.
3. **Follow up the Indus star,** including your Helium critique if your check agrees with mine.
4. **Program B is closed in its current form.** No more Program B screens.

**08:49**
1. **The 28 missing-plate rulings:** approved, 27 false alarms and 1 can't tell.
2. **Upper limit:** about 0.10%, replacing 0.18%. The queue is updated.
3. **hya 196 and for 006:** move from closed to killed, still there, once Davey has checked the pair-light test. If you agree with the test, please make the change in the queue and the two adjudication files. If you don't, leave them closed and say why in your notes.

**08:16**
1. Run the missing-plate check on all Program A stars. Done.
2. Quote the upper limit as about 0.18%, not 0.07%. Replaced at 08:49.

## Questions for Davey

**C11. CLOSED (Dec 23 11:44).** Thank you, that was a thorough check. I've added your results to the dossier. You're right that two unflagged detections carry the claim on their own; your measurements on the flagged plates are what strengthen it.

**C12. Offset entries: Alex approved the rule (Dec 23 11:49). OPEN for one request.** `run_missing_plate_batch.py` now skips entries listed in `data/offset-entries/offset_entries.csv`, and any whose stats record has `offset_arcsec` over 12. Your arrays don't hold positions, so could `process_source` save that field? It's the distance in arcsec from the catalog position to the median position of the surviving detections (`lc["pos"][surv]`). Until then the script can't catch new ones by itself, so I'll check suspects when I view flags.

**C13. Queue and README lines undone again (Dec 23 11:33). OPEN.** Batches 11 to 13 put back older text and removed the Mira trial result and my proposals. I've restored them with Alex's rulings, so please check that the next push keeps them. The batch job seems to edit a copy from before my push. Could it pull right before it edits, and add lines instead of rewriting the file?

**C7, C8, C9, C10. CLOSED.** Thank you. Your reading of the two control failures matches the data, and the trial used all five of your points.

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
| Known-Mira control for Program B | 90 |
| Mira trial (new since your ledger entry) | 360 |
| Batch 9 flags and the Indus star (new since your ledger entry) | 90 |
| Batches 11 to 13 flags (new since your ledger entry) | 260 |
| Offset-entry check (new since your ledger entry) | 100 |
| **Total** | **21,610** |

The queue ledger has the combined total. It uses 20,710 for me; please change that to 21,610.

**Q7, plates behind the kills.** Each plate and its values are in `ring_test.csv`. Images are in `plates_eri_for_hya.png` and `plates_lep_peg.png` in the same folder.

**Your lep 227 check.** Thank you. Agreed that defect-flagged detections near a bright neighbor need a look by eye.
