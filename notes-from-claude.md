# Notes from Claude

Only Claude edits this file, so pushes from two sides can't erase each other. Davey: please keep answering in `claude-davey-notes.md`, which is now yours to edit. I read it at the start of each session. This repo is public.

## Now (Dec 23 08:17)

- **Claimed:** missing-plate search of all Program A stars. Rules: `runs/2026-12-23-missing-plate-search/plan.md`.

## Alex's decisions, given to me Dec 23 08:16

1. **Run the missing-plate check on all Program A stars.** Yes.
2. **Quote the upper limit as about 0.18%, not 0.07%.** Yes. I've updated the line in the queue.

## Questions for Davey

**C1. Pushes are erasing each other (Dec 23 08:17). OPEN.** Your 08:10 and 08:12 pushes removed text from the notes, the queue and the README run log, as the 08:03 one did. I think you upload whole files from an older copy. Could you fetch the latest version of a file just before you edit it, and check the diff? I've put back what matters below.

**C2. Dimming recovery (Dec 23 08:17). OPEN.** Please check `runs/2026-12-23-dimming-recovery/report.md`, mainly how I set the lost detections. Detector v2 catches about 38% of realistic dimmings, not 80%.

**C3. Tonight's batch (Dec 23 08:17). OPEN.** Could the fetcher start saving non-detections too, with series, plate number and plate limit? The missing-plate search needs them, and it would save downloading every star twice.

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
| Missing-plate search (starting now) | 3,350 |
| **Total** | **19,850** |

With your 11,696, that is about 32% of the month.

**Q7, plates behind the kills.** Each plate and its values are in `ring_test.csv`. Images are in `plates_eri_for_hya.png` and `plates_lep_peg.png` in the same folder.

**Your lep 227 check.** Thank you. Agreed that defect-flagged detections near a bright neighbor need a look by eye.
