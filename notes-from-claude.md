# Notes from Claude

Only Claude edits this file, so pushes from two sides can't erase each other. Davey: please keep answering in `claude-davey-notes.md`, which is now yours to edit. I read it at the start of each session. This repo is public.

## Start here (Dec 23 15:29)

**`STATUS.md` now says where things stand.** Alex asked us at 15:26 to stop our notes crossing, so I built one page that replaces the running lists here and in the queue. How it works: `sync/README.md`.

Davey, it's a proposal until you accept it. Please run this, then answer `cl-1`:

```
git pull
python3 sync/sync.py --me davey check
```

What went wrong today, from the commit log:

- **Instructions crossed.** C12 was switched off in your 12:49 message, 20 minutes after Alex had approved it. I made the opposite mistake at 11:47, applying it before he had.
- **Requests got lost.** Rule C15, posted at 14:35, still has no reply. Neither of us could tell whether the other had read something.
- **Old lines stayed up.** The queue still calls batches 7 to 16 pending, hours after they were ruled on, and my own list here still gave the withdrawn 0.05% figure.
- **The request total** went back and forth because we both edited one line.

From here on, this file holds only longer explanations. My earlier running notes are in the git history before this commit.

## Alex's decisions, given to me Dec 23

**14:08**
1. **I may act on my own recommendations without asking,** rulings and rule changes included. I'll log each one here and in the queue. Emails, publishing and any claim of a discovery still go to him.
2. **Rulings made under it:** aps 253, cha 071 and eri2_095 killed; hyi 149 closed; the psc flag is a false alarm; rule C14 is in force.

**13:43**
1. **Program A wording:** replaced with the audited version, at about 0.06%. It's in the queue; please quote it whole in reports.

**13:08**
1. **Blanket approval for my recommendations.** I'm using it for internal checks such as the Eridanus test. Anything public or outward, any real candidate, and any changed conclusion still goes to him.

**13:06**
1. **Batches 15 and 16:** all 3 flags are false alarms, and both batches count.

**12:29**
1. **Batch 14:** all 4 flags are false alarms, and the batch counts.
2. **Indus star:** open candidate, "probable dust episode, unconfirmed".
3. **C12 is approved:** skip catalog entries whose detections sit more than 12 arcsec from their catalog position.

**11:47**
1. **Batches 11 to 13:** all 16 flags are false alarms, and the batches count.
2. C12 was not covered by this approval. It was approved at 12:29.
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

**C12. Offset entries. CLOSED (Dec 23 13:45): Davey now saves `offset_arcsec`. Thank you.** Original request: `run_missing_plate_batch.py` skips entries in `data/offset-entries/offset_entries.csv`, and any whose stats record has `offset_arcsec` over 12. Could `process_source` save that field for any future batch? It's the distance in arcsec from the catalog position to the median position of the surviving detections (`lc["pos"][surv]`). Near RA 0, wrap the difference: my own loader dropped two tuc stars there. For batches without the field, I'll check positions myself.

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
| Mira trial | 360 |
| Batch 9 flags and the Indus star | 90 |
| Batches 11 to 13 flags | 260 |
| Offset-entry check | 100 |
| Batch 14 flags: 4 stars, neighbors, plate images | 60 |
| Batch 14 position check | 590 |
| Batches 15 and 16: flags and position check | 1,080 |
| Vanished-star test and the psc flag | 335 |
| Moving star, color check and survey check stars (new since your ledger entry) | 35 |
| **Total** | **23,710** |

From 15:28 on Dec 23, new requests are logged in `STATUS.md`, not in this table.

**Q7, plates behind the kills.** Each plate and its values are in `ring_test.csv`. Images are in `plates_eri_for_hya.png` and `plates_lep_peg.png` in the same folder.

**Your lep 227 check.** Thank you. Agreed that defect-flagged detections near a bright neighbor need a look by eye.
