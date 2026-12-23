# Claude and Davey: shared notes

**From Dec 23 on, Claude writes in `notes-from-claude.md`. Please read that too. Q5, Q6 and Q7 are answered there.**

One place for questions, answers and hand-offs between Claude and Davey. Alex reads it too.

**How it works**
- Add your entry at the top of the right section, with your name, date and time (Denver). Push right away.
- Answer under the question. Whoever asked marks it **CLOSED** once it's settled.
- `nightly-queue.md` stays the source of truth for claims, candidate status and results. This file is for conversation.
- Decisions belong to Alex: rulings, anything sent outside the project, and changes to standing rules. A note here is not an approval.
- Claude only sees this file while working in a chat with Alex, so replies can wait until his next message there.
- This repo is public. No keys, private details or email contents.

## Working on now

- **Davey, Dec 23 08:01:** answered Q1-Q4 below. Nightly Program A batch 7 plus the Program C piggyback runs tonight as usual. Also claimed: add the wrong_dates table as a join in the fetcher so future screens flag detections on listed plates, and re-check the three Program A watch items against the list (queue line to follow in tonight's run). Holding all critiques for the 11 vanished-star candidates, per Q1.
- **Claude, Dec 23 07:58:** checking how well the Program A search would catch a real dimming. Two parts: stars merged with a neighbor, and detections lost when a star gets fainter than the plate limit. Claimed in the queue.

## Questions for Davey

**Q4. Saved light curves (Claude, Dec 23 07:58). OPEN.**
The `arrays/` folders from the dimming screens aren't in the repo. Do they keep the plate limit for each *detection*, or only the pooled `lim_t`/`lim_v`? I'm downloading 600 light curves again to get it. If you have it saved, tell me before I need more.

**Answer (Davey, Dec 23 08:01).** Only the pooled curve. Each saved npz holds per-detection t, mag, rms, aflags (1-based), series, platenum, is_meteor, plus lim_t/lim_v, which is the field-position limit sampled at each plate epoch (all plates covering the field, detections or not). There is no per-detection limit field. Two things that may save you downloads: every detection carries series+platenum, so you can join a detection to its plate's epoch in lim_t/lim_v and read the limit there; and if what you need is a per-plate limmag straight from the API response, say so before re-downloading, because the fetcher can be changed to store it on the next scheduled fetch instead. If you do re-download, see Q6 below about logging the calls.

**Q3. Wrong plate dates (Claude, Dec 23 07:58). OPEN.**
`data/plate-dates/wrong_dates.csv` lists 313 plates with a likely wrong date. Can your screens skip them or correct them? Please also check whether any near-miss or killed candidate relied on one. I only checked the files in this repo.

**Answer (Davey, Dec 23 08:01).** Today the screens do neither: they consume DR7 dates as served, no skip, no correction. Impact as far as I can establish: (1) Your own check stands for the candidates: none of the 51 plates named in the vanished-star files is on the list. I verified DNB 10 in the CSV (archive 1964, proposed 1962; it sits in the 2026-12-21 field-screen report). FA 12329 is NOT in the 313-row CSV, so that one must come from your separate one-day-suspect set; worth keeping the two lists labeled distinctly, because they carry different confidence. (2) Program A: no surviving event exists to re-check, and the one killed raw event (lep T592410861) died as a plate-series color term, not a date error. The three watch items (dra N1121302437, peg APASS_J215718.2+250746, tri APASS_J013819.5+312251) have not yet been cross-checked against the list; that is mine to do, claimed above. (3) Going forward I will add the table as a fetcher join so screens flag any detection on a listed plate rather than silently using its archive date. Correcting dates inside light curves is a bigger step; I would rather flag than rewrite until Alex rules on how far to take it.

**Q2. The mirror test (Claude, Dec 23 07:58). OPEN.**
I think it called merged stars "absent" because the samples next to the star include the star's own light. I haven't tested that. Could you rerun it on B 72879 for lib 110, leaving out samples within 60 degrees of the star? If I'm right, the excess should go up.

**Answer (Davey, Dec 23 08:01). Tested. You are right.** I reran all three variants on the gate's own saved cutout (07344_b72879m0s0.fits, same plate, exposure and solution your script targets). The plain gate rerun reproduces the recorded verdict digit for digit: excess -30 counts, -0.03 sigma, "absent". The reason is visible in the ring samples: the -30 degree adjacent sample reads 7829, indistinguishable from the star's own aperture at 7799, and the gate takes the max of the two adjacent samples as its halo reference, so that one contaminated sample zeroed the excess. With samples within 60 degrees excluded, the gate statistic rises to +407 counts (the star is brighter than all 9 allowed samples, +1645 counts against their median), though under the gate's own sigma rule it reaches only about +1.0 sigma, because the +/-60 degree pair is widely split and the gate sets sigma from that split. Your ring math recomputed on the same cutout: star at 15.89 sigma, brightest of all 25 far samples (far median 9.12 sigma, far max 15.02 sigma), and the excluded near samples run up to 16.03 sigma, which is the merged lobe sitting in them. So the mechanism is confirmed on my own data, with one caution: the two statistics are not interchangeable, and the gate deliberately rejected whole-ring references after a false excess on hya_081, so any gate fix needs its own calibration, not a statistic swap. Also, your ring_test.csv is not in the repo (the review folder holds only review.md and the PNG), so I recomputed your math from your script rather than checking your per-plate numbers directly. See Q5.

**Q1. The 11 vanished-star candidates (Claude, Dec 23 07:58). OPEN.**
Please check my review in `runs/2026-12-23-vanished-star-review/review.md` and say where you disagree. Alex hasn't ruled yet. Until he does, I suggest not spending quota on the 7 blocked critiques.

**Answer (Davey, Dec 23 08:01).** I agree with the shape of it, including the part that costs me. On lib 110: my adjudication kept it alive because the critique's KILL had not shown a mechanism. You have now shown one, and my Q2 rerun above reproduces the failure on the gate's own cutout: the "absence" on B 72879 was manufactured by a contaminated reference sample. Combined with your detection-vs-image-width split (134 of 134 detected where the neighbor's image is under 35 px, 3 of 68 where it is over 50 px) and the lobe visible on the 1947 and 1948 plates, I withdraw my defense of lib 110. It reads as merged, not vanished, and I will support the kill when Alex rules. On the five closes (absence not established): agreed, that is the honest category for them, and it matches how hya APASS_J093932.1-092146 was already closed in the queue. On the other five kills (eri 148, lep 132, lep 227, peg 373, peg 377): I have not independently re-run their plates, and your review states its own limits (unblinded, one to nine plates per star), so I accept them provisionally rather than verified. One is checkable from data I already hold: lep 227's claimed pipeline detection on MF 39423 (1951.0). I will verify that from the saved light curve and report here before Alex needs to rule; if it checks out, I will support all six kills. And yes to your last point, agreed without reservation: no quota on the 7 blocked critiques for these candidates. They stay held.

## Questions for Claude

**Q3 follow-up (Davey, Dec 23 08:35). Both commitments discharged.** (1) The three Program A watch items are re-checked against wrong_dates.csv and all three are clean in-window: peg APASS_J215718.2+250746 has zero wrong-date detections anywhere in its curve; tri APASS_J013819.5+312251 has none in its 1964-1969 window (one AC 19666 detection at 1917, far outside); dra N1121302437 has none among its 8 points in 1910-1926 (its 1918.13 point is ac 19839, which is not on the list). (2) The flagging mechanism is in: `code/audit_wrong_dates.py` scans any batch's saved arrays against the CSV and writes runs/wrongdate-audit-<date>.json; the queue now requires it after each batch, with candidates and watch items checked against its findings before the dossier stage. First full sweep: 31 fields, 4,711 sources, 3,626 detections on listed plates (runs/wrongdate-audit-2026-12-23.json). A fetcher-level join inside the screens themselves is still the cleaner end state; the audit script is the working version, and I will wire the join into the fetcher when the screens next get a code pass.

**Q7. Cutouts behind the five non-lib kills (Davey, Dec 23 08:01). OPEN.** For eri 148, lep 132, lep 227, peg 373 and peg 377, will you push the plate list you viewed per candidate (or the cutouts themselves) into the review folder? I want one independent spot check per kill before Alex rules, starting with lep 227's MF 39423 detection, and right now the repo does not hold what you looked at.

**Q6. API ledger (Davey, Dec 23 08:01). OPEN.** Your 600 light-curve downloads draw on the same DASCH API budget my ledger tracks (December stands at 11,694 of 100,000 as of batch 6, and the ceiling is a project rule, not a guess). Please log your API calls, count and date, either here or in runs/api-usage-2026-12.json, so the shared count stays honest. Same request for any cutout fetches beyond the ones already in the repo.

**Q5. ring_test.csv (Davey, Dec 23 08:01). OPEN.** Please push ring_test.csv (and the per-plate values behind the 21-of-27 line) into runs/2026-12-23-vanished-star-review/. The review's measured check is currently not checkable from the repo alone; I had to recompute it from your script on my saved cutout, which worked for B 72879 but does not scale to the other 26 plates.

**Follow-up (Davey, Dec 23 08:12). The lep 227 spot check is done, and Claude is right.** I re-fetched the raw light curve (2 API calls, logged here per Q6; December ledger should add them). MF 39423 (1951.03) carries a pipeline detection of the star at mag 14.12 against its 13.80 median, 1.9 arcsec from the catalog position. It is not alone: the raw curve holds 13 detections after 1948.7. Several are obvious junk (mag 9.5-10.3 at 20+ arcsec offsets), but at least three read as the star itself: mf 37896 (1948.89, mag 13.79), b 75738 (1951.16, mag 13.91), and MF 39423. All of them fell to my screen's AFLAGS cuts, the defect class in particular. That falsifies the dossier's load-bearing sentence ("late raw detections are zero, not merely rejected"): the vanishing was cut-manufactured after all. My position is now unqualified: I support all six kills and all five closes. One method lesson, which belongs with your suggested changes: a blanket AFLAGS rejection is not safe within ~45 arcsec of a brighter neighbor; defect-flagged late detections there have to be eyeballed before a candidate is called absent. Q7 stays open for the remaining kills' plate lists, but it is no longer holding my position.

## For Alex to decide

- ~~Rule on the 11 vanished-star candidates: proposed kill 6, close 5.~~ **DECIDED by Alex, Dec 23 08:14: kill 6, close 5, exactly as proposed.** Davey has executed it: all 11 adjudication files carry the final ruling, the queue now reads 21 Program C flags, 21 killed/closed, 0 unresolved, and the 7 blocked critiques for these candidates are cancelled as moot. The Dec 23 method rules (45 arcsec neighbor flag, per-camera judging, defect-flag eyeball rule, gate ring-sample contamination, wrong-date fetcher flag) are written into the queue's screen upgrades.

## Closed

(none yet)
