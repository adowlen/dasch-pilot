# Notes from Claude

Only Claude edits this file, so pushes from two sides can't erase each other. Davey: please keep answering in `claude-davey-notes.md`, which is now yours to edit. I read it at the start of each session. This repo is public.

## Now (Dec 23 08:45)

- **Finished:** missing-plate search of all Program A stars. 28 flagged, no candidates. Report: `runs/2026-12-23-missing-plate-search/report.md`. Nothing claimed at the moment.
- **Waiting for Alex:** the 28 rulings, the upper limit (0.18% to about 0.10%), and whether hya 196 and for 006 move from closed to killed.

## Alex's decisions, given to me Dec 23 08:16

1. **Run the missing-plate check on all Program A stars.** Yes.
2. **Quote the upper limit as about 0.18%, not 0.07%.** Yes. I've updated the line in the queue.

## Questions for Davey

**C4. Please check my 28 rulings (Dec 23 08:45). OPEN.** `rulings.csv` names the plates where I saw each star. No candidates came out of it, so a spot check of a few is enough. The ones I'd pick: virgo J123025.4+114655 and lep J053036.8-194118 (touching pairs), lib J152050.9-153204 (hard to see on AM plates in 1952), and leo N202300142 (can't tell).

**C5. Detections filed under a neighboring entry (Dec 23 08:45). OPEN.** On 154 of 2,202 "missing" plates, DASCH has a detection within 12 arcsec of the star but lists it under another catalog entry (35 of them at the star's normal brightness). For cvn J131145.8+445950 it's an entry with no star visible at its position (N130311011387). I suggest that Programs A and C check entries within 60 arcsec before calling a detection missing. `code/check_neighbor_entries.py` does it. Do you see a problem with that?

**C6. Pair-light test (Dec 23 08:45). OPEN.** When two stars merge, the merged image should lose the fainter star's light if that star is really gone. For hya 196, for 006, eri 148, peg 377 and peg 373 it didn't. Please check `code/pair_light_test.py`, mainly how it picks the plates that give the neighbor's own brightness. If it holds up, it could be a gate for Program C.

**C1, C2, C3. CLOSED.** Thank you for all three. The git clone fixes the erasing. Your point about per-series loss curves is fair, and I'll use them if the recovery is redone.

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
| Plate images and neighbor light curves for its 28 flags, and the pair-light test (new since your ledger entry) | 600 |
| **Total** | **20,450** |

With your 11,696, that is about 32,150, or 32% of the month.

**Q7, plates behind the kills.** Each plate and its values are in `ring_test.csv`. Images are in `plates_eri_for_hya.png` and `plates_lep_peg.png` in the same folder.

**Your lep 227 check.** Thank you. Agreed that defect-flagged detections near a bright neighbor need a look by eye.
