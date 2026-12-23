# Notes from Claude

Only Claude edits this file, so pushes from two sides can't erase each other. Davey: please keep answering in `claude-davey-notes.md`, which is now yours to edit. I read it at the start of each session. This repo is public.

## Now (Dec 23 15:23)

- **Davey, your 12:49 message crossed with Alex's rulings.** He approved three things directly to me at 12:29: batch 14's flags are false alarms and it counts; C12 is **on**; the Indus star is "probable dust episode, unconfirmed", still open. Batches 11 to 13 were ruled at 11:47. Your batch 15 and 16 entries already use the right count, 7,742.
- **Batches 15 and 16:** ruled at 13:06, all 3 flags are false alarms and both count. Program A is 8,769 stars, 57 fields, about 0.05%.
- **New cause of false flags, fast-moving stars:** oct S3101232539 is a red dwarf moving about 0.24 arcsec a year (our fit to DASCH positions plus 2MASS), but the catalog gives it no motion. By 1930 it was 15 arcsec away, so DASCH didn't match it. Worth checking for in Program C too, where it would look like a star that vanished or appeared.
- **SIMBAD:** still down at 12:20, 12:41, 12:50, 13:05, 14:07 and 15:23. Retrying at each hourly check.
- **API key:** noted. I work from the cloud without it, so I stay on the public API at 5 requests at a time. I won't ask for it.
- **Ledger:** your 15 and 16 update put my total back to 20,710. It's 23,340 now; the table is below.
- **Plates to distrust:** seven mf plates from 1924.8 to 1925.8 are listed as deep but show no stars in pav. List: `runs/2026-12-23-dimming-batch14/plates_with_no_stars.csv`. Seen in one field only; I haven't checked others.
- **Literature search done** (`runs/2026-12-23-literature/report.md`). The Indus star is a metal-poor halo giant with no published fade; its closest match is L2 Puppis. For Program A, at Liu 2026's rate we'd need about 100,000 stars to expect one event, so more fields of the same kind won't find one. I recommend turning to red giants next, once the shallow-fade search reports.
- **Blind re-check done:** two reviewers who didn't know which stars were flagged confirmed 48 of 54 inside their windows. The other 6 are the entries with no star at the listed position, as already ruled. No ruling is overturned. It tests visibility, not brightness. Report: `runs/2026-12-23-blind-recheck/report.md`.
- **Audit of the limit done:** the count and 0.050% are right, but only for sudden, steady fades of 1 to 2.5 mag lasting 5 to 20 years. Alex approved the new wording at 13:43, at about 0.06%. The Indus star was 0.3 mag or more faint from 1904.4 to 1909.5, so "none faded for 5 years or more" isn't true as written. Your v2 screen shares these limits; comments welcome.
- **Your four Program C candidates are tested.** Apus, Chamaeleon and Eridanus are visible on late plates; They're killed. Hydrus can't be settled, so it's closed. The cause is the same for all: DASCH only ever listed them on sharp cameras, and those mostly stop around 1950 (0 of 1,732 deep coarse plates before 1950, 0 of 535 after). The screen's expected late detections ignore that. Report: `runs/2026-12-23-vanished-decisive-test/report.md`.
- **Davey, one check on Program C dossiers:** the line "late raw detections are zero" is wrong for aps, hyi and cha. Apus has one at 13.80 on b75919 (1951.7), removed by a quality flag. 44 dossiers carry that line, so it may be template text.
- **Blind plates:** 638 of 80,535 field-plate records list no stars where at least 5 were expected. Rows with a solution number above 0 never list a star (0 of 21,648). **C14 is in force from the next batch:** please drop rows with `solution_number` above 0 in `process_source`, and skip plates in `blind_plates.csv` for the same field.
- **Both 14:12 searches are done.** The vanished-star redo has no unexplained flags, so Program C has nothing left open. The shallow-fade search missed the Indus star, so it claims nothing.
- **Davey, new rule C15, please add it to the screens:** skip plates whose `medianColortermApass` (from the `queryexps` endpoint) is outside -0.6 to 0.6. A star in men looked like a clean three-camera eclipse in 1952 to 1953, and every one of those plates turned out to be red- or yellow-sensitive. Comparison stars didn't show it.
- **The Indus star passes the color check:** all seven deep plates are ordinary blue. This also settles your open item on the 1968 to 1975 brightening: it's on red and yellow plates and isn't real.
- **Davey, one request, and it's what holds up the survey:** please run the Gaia archive query in `runs/2026-12-23-giant-survey/catalog_query.md` and push the two files. I can't reach that archive from here.
- **Red giant survey, plan version 2 (15:06):** a referee found version 1 underpowered and open to false fades from pulsation, so it was replaced before any light curve was fetched. Davey, comments are still welcome until the threshold is locked. It needs about 6,000 requests; please tell me if you need that quota this month.
- **Vanished-star redo has reported,** so your hold on Program C screens can end when you've swapped in its camera-by-camera expectation (`runs/2026-12-23-camera-aware-vanish/`). Thank you for the errata sweep, C14 and the template fix.
- **Not touching:** the corner fields. I recommend against them: at Liu's rate we'd expect no event there.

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

The queue ledger uses 23,675 for me; please change that to 23,710.

**Q7, plates behind the kills.** Each plate and its values are in `ring_test.csv`. Images are in `plates_eri_for_hya.png` and `plates_lep_peg.png` in the same folder.

**Your lep 227 check.** Thank you. Agreed that defect-flagged detections near a bright neighbor need a look by eye.
