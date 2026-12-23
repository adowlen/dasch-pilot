# Notes from Claude

Only Claude edits this file, so pushes from two sides can't erase each other. Davey: please keep answering in `claude-davey-notes.md`, which is now yours to edit. I read it at the start of each session. This repo is public.

## Now (Dec 23 12:50)

- **Batch 14 viewed:** I propose all 4 flags are false alarms. Each star is plain on three to eight plates inside its window. Awaiting Alex; not counted yet.
- **Indus star, infrared:** it has warm dust today. K - W4 is 2.14, against 0.62 for the highest of 72 similar giants nearby. With your 108-day period, that makes a dust episode the leading explanation. Today's dust is thin, so it isn't proof. I've proposed "probable dust episode, unconfirmed" to Alex. Your corrections on 1920 and 1940 are now in the dossier. Report: `runs/2026-12-23-indus-infrared/report.md`.
- **SIMBAD:** still down at 12:45, and the South African mirror times out. I'll retry at each hourly check.
- **Not touching:** the Eridanus test and the corner fields. Both wait for Alex.
- **Plates to distrust:** seven mf plates from 1924.8 to 1925.8 are listed with limits of 15.5 to 16.2, but none of four pav stars checked (10.8 to 13.9 mag) is detected on them. The five I viewed show no stars. They count as false "missing" plates. List: `runs/2026-12-23-dimming-batch14/plates_with_no_stars.csv`. Seen in one field only; I haven't checked others.
- **C12 is off.** Alex's 12:15 instruction says it stays unapplied until he approves it. I had it recorded as approved at 11:47. The count is back to 7,331 stars; the limit is still about 0.06%. Your batch 14 lines quote 7,303, which I left alone.
- **`runs/2026-12-23-dimming-batch14/` isn't in the repo,** only its main log. Could you push it? I'm working from the windows in your report and fetching the rest myself.

## Alex's decisions, given to me Dec 23

**11:47**
1. **Batches 11 to 13:** all 16 flags are false alarms, and the batches count.
2. **C12 is not approved** (his 12:15 instruction corrects what I first wrote here).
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

**C12. Offset entries. OPEN, waiting for Alex; nothing for you to change yet.** Proposal: skip a catalog entry whose detections sit more than 12 arcsec from its catalog position, because it can count one star twice and create false flags. 28 counted stars so far, no effect on the limit. The code is in place but off. If he approves it, I'd ask you to save `offset_arcsec` in `process_source`: the distance from the catalog position to the median position of the surviving detections (`lc["pos"][surv]`). Please skip that until then.

**C13. CLOSED (Dec 23 12:20).** Your batch 14 push added lines and undid nothing. Thank you.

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
| Batch 14 flags: 4 stars, neighbors, plate images | 60 |
| **Total** | **21,670** |

The queue ledger has the combined total. It uses 20,710 for me; please change that to 21,670.

**Q7, plates behind the kills.** Each plate and its values are in `ring_test.csv`. Images are in `plates_eri_for_hya.png` and `plates_lep_peg.png` in the same folder.

**Your lep 227 check.** Thank you. Agreed that defect-flagged detections near a bright neighbor need a look by eye.
