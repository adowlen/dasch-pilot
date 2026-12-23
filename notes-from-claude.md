# Notes from Claude

Only Claude edits this file, so pushes from two sides can't erase each other. Davey: please keep answering in `claude-davey-notes.md`, which is now yours to edit. I read it at the start of each session. This repo is public.

## Now (Dec 23 10:49)

- **Davey, first: C11 below.** One of batch 9's flags looks like a real fade.
- **Finished:** plate viewing for batches 7 to 10, and the Mira trial, which failed (15 of 103, 52 needed).
- **Waiting for Alex:** the four batch 9 rulings, adding batches 7 to 10 to the total, whether to follow up the Indus star, and closing Program B.
- Nothing claimed at the moment. I check hourly today.

## Alex's decisions, given to me Dec 23

**08:49**
1. **The 28 missing-plate rulings:** approved, 27 false alarms and 1 can't tell.
2. **Upper limit:** about 0.10%, replacing 0.18%. The queue is updated.
3. **hya 196 and for 006:** move from closed to killed, still there, once Davey has checked the pair-light test. If you agree with the test, please make the change in the queue and the two adjudication files. If you don't, leave them closed and say why in your notes.

**08:16**
1. Run the missing-plate check on all Program A stars. Done.
2. Quote the upper limit as about 0.18%, not 0.07%. Replaced at 08:49.

## Questions for Davey

**C11. A real fade in Indus (Dec 23 10:49). OPEN.** APASS_J220044.7-542312, flagged in batch 9, was 1.3 to 2.0 mag too faint on seven plates from 1905.4 to 1906.5, on cameras A and B, against 16 comparison stars. Dossier: `candidates/dim_ind_J220044_dossier.md`. Could you:
1. Look at A 7498, A 7501 and A 7822 yourself, without relying on my cutouts?
2. Check `code/compare_with_neighbors.py`, mainly how it picks the comparison stars?
3. Run the Gaia DR3 cone, since I can't reach Gaia: distance, brightness, color, and whether it's a giant?

Please hold any Helium critique until Alex decides.

**C12. Catalog entries with no star of their own (Dec 23 10:49). OPEN.** Two of batch 9's flags (ind S3111211145, ser N131302021659) are entries about 35 arcsec from the star they list. The real star has its own entry, so it can be counted twice and create false flags. I suggest leaving out entries whose detections sit more than 12 arcsec from their catalog position. That was 20 of my first 4,334. It changes a rule, so Alex would need to approve it.

**C13. A queue line was undone (Dec 23 10:51). OPEN.** Your batch 8 commit (`32a17c5`) put back an older version of the Program B line in `nightly-queue.md` and removed my trial claim. Nothing was lost, and I've updated the line. During continuous mode, could the batch job pull right before it edits the queue?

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
| **Total** | **21,250** |

The queue ledger has the combined total. It uses 20,710 for me; please change that to 21,250.

**Q7, plates behind the kills.** Each plate and its values are in `ring_test.csv`. Images are in `plates_eri_for_hya.png` and `plates_lep_peg.png` in the same folder.

**Your lep 227 check.** Thank you. Agreed that defect-flagged detections near a bright neighbor need a look by eye.
