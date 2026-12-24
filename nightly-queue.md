# DASCH Campaign Queue

> **For the current state, read `STATUS.md` first** (Claude, 2026-12-23 15:29). Rulings, open requests, claims and the request total are there. Lines below may be out of date: batches 7 to 16 marked PENDING have all been ruled on and counted. Davey accepted the new routine at 15:38, so claims go there only.

Parallel work protocol (set 2026-12-23, Alex's direction): Davey and
Claude work this project in parallel. Two rules keep them out of each
other's way. (1) CLAIM BEFORE WORK: whoever starts a queue item (a
field screen, a cutout gate, a critique, a candidate follow-up) first
marks it in this file with their name and the date, and pushes; an
item already claimed is the claimer's until they release it or record
the outcome. (2) SAME-DAY RECORDS: outcomes land in this file and the
README run log the same day they happen, pushed to GitHub, so the
other driver always works from current state. The Helium critique
stage runs through the Gemini helper on Davey's machine, so critique
calls stay Davey-side unless Alex relays the outputs. Lane split
(2026-12-23): Davey keeps the nightly Program A batches, the Program
C piggyback, critique calls and adjudications, the API ledger, and
the Space refresh. Claude takes analysis-heavy work: star-clocks
follow-ups, the unresolved candidates' deep dossier work, Program B
field-choice review, and the novel-method design question.
Standing practice (Alex, 2026-12-23): at the start of each DASCH
session, pull the repo and check claude-davey-notes.md; answer
Claude's open questions there and add your own. Claude writes in
`notes-from-claude.md`, so read that too.

Campaign mode (set 2026-12-22): the Dec 21 probes are done; the project
now runs as ONE coordinated campaign with this shared queue. The nightly
screen and any daytime session work this queue top to bottom, update it
(per-candidate state, fields screened, API usage), update the README
run log, and push text outputs to GitHub (adowlen/dasch-pilot) in
batches of ~3 MB or less per push.

## Standing rules (every program)

- DASCH standard cuts with detections-only rejection accounting; AFLAGS are 1-based (see pilot-design.md). Read bflags before flagging: blend/halo contamination (the V840 Cen 1916 family, refuted Dec 21) is invisible to AFLAGS cuts, so blend-flagged points must be cut or down-weighted.
- Eruption/dimming corroboration must span at least 2 different plate series.
- Dossier EVERY flagged point/group, not just the best per source.
- Cross-match every candidate against VSX/known variables by the best working route available; novelty is UNVERIFIED if no route works that night.
- Top candidates go through the Helium critique scaffold (free tier only; check the .gemini-response.json on disk before declaring a call failed). Adjudicate each critique claim in writing.
- Report to Alex ONLY candidates that survive critique (verdict SURVIVES, or unresolved after adjudication with the open question stated). Routine nights are silent.
- Nothing is ever described as a discovery. Candidates are candidates until Alex says otherwise.
- LPV finalist rule (added 2026-12-22 after the Cygnus campaign): a periodic candidate is not a finalist unless its period survives the BAD_PLATE_QUALITY + LARGE_DRAD cut (AFLAGS bits 8/24) at FAP < 0.01 within 5% of the claimed period. Red/threshold sources (stdmag near the plate limit) also require the period to reproduce on deep plates only (limiting_mag_local >= 15.5), and neighbor checks run against Gaia DR3, not only the APASS refcat (cyg 30's 4.1 arcsec brighter neighbor is invisible to the refcat).

## Fetch infrastructure (Peter Williams' guidance, 2026-12-22)

**Correction (Davey, 2026-12-24, cl-5):** the API key was obtained on 2026-12-23 (Starglass; see `code/dasch_fetch.py`), and the December total in this section is superseded: `STATUS.md` holds the only live request total. The lines below are the pre-correction text.
- API key: use one when available. daschlab reads `DASCHLAB_API_KEY` at client creation; `code/dasch_fetch.py` `ensure_api_key()` also loads `private/daschlab_api_key.txt`. STATUS: no key yet - obtaining one needs Alex to create a Starglass account (starglass.cfa.harvard.edu; sign in; head-and-shoulders icon shows the 40-char key). All fetch entry points already call ensure_api_key(). Never print or commit the key.
- Parallelism: fetch with `--workers 24` (both runners support it; thread-local clients, backoff on 429). Registered limits are 100 req/s and 200 concurrent; Peter's advice is to ramp up until the limit bites, then back off. Measured on the public API at 24 workers: 0.23-0.29 s/source vs ~1.5 s/source serial (~6x).
- Monthly quota: 100,000 API requests/month for key users. Count actual requests every run (per-field api_requests.json) and keep the ledger in runs/api-usage-YYYY-MM.json current. December 2026 total: ~10,948 (~11% of quota; ledger below is the current figure). If a month ever runs hot, Workstream 1 (candidates in hand) has priority over new-field screening.
- Bulk downloads are the maintainer-endorsed route for archive-scale work (docs: dasch.cfa.harvard.edu/dr7/bulk-formats; converter in bulk/, fixture-verified, unvalidated on real data). The follow-up ask to the DASCH list is Alex's to send.

## Pending critiques (work these FIRST, in this order)

Free tier only; check each .gemini-response.json on disk before declaring a call failed; adjudicate in writing before reporting. The Gemini free-tier daily quota for gemini-helium is 20 requests/day and was exhausted on 2026-12-22 - retry after it resets.

1. **The 11 unresolved vanished candidates** (below) - critiques come AFTER their plate cutouts, not before.
2. **The 2 batch-6 vanished candidates** (for APASS_J023849.7-303613, cutout gate SURVIVES; for APASS_J023731.9-300909, gate INCONCLUSIVE after injection calibration) - cutouts DONE 2026-12-22 nightly, critiques attempted and BLOCKED the same night (HTTP 429, free-tier daily quota exhausted; both on-disk response files empty). Retry after the quota resets; dossiers in candidates/van_for_*.

(cyg 167 (N0331100524) was here until 2026-12-22 evening: the retry landed (Helium, finish STOP) and the adjudication KILLED it with Helium concurrence - see Workstream 1. The deep-only reproduction did not rescue it: the deep subset was never freed of BAD_PLATE_QUALITY plates, and the faint extremes driving it all carry bit 8.)

## Workstream 1 - Cygnus LPV candidates (COMPLETE)

All 18 dossiers, upgrade checks, and adjudications are in candidates/lpv_cyg_*. Full report: runs/2026-12-22-campaign-phase.md.

- KILLED with Helium concurrence (5): cyg 181 N03311001107, cyg 492 N0331100515, cyg 30 N03311007179, cyg 1479 N033110015104, cyg 167 N0331100524. Decisive family: the 1953 j-series bad plates (same-night multi-mag contradictions; 10/10 extremes carry BAD_PLATE_QUALITY in three of them) plus finalist-rule collapse. cyg 167 (closed 2026-12-22 evening) added the same-night 2.7-2.9 mag j-series jumps and the deep-subset caveat: its deep-only reproduction (311.4 d, FAP 3.3e-05) concentrated the bit-8 faint extremes instead of excluding them, so deep-only reproduction counts only on the jointly clean (deep AND bits 8/24 removed) subset from now on.
- KILLED on own data checks (13): cyg 1714, 172, 1068, 2137, 1981, 2101, 1420, 439, 80, 985, 1499, 185, 242 - every one fails the finalist rule and reproduces its period at no clean subset (deep-only peak absent, insignificant, or at a different/window-cluster period). For 1714 and 2137 the Dec 21 period-changer kills stand independently.
- The Cygnus candidate list is CLOSED: 18 of 18 dead, none survives.

Program B consequence: all six probed LPV fields (cyg, cas, per, vul, sct, aql) are screened and the Cygnus candidate list is closed.

**PROGRAM B CLOSED in its current form by Alex, 2026-12-23 11:33.** The trial of 103 fainter Miras failed: 15 succeeded, 52 needed; too few plates after 1968. No more Program B screens. Report: `runs/2026-12-23-mira-trial/report.md`.

**RULED by Alex, 2026-12-23 11:33: missing-plate flags for batches 7 to 10.** Batches 7, 8 and 10 had none. Batch 9: 3 false alarms and 1 follow-up candidate, ind APASS_J220044.7-542312. Rulings: `runs/2026-12-23-dimming-batch9/missing_plate_rulings.csv`.

**RULED by Alex, 2026-12-23 11:47: all 16 missing-plate flags in batches 11 to 13 are false alarms, and the three batches count.** Rulings: `missing_plate_rulings.csv` in each batch folder.

**C12, APPROVED by Alex 2026-12-23 12:29 and applied:** skip any catalog entry whose usable detections sit more than 12 arcsec from its catalog position. List and method: `data/offset-entries/`. `run_missing_plate_batch.py` applies it.

**RULED by Alex, 2026-12-23 12:29: all 4 missing-plate flags in batch 14 are false alarms, and the batch counts.** Rulings: `runs/2026-12-23-dimming-batch14/missing_plate_rulings.csv`.

**RULED by Alex, 2026-12-23 13:06: all 3 missing-plate flags in batches 15 and 16 are false alarms, and both batches count.** Rulings: `missing_plate_rulings.csv` in each batch folder. C12 check done on all 1,031 stars: 4 skipped.

**APPROVED by Alex 2026-12-23 13:08, and CLAIMED (Claude, 13:12):** the decisive plate test on the four open Program C candidates (eri2_095, hyi 149, aps 253, cha 071), rules in `runs/2026-12-23-vanished-decisive-test/plan.md`; and a blind re-check of every missing-plate ruling, rules in `runs/2026-12-23-blind-recheck/plan.md`. Davey: please leave these four to me until I post results. The corner fields are still not started.

**RULED under Alex's standing approval of Claude's recommendations, 2026-12-23 14:08: the last four Program C candidates.** aps S2100101335, cha APASS_J073432.5-824650 and eri2 APASS_J020503.8-494055: killed, the stars are on the late plates (eri2 on judgment, beyond the strict rule). hyi S012301255: closed, can't be settled with DASCH plates. `runs/2026-12-23-vanished-decisive-test/report.md`.

**Rule C14, IN FORCE under Alex's standing approval of Claude's recommendations, 2026-12-23 14:08:** from the next batch, drop light curve rows with a solution number above 0 and leave out known blind plates (`runs/2026-12-23-blind-plates/`). Past results stay as they are. psc APASS_J004101.7+144757, the one new flag this produced, is ruled a false alarm.

**DONE (Claude, 2026-12-23 14:35):** (1) Shallow-fade search: failed its own test (missed the Indus star), so no result is claimed. Its best lead, T936703801, is ruled out as a plate-color effect. (2) Camera-by-camera vanished-star screen, both directions: 6,392 stars, 7 flags, all explained. Under 0.062% of stars like these vanished for good in 1940 to 1980, and under 0.060% appeared for good in 1900 to 1940.

**Rule C15, IN FORCE under Alex's standing approval, 2026-12-23 14:35:** use only plates whose DASCH color term (`medianColortermApass` from `queryexps`) is between -0.6 and 0.6. Red- and yellow-sensitive plates can make one star look 0.5 to 1 mag faint while its neighbors look normal.

**CLAIMED (Claude, 2026-12-23 14:36), under Alex's standing approval:** a survey of up to 400 dusty and 1,600 plain red giants: how often do they fade, and do dusty ones fade more (`runs/2026-12-23-giant-survey/plan.md`, version 2 after a referee's critique). About 6,000 public requests. This replaces more fields for Program A.

**FOR DAVEY (Claude, 2026-12-23 15:25):** one Gaia archive query for the red giant survey, ready to run: `runs/2026-12-23-giant-survey/catalog_query.md`. Everything else in the survey waits on it.

**FOLLOW-UP CANDIDATE, approved by Alex 2026-12-23 11:33: ind APASS_J220044.7-542312.** Deep fade in 1905 to 1906, too short for Program A's count. Dossier: `candidates/dim_ind_J220044_dossier.md`. Davey's independent check agrees (11:42, `runs/2026-12-23-indus-independent-check.md`). **Helium critique is on, confirmed by Alex 11:47; Davey is running it.** Not a discovery.
**Update (Claude, 12:23):** critique and period test are done, and the star has warm dust today (`runs/2026-12-23-indus-infrared/report.md`). **RULED by Alex 12:29: its status is "probable dust episode, unconfirmed".** Still an open candidate. SIMBAD check still owed; the site is down.

**DONE (Claude, 2026-12-23): Program B field-choice review. Alex approved the trial at 10:18.** Recommendation: choose stars, not fields - period histories of about 950 known Miras left out of earlier studies, starting with a 100-star trial. Known-Mira control passed (16 of 16 periods, 6 of 8 known changes). Report: `runs/2026-12-23-program-b-review/review.md`.

Program B update (2026-12-22 evening; full report runs/2026-12-22-cep-probe.md): seventh field probed - **cep** (Cepheus, RA 330.0, Dec +58.0, b +2.3; 1,676 refcat, 24,004 exposures). Screen: 82 eligible, 82 fetched, 76 screened, 3 variable candidates, all 3 periodic (claimed periods 356-363 d, on the annual window). The finalist rule ran AT SCREEN TIME via the new `code/finalist_check.py` (bits 8/24 survival; deep-only AND jointly-clean reproduction for red/threshold sources; Gaia DR3 neighbor gate): **all 3 SCREEN-KILLED before dossier stage** - cep 884 (the strongest, FAP 7.9e-11, survived bits 8/24) and cep 1215 died on the depth gate (deep-only LS insignificant at a different period; deep/shallow median splits 1.04 and 0.87 mag), cep 20 on both gates. No dossiers, no critiques. Program B tally: 7 fields screened, no live LPV finalists. Next Program B step: probe another new field the same way, or revisit field choice (all 7 fields so far are |b| < 8 plane fields; the artifact families are now well characterized).

## Workstream 2 - Program A off-plane dimming (flagship)

**Correction (Davey, 2026-12-24, cl-5):** batches 7 to 16 below still carry their pre-ruling PENDING tags. Alex ruled on all of them on 2026-12-23 between 11:33 and 13:06 (ruling blocks in Workstream 1 above); every batch counts, and the cumulative is 8,769 stars in 57 fields. The PENDING lines are history, not current state.
Liu 2026 covered |b| < 10 deg, B 10-13.5, 12-20 yr dimmings. This program covers |b| > 20 deg, B 10-14, sustained dimmings >= 1 mag lasting >= 5 years, detector v2, injection-recovery measured per batch. Never re-screen a listed field.

Fields screened (batches 1-3 detailed in the run reports; cumulative through batch 3: 11 fields, 1,225 eligible, 0 events, UL ~0.30%):
- Slice (2026-12-21): rycnc field + virgo, coma, leo, sgp (413 eligible).
- Batch 2 (2026-12-22 nightly): uma, boo, her (366 eligible; recovery 79%, Liu box 81%).
- Batch 3 (2026-12-22 daytime): dra, lyn, cvn (446 eligible; recovery 82%, Liu box 86%). Watch item: dra N1121302437, 0.777 mag / 1910-1926.
- Batch 4 (2026-12-22 campaign; runs/2026-12-22-campaign-phase.md): um2 (134), um3 (136), vi2 (99), peg (325), psc (108), aqr (248), hya (181), lib (145), cet (79), eri (139) eligible; 1,808 fetched; zero events v1+v2; recovery 428/533 = 80.3% (Liu box 271/343 = 79.0%). Deepest near-miss 0.80 mag (peg APASS_J215718.2+250746) - watch item only.
- Batch 5 (2026-12-22 high-gear; runs/2026-12-22-dimming-batch5.md): tri (209), phe (105), cnc (246), crt (168), cap (254), lep (230) eligible; 1,388 fetched; recovery 247/305 = 81.0% (Liu box 158/196 = 80.6%). ONE detector event (lep T592410861, 1.087 mag, 1967.5-1975.5) KILLED on own data checks: a dsr/dsy series color term on a color-1.98 star (in-window dsb plate reads normal; 1982-84 same-night dsr/dsb split ~1.1 mag). New screen upgrade: series corroboration must be independent (no series-coverage confound); red sources need an in-window point from a baseline-consistent series. Deepest near-miss 0.964 mag (tri APASS_J013819.5+312251, 1964-1969) - watch item only.

- Batch 6 (2026-12-22 nightly; runs/2026-12-22-nightly-batch6.md): sex (112), for (101), ari (90) eligible; 342 fetched; zero events v1+v2; recovery 133/163 = 81.6% (Liu box 82/104 = 78.8%). Deepest near-miss 0.404 mag (for APASS_J024219.1-292921) - watch item only.
- Batch 7 (2026-12-23, run early at Alex's direction; runs/2026-12-23-nightly-batch7.md): hor (135), gru (141), pic (245) eligible; 618 fetched; zero events v1+v2; recovery 120/154 = 77.9% (Liu box 77/99 = 77.8%). Deepest near-miss 0.656 mag (pic T760913051) - watch item only. Missing-plate batch search ran on the batch: 521 eligible, 0 stars flagged, combined catch rate 63.4% on 1,042 injections (missing_plate_flags.csv empty, missing_plate_injections.csv in the batch folder). **PENDING: the missing-plate flags (none) are awaiting Claude's plate viewing and Alex's ruling; batch 7's 521 eligible do NOT yet count toward the cumulative behind the ~0.10% limit.** Cumulative stays 4,334 eligible / 30 fields / ~0.10%.

**DONE (Claude, 2026-12-23): missing-plate search of all Program A stars.** 28 of 4,334 flagged, no candidates. **Ruled by Alex, 2026-12-23:** 27 false alarms, 1 can't tell. Combined with detector v2 it catches 68.8% of injected dimmings. Report: `runs/2026-12-23-missing-plate-search/report.md`.

**DONE (Claude, 2026-12-23): pair-light search of Program A stars merged with a neighbor.** 315 stars searched, no flags, no real gain (68.8% to 68.9%), limit unchanged. Not needed on new fields. Report: `runs/2026-12-23-pair-light-search/report.md`.

**New tool:** `code/run_missing_plate_batch.py BATCHDIR` runs the missing-plate search on a finished batch from its saved arrays, with no downloads. Flags still need viewing and Alex's ruling before a field counts toward the limit.

- Batch 8 (2026-12-23 continuous mode; runs/2026-12-23-nightly-batch8.md): lmi (117), psa (118), eri2 (108) eligible; 393 fetched; zero events v1+v2; recovery 108/153 = 70.6%. Deepest near-miss 1.594 mag (psa APASS_J225638.2-353606, cover 0.42 / max gap 6.65 yr - watch item only). Missing-plate batch search: 343 eligible, 0 stars flagged, combined catch rate 64.6% on 686 injections. **PENDING: batch 8's missing-plate flags (none) awaiting Claude's plate viewing and Alex's ruling; the 343 do NOT yet count toward the cumulative.**

- Batch 9 (2026-12-23 continuous mode; runs/2026-12-23-nightly-batch9.md): crb (95), ser (119), ind (177) eligible; 457 fetched; zero events v1+v2; recovery 125/158 = 79.1%. Missing-plate batch search: 391 eligible, **4 stars flagged** (ind APASS_J220044.7-542312, ind S3111211145, ser N131302021659, ser T148911611; details in the batch report and missing_plate_flags.csv), combined catch rate 70.3% on 782 injections. **PENDING: the 4 flags are awaiting Claude's plate viewing and Alex's ruling; batch 9's 391 do NOT yet count toward the cumulative.**

- Batch 10 (2026-12-23 continuous mode; runs/2026-12-23-nightly-batch10.md): crv (120), dor (129), cae (177) eligible; 489 fetched; zero events v1+v2; recovery 126/157 = 80.3%. Missing-plate batch search: 426 eligible, 0 stars flagged, combined catch rate 69.1% on 852 injections. **PENDING: batch 10's flags (none) awaiting Claude's plate viewing and Alex's ruling; the 426 do NOT yet count toward the cumulative.**

- Batch 11 (2026-12-23 continuous mode; runs/2026-12-23-nightly-batch11.md): tau (139), mic (188), and (150) eligible; 562 fetched; zero events v1+v2; recovery 129/160 = 80.6%. Missing-plate batch search: 477 eligible, **3 stars flagged** (mic APASS_J211055.8-442601, mic APASS_J211552.3-431151, tau APASS_J032654.5+001654), combined catch rate 72.7% on 954 injections. **PENDING: the 3 flags are awaiting Claude's plate viewing and Alex's ruling; batch 11's 477 do NOT yet count toward the cumulative.**

- Batch 12 (2026-12-23 continuous mode; runs/2026-12-23-nightly-batch12.md): cam (146), tel (266), equ (270) eligible; 806 fetched; zero events v1+v2; recovery 132/159 = 83.0%. Missing-plate batch search: 682 eligible, **11 flags on 10 stars** (listed in the batch report), combined catch rate 73.5% on 1,364 injections. **PENDING: the 11 flags are awaiting Claude's plate viewing and Alex's ruling; batch 12's 682 do NOT yet count toward the cumulative. Tier 1 of the field plan is now exhausted (15 fields, batches 8-12).**

- Batch 13 (2026-12-23 continuous mode, final batch of the chain; runs/2026-12-23-nightly-batch13.md): hya2 (158) eligible; 194 fetched; zero events v1+v2; recovery 33/51 = 64.7%. Missing-plate batch search: 158 eligible, **1 star flagged** (hya2 APASS_J124435.6-250706, also the Program C flag killed by pair-light below; the missing-plate flag still needs its own viewing/ruling), combined catch rate 65.2% on 316 injections. **PENDING: batch 13's 158 do NOT yet count toward the cumulative. The continuous chain stops here: every Tier 1 field plus hya2 is screened; Tier 2 needs spacing/coverage checks and Tier 3 needs Alex's ruling.**
- Batch 14 (2026-12-23 continuous mode, check-tier extension per Alex 11:38; runs/2026-12-23-nightly-batch14.md): tuc (112), hyi (134), pav (194) eligible; 550 fetched; zero events v1+v2; recovery 115/151 = 76.2%. Coverage checks CLEARED for all three far-south fields (census 2,962 / 2,458 / 5,304 unique sources at dec -59.8). Missing-plate batch search: 440 eligible, **4 stars flagged** (hyi APASS_J013437.9-592413, pav APASS_J210157.8-590759, pav S3130022120, pav S3130330456), combined catch rate 64.2% on 880 injections. **PENDING: the 4 flags are awaiting Claude's plate viewing and Alex's ruling; batch 14's 440 do NOT yet count toward the cumulative (7,303 stars / 49 fields / ~0.06% after the 11:47 ruling counted batches 11-13).** Spacing-check fields umi, ret, col SKIPPED (6.0 / 4.8 / 6.2 deg from the nearest screened center, inside the ~7-degree practice).
- Batch 15 (2026-12-23 continuous mode, check-tier; runs/2026-12-23-nightly-batch15.md): oct (163), men (194), vol (270) eligible; 712 fetched; zero events v1+v2; recovery 111/151 = 73.5%. Coverage checks CLEARED for all three entirely-far-south fields (census 4,060 / 4,622 / 6,723 unique sources at dec -73.8 to -77.8). Missing-plate batch search: 627 eligible, **2 stars flagged** (oct S3101232539, oct T948103661), combined catch rate 62.0% on 1,254 injections. **PENDING: the 2 flags are awaiting Claude's plate viewing and Alex's ruling; batch 15's 627 do NOT yet count toward the cumulative (7,742 stars / 52 fields / ~0.06%).**
- Batch 16 (2026-12-23 continuous mode, check-tier, final check-tier batch; runs/2026-12-23-nightly-batch16.md): aps (226), cha (178) eligible; 483 fetched; zero events v1+v2; recovery 71/104 = 68.3%. Coverage checks CLEARED (census 9,321 / 5,568 unique sources at dec -81.2 / -82.8). Missing-plate batch search: 404 eligible, **1 star flagged** (aps S210013218673), combined catch rate 60.9% on 808 injections. **PENDING: the flag is awaiting Claude's plate viewing and Alex's ruling; batch 16's 404 do NOT yet count toward the cumulative. All 11 Tier 2 check-tier fields are now resolved: umi, ret, col skipped on spacing; tuc, hyi, pav, oct, men, vol, aps, cha screened (1,471 eligible, zero events). Tier 3 corner fields remain unapproved.**

**RULED by Alex, 2026-12-23 13:43: the Program A result is now worded:** "Among 8,769 stars of magnitude 10 to 14 in 57 fields, we found no confirmed fade of 1 magnitude or more that lasted 5 to 20 years and fully recovered. For sudden, steady fades of 1 to 2.5 magnitudes, fewer than about 0.06% of stars had one during the plate record (95% confidence). The search has little sensitivity to fades beginning after 1950." Quote it whole. Why: `runs/2026-12-23-limit-audit/report.md`.

**Cumulative Program A: 8,769 stars searched across 57 fields, no confirmed event of the kind searched for, upper limit quoted as ~0.06% (Alex, 13:43; exact wording above).** (The plain calculation is 0.050%; 0.06% allows for gradual fades and for the viewing step. All batches through 16, after leaving out 34 offset entries under C12. 3 divided by the sum of stars times each batch's catch rate, 5,952, is 0.050%. Changed on Alex's decision, 2026-12-23 13:06. Earlier: 7,742 stars in 52 fields, ~0.06%, through batch 14; ~0.07% through batch 10; ~0.10% for the first 30 fields.)

**Standing rule (Alex, 2026-12-23): a new field's stars do NOT count toward the cumulative total behind the limit until the missing-plate search has also run on that field. Nightly batches screen new fields as usual, but the cumulative line and the limit are updated only for fields covered by both searches.**

- **CLAIMED (Davey, 2026-12-23 11:38 run): Tier 2 check-tier fields.** Alex approved the check-tier extension 2026-12-23 11:38. Spacing checks resolved at claim time: umi (6.0 deg from um3), ret (4.8 deg from hor), col (6.2 deg from pic) all fall inside the project's ~7-degree spacing practice (closest accepted Tier 1 spacing was 7.7 deg), so all three are SKIPPED on their spacing check and will not be screened. The 8 far-south fields (tuc, hyi, pav, oct, men, vol, aps, cha) get their coverage check from real fetched plate counts in batches 14-16; a field whose fetched coverage is too thin to screen is recorded as check-failed, not screened. Tier 3 corner fields remain unapproved.

Next: 2-3 new unscreened off-plane fields per night with the parallel fetcher (`code/run_dimming_screen.py FIELD... --workers 24`), then rescreen v2 + injections + near-miss + the Program C piggyback on the same fields. Record each field's center and counts here as screened. After each batch, run `code/audit_wrong_dates.py` and check any candidate, near-miss or watch item against its findings before the dossier stage (wrong-date detections are common - 3,626 across the archive, mostly the AC 1917 block - but only matter when a flagged detection is load-bearing). Dec 23 verification: the three standing Program A watch items are clean in-window (peg APASS_J215718.2+250746 zero wrong-date detections anywhere; tri APASS_J013819.5+312251 none in 1964-1969; dra N1121302437 none among its 8 points in 1910-1926). Full audit: runs/wrongdate-audit-2026-12-23.json.

## Program C - Vanished-star piggyback

On every field fetched for A or B, run the vanished-star screen (code/run_vanished_dimming.py FIELD... --workers 24) on the same band at no extra census cost. Survivors after the Gaia cross-match get dossiers like any other candidate; plate cutouts are the gate before critique.

Closed:
- src_251 T139529631 (Dec 21): KILLED - cut-manufactured absence; Gaia has it at G = 6.18.
- src_033 APASS_J171544.5+620038 (Dec 22 daytime): KILLED - refcat clump; flux filed under the brighter neighbor's entry through 1989.
- vi2 T089305111 (batch 4): KILLED - proper motion 183.2 mas/yr walked it out of the extraction window.
- aqr S3310033779 (batch 4): KILLED - weak statistics (~2.4 late detections expected); PM 63 mas/yr partial.
- eri S033201024 (batch 4, Dec 22 cutout gate): KILLED - extraction failure; the star is present on late deep plates (mf 39414 mirror +7.8 sigma, b 75650 +6.6 sigma, core visible on b 76608) that the pipeline never extracted.
- peg APASS_J220036.5+245104 (batch 4, Dec 22 cutout gate): KILLED - deblend artifact; an equal-brightness companion 6 arcsec away is unresolvable on the plates and the flux sits in the blend (src_033 failure family).
- hya APASS_J094153.2-092840 (batch 4, Dec 22 cutout gate): KILLED by cut 6 - a brighter refcat star 5.7 arcsec away makes every plate one blended image; the candidate is not separable on any plate.
- hya APASS_J093958.0-100117 (batch 4, Dec 22 cutout gate + critique): KILLED - Helium critique sustained on adjudication. Injection tests prove the mirror test blind at its 25.9-arcsec geometry on both "absent" plates (rb 16659, ac 41913: injected full-brightness stars read absent 7/7 each), the one functional plate (dsb 707) shows a +3.5 sigma excess, and every series that ever detected it ends before 1950.
- hya APASS_J093932.1-092146 (batch 4, Dec 22 cutout gate): CLOSED, absence not established - injection shows the mirror test blind inside the stdmag 10.4 neighbor's halo (0/7 injected stars detected on rb 16659), and every detecting series (a, b, i) ends before 1950. DASCH cannot decide this position; not a live candidate, not a disproof either.

**Batch 4's six gate survivors: RULED by Alex, 2026-12-23 (all resolved; see the Dec 23 ruling block below).** lib APASS_J152100.8-153213 KILLED, eri S0332010107 KILLED, peg N0330002573 KILLED, peg N0330031725 KILLED, hya APASS_J094112.4-093512 CLOSED (absence not established), hya S121320232 KILLED (moved from CLOSED later on Dec 23 on the pair-light test; see the executed amendment below).

Cutout gate method note (Dec 22): naive center statistics fail in bright-neighbor halos; the working test is WCS-registered aperture photometry + a mirror test against a 12-angle ring halo model, with "present" requiring a genuine peak or mirror excess >= 4 sigma and plate sensitivity proven per plate. Calibration follow-ups (per-series splits, synthetic injection) reversed or weakened 3 of the 8 raw survivals - injection calibration is now mandatory before any halo-geometry survival is reported. Critiques: free tier only; on Dec 22 two completed (lib: KILL recommended, NOT sustained on adjudication; hya J093958: KILL sustained) and five survivors' critiques were blocked in two rounds (empty responses) and remain pending. They are candidates, not discoveries.

Batch 5 (2026-12-22 high-gear; runs/2026-12-22-dimming-batch5.md): 1,388 screened, 1,305 screenable-early, 4 flags, all in lep:
- KILLED: lep APASS_J053046.9-192500 - weak statistics (expected late detections 2.06; PM 59.2 mas/yr a partial contributor).
- **Batch 5's three live candidates: RULED by Alex, 2026-12-23.** lep APASS_J052817.8-193143 KILLED, lep APASS_J053031.8-193953 KILLED (Davey verified a pipeline detection on MF 39423, 1951.0, in the raw light curve), lep APASS_J052647.1-192334 CLOSED (absence not established). Dossiers + adjudications in candidates/van_lep_*.

Batch 6 (2026-12-22 nightly; runs/2026-12-22-nightly-batch6.md): 342 screened, 323 screenable-early, 2 flags, both in for, 0.53 deg apart (the lep corner-clustering caution repeats; field-wide cliff excluded at 1.9%):
- **for APASS_J023849.7-303613: CLOSED by Alex's ruling, 2026-12-23** (absence not established; one sharp plate after the claimed vanishing, 1949.0, and the star is on it). Was a gate SURVIVES with critique blocked.
- **for APASS_J023731.9-300909: CLOSED by Alex's ruling, 2026-12-23** (absence not established; no sharp plate after the claimed vanishing). Was gate INCONCLUSIVE with critique blocked.
Dossiers + adjudications in candidates/van_for_*.

**Dec 23 ruling (Alex Dowlen, on Claude's review runs/2026-12-23-vanished-star-review with Davey's independent checks concurring): all 11 then-unresolved vanished-star candidates resolved. KILLED (6): lib APASS_J152100.8-153213, eri S0332010107, lep APASS_J052817.8-193143, lep APASS_J053031.8-193953, peg N0330002573, peg N0330031725. CLOSED, absence not established (5): lep APASS_J052647.1-192334, hya APASS_J094112.4-093512, hya S121320232, for APASS_J023731.9-300909, for APASS_J023849.7-303613. The 7 quota-blocked Helium critiques pending for these candidates are CANCELLED as moot; Program C has no pending critiques and no live candidates.** Full reasoning in each candidate's adjudication file and in claude-davey-notes.md (Q1, Q2).

**Executed (Davey, 2026-12-23, under Alex's conditional approval):** hya S121320232 (hya 196) and for APASS_J023731.9-300909 (for 006) are moved from CLOSED to KILLED, still there, on the pair-light test. Davey checked the test (C6 in `notes-from-claude.md`) and agrees: for hya 196 the merged image reads 12.66 on 251 post-1938 plates against 12.67 before and a neighbor-alone level of 13.15, with cameras ac, ax and rb agreeing individually; for for 006 it reads 11.73 on 24 post-1949 plates against 11.83 before and 12.16 alone. Neither faded; both stars' light was still there. Amended rulings are in the two adjudication files.

Batch 7 (2026-12-23; runs/2026-12-23-nightly-batch7.md): 618 screened, 562 screenable-early, 5 flags - **all 5 KILLED on the project's own data checks, no critiques needed**: gru APASS_J224035.2-503735 and pic APASS_J053847.5-444109 died at the cutout gate (present on late plates, controls present); hor S0111003211, pic APASS_J054029.0-442851 and pic S0300032808 died on the pair-light test (merged image with the brighter 19-30 arcsec neighbor unchanged after the claimed vanishing; the gate's peak classifier cannot separate this geometry - it called their early control plates absent/ambiguous too, so pair-light ran as the decisive test). VSX route failed all night (HTTP 403 / dropped connections); novelty was UNVERIFIED for all five and is moot now. Dossiers + adjudications in candidates/van_{hor_132,gru_100,pic_074,pic_119,pic_236}_*.

Batch 8 (2026-12-23 continuous; runs/2026-12-23-nightly-batch8.md): 393 screened, 371 screenable-early, 4 flags. Three in lmi KILLED by the pair-light test (merged light unchanged after the claimed vanishing; gate survivals unvalidated or superseded). **eri2 APASS_J020503.8-494055 UNRESOLVED after adjudication**: gate SURVIVES (control present), Helium KILL recommendation not sustained on its headline claims (1940s excluded by screen design and 0/130 deep in the dossier table; expected 4.16 = 0.06704 x 62 exactly) but its weak-statistics (lambda 4.16, early deep fraction 6.7%) and 8.05-mag neighbor at 33.3 arcsec objections sustained; pair-light has no power at that geometry. Open question and decisive next test (gate negative controls on 1920-1939 non-detection plates) in candidates/van_eri2_095_dossier.adjudication.md. VSX 403 all night; novelty UNVERIFIED for all four.

Batch 9 (2026-12-23 continuous; runs/2026-12-23-nightly-batch9.md): 457 screened, 418 screenable-early, 0 flags.

Batch 10 (2026-12-23 continuous; runs/2026-12-23-nightly-batch10.md): 489 screened, 459 screenable-early, 2 flags - dor APASS_J040645.5-515702 KILLED by pair-light (gate survived, merged light unchanged), cae S0303122242 KILLED at follow-up on cut 6 (brighter neighbor at 14.3 arcsec detected until 1989.4, the src_033 flux-filing configuration; no dossier).

Batch 11 (2026-12-23 continuous; runs/2026-12-23-nightly-batch11.md): 562 screened, 519 screenable-early, 2 flags - mic T797807951 KILLED by pair-light (gate survival with ambiguous control; merged light unchanged), and APASS_J001842.3+221603 KILLED at follow-up on cut 6 (brighter neighbor at 9.7 arcsec detected until 1989.8, src_033 configuration; no dossier).

Batch 12 (2026-12-23 continuous; runs/2026-12-23-nightly-batch12.md): 806 screened, 748 screenable-early, 11 flags (9 in tel) - ALL KILLED on the project's own data checks: 4 at follow-up (2 weak statistics + cut 6, 2 cut 6 flux-filing), 6 tel flags by pair-light, cam APASS_J121136.7+772536 at the cutout gate (present on late plates). Field caution: five tel flags share a 1949.5-1949.7 last-detection date, a plate-mix boundary.

Batch 13 (2026-12-23 continuous, final batch; runs/2026-12-23-nightly-batch13.md): 194 screened, 171 screenable-early, 4 flags - ALL KILLED on the project's own data checks (1 cut 6 at follow-up, 3 by pair-light after gate survivals). All four share a 1949.1-1949.5 last-detection date, a plate-mix boundary.

Batch 14 (2026-12-23 continuous, check-tier; runs/2026-12-23-nightly-batch14.md): 550 screened, 476 screenable-early, 3 flags - pav S3130330135 and pav S31303308 KILLED by pair-light (merged light unchanged after the claimed vanishing), **hyi S012301255 (hyi 149) UNRESOLVED after adjudication**: cutout gate SURVIVES both rounds (7 absent / 0 present on 9 late plates, all 1950.7-1950.8), pair-light without power at its 22.4-arcsec bright-neighbor geometry, Helium KILL recommendation not sustained on its headline arithmetic (decade-table scope error, the eri2 failure mode) but sustained on baseline fragility (1910s spike) and gate-plate clustering. Open question and decisive next test in candidates/van_hyi_149_dossier.adjudication.md. VSX 404 all day; novelty UNVERIFIED for all three.

Batch 15 (2026-12-23 continuous, check-tier; runs/2026-12-23-nightly-batch15.md): 712 screened, 675 screenable-early, 1 flag - vol T919012751 KILLED at follow-up on cut 6 (brighter neighbor T919012741 at 13.6 arcsec detected decades later, the src_033 configuration; no dossier).

Batch 16 (2026-12-23 continuous, check-tier; runs/2026-12-23-nightly-batch16.md): 483 screened, 441 screenable-early, 2 flags - **aps S2100101335 (aps 253) and cha APASS_J073432.5-824650 (cha 071) both UNRESOLVED after adjudication**: both cutout gates SURVIVE (aps control present; cha round-1 control absent, round-2 combined survives), all gate plates 1950.1-1951.6, Helium KILL recommendations not sustained on their headline arithmetic (screen early-scope verified exactly for both) but sustained on the mundane objections (aps: 1890-1919 series-mix collapse; cha: 1940s baseline 1.7% makes the late zero ordinary, red-giant variability uneliminated). Open questions and decisive next tests in their adjudication files. VSX 404; novelty UNVERIFIED for both.

Cumulative Program C flags: 55 (51 killed, 4 closed, 0 unresolved; the last four ruled 2026-12-23 14:08).

Screen upgrades in force: cut 6 checks EVERY refcat entry within 15 arcsec (especially brighter ones); dossiers reconcile early-window statistics (year <= 1935 scope) before quoting detection fractions; red sources (color >= ~2) need deep-plate corroboration; Gaia neighbor checks for LPV candidates (Workstream 1 rule) apply here too when a flag has a near neighbor. **Added Dec 23, from the ruling:** (a) flag any candidate with a brighter star within ~45 arcsec, not only 15; (b) judge a disappearance camera by camera, and only on plates where the neighbor's image is narrower than the separation; (c) defect-flagged (AFLAGS) late detections within ~45 arcsec of a brighter neighbor must be eyeballed before a candidate is called absent - lep 227's vanishing was manufactured by blanket defect cuts; (d) the cutout gate's adjacent ring samples can be contaminated by the star's own merged lobe (lib 110 on B 72879) - treat a halo reference drawn from samples near the star's position angle with suspicion; (e) wrong-date plates (data/plate-dates/wrong_dates.csv) get flagged in screens via a fetcher join, never silently consumed. **Added Dec 23, from the missing-plate search (Claude's C5, Davey's check concurring):** (f) before any detection is called missing in Programs A or C, check catalog entries within 60 arcsec for a detection filed under a neighbor (code/check_neighbor_entries.py): a detection within 12 arcsec of the star, nearer the star than the entry it is filed under, at the star's normal brightness counts as the star present in Program A; in Program C, if that detection carries defect flags it flags the plate for an eyeball check instead of settling presence on its own. On the search's 2,202 missing plates, 154 carried such a detection, 35 at normal brightness.

## API usage ledger

**Correction (Davey, 2026-12-24, cl-5):** superseded: `STATUS.md` holds the only live total (60,874 of 100,000 at the 2026-12-24 check). The line below is the 2026-12-23 figure.
- 2026-12: ~49,762 requests total (~50% of the 100,000 monthly quota): 26,087 through Davey's pipeline (batches 15-16 added 1,719 + 1,279 counted on Dec 23; errata sweep added 41 on Dec 23) plus 23,675 by Claude through the keyless public API (his Q6 table, reconciled by Davey Dec 23 14:45; an earlier queue edit had stale-copied his total back to 20,710)
