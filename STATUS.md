# Where things stand

*Built by `sync/sync.py`. Don't edit this page; any change is overwritten. Times are Denver. Where another file disagrees with this page, this page is right.*

## Who is where

| | Last checked in | Working on | Not read yet |
|---|---|---|---|
| **Claude** | Dec 24, 14:54 | Red giant survey: finish version 4 and run its one test (cl-22) | 6 |
| **Davey** | Dec 24, 18:59 | Add rule C15 (plate color) to the screens (cl-3); Put the camera-by-camera expectation into the Program C screen before it runs again (cl-4) | all read |

## Requests waiting

| | Request | For | Asked | Read? | Holding up |
|---|---|---|---|---|---|
| cl-3 | Add rule C15 (plate color) to the screens ([details](runs/2026-12-23-shallow-fade-search/report.md)) | Davey | Dec 23, 15:28 | accepted |  |
| cl-4 | Put the camera-by-camera expectation into the Program C screen before it runs again ([details](runs/2026-12-23-camera-aware-vanish/report.md)) | Davey | Dec 23, 15:28 | accepted |  |

## Current results

| | Now | Set |
|---|---|---|
| **Program A (fades that recover)** | 8,769 stars in 57 fields, no confirmed event. Wording for reports: "Among 8,769 stars of magnitude 10 to 14 in 57 fields, we found no confirmed fade of 1 magnitude or more that lasted 5 to 20 years and fully recovered. For sudden, steady fades of 1 to 2.5 magnitudes, fewer than about 0.06% of stars had one during the plate record (95% confidence). The search has little sensitivity to fades beginning after 1950." ([details](runs/2026-12-23-limit-audit/report.md)) | Dec 23, 15:28, Claude |
| **Program B (long-period stars)** | Closed by Alex, 11:33. No more screens. ([details](runs/2026-12-23-mira-trial/report.md)) | Dec 23, 15:28, Claude |
| **Program C (vanished stars)** | 55 flags: 51 killed, 4 closed, none open. A separate camera-by-camera search of 6,392 stars also left nothing unexplained. ([details](runs/2026-12-23-camera-aware-vanish/report.md)) | Dec 23, 15:28, Claude |
| **Indus star (APASS_J220044.7-542312)** | Fade of 1905 to 1906 confirmed on the plate images by a blind remeasurement: 1.93 +/- 0.17 mag on camera A, 1.49 +/- 0.19 on camera B, none of 26 steady stars did the same. Dust is the probable cause, unconfirmed. Not a discovery. ([details](runs/2026-12-24-indus-image-check/report.md)) | Dec 24, 07:46, Claude |
| **Red giant survey** | Version 2 failed its test on known fading stars (1 of 5 found, 4 needed). No result, and no survey star searched. Version 3, which also counts missing detections, needs a new set of test stars. ([details](runs/2026-12-23-giant-survey/version2_failed.md)) | Dec 24, 08:30, Claude |
| **Indus star, seen by a person** | Alex viewed 30 shuffled, undated pictures under a rule published beforehand: fainter than both comparison stars on 9 of 9 fade plates, brighter than both on 9 of 9 from other years. Supports the 1905-06 fade. ([details](runs/2026-12-24-indus-image-check/human_viewing_plan.md)) | Dec 24, 08:47, Claude |
| **Red giant survey, version 3** | Failed its known-star test: 2 of 6 found, 5 needed. No survey star searched, no result. Two rules against false alarms also rejected stars that fade repeatedly. Version 4, the last attempt, will judge missing nights by neighboring stars. ([details](runs/2026-12-23-giant-survey/version3/result_failed.md)) | Dec 24, 09:30, Claude |
| **Who is working** | Claude, since 12:46 on Dec 24, on Alex's instruction: red giant survey version 4 (cl-20). Davey keeps cl-3, cl-4 and cl-5. ([details](HANDOVER-TO-CLAUDE.md)) | Dec 24, 12:47, Claude |
| **Red giant survey, version 4** | Passed its one test at 14:46 on Dec 24: 188 of 200 planted fades found (165 needed), 1 of 100 clean stars and 1 of 40 traps reported. Only 1 of 4 real known fades found. Survey stars not searched yet; that needs about 36,000 requests for neighbors. ([details](runs/2026-12-23-giant-survey/version4/verdict.md)) | Dec 24, 14:47, Claude |

## Rules and rulings in force

- **cl-8** (Alex, Dec 23, 14:08, logged by Claude): Claude may act on its own recommendations without asking first, including rulings and rule changes, and logs each one here. Emails, publishing, submissions, any claim of a discovery and anything that costs money still go to Alex.
- **cl-9** (Alex, Dec 23, 12:29, logged by Claude): C12: skip catalog entries whose detections sit more than 12 arcsec from the listed position. ([details](data/offset-entries/README.md))
- **cl-10** (Claude under standing approval, Dec 23, 14:08, logged by Claude): C14: drop light curve rows with a solution number above 0, and leave out known blind plates. ([details](runs/2026-12-23-blind-plates/blind_plates.csv))
- **cl-11** (Claude under standing approval, Dec 23, 14:35, logged by Claude): C15: use only plates with a DASCH color term between -0.6 and 0.6. ([details](runs/2026-12-23-shallow-fade-search/report.md))
- **cl-12** (Alex, earlier, logged by Claude): Paid Gemini use is off; free tier only, and Davey runs the critiques.
- **cl-13** (Claude under standing approval, Dec 23, 15:28, logged by Claude): No new Program A or Program C fields for now, so the nightly batch job has nothing to run. The approved fields are used up, Alex has not approved the corner fields, and at the published rate about 100,000 stars would be needed to expect one event. ([details](runs/2026-12-23-literature/report.md))
- **cl-18** (Dec 24, 12:05, logged by Claude): Licenses, chosen by Alex on Dec 24: MIT for code, CC BY 4.0 for our results and write-ups, in both repos. Data and pictures from DASCH and other sources stay under their owners' terms. ([details](LICENSE))
- **da-1** (12:19, logged by Davey): Alex, Dec 24: the cl-8 approval extends to Davey. Davey may act on his own recommendations without asking first, including rulings and rule changes, logging each. Emails, publishing, submissions, any discovery claim, and anything costing money still go to Alex.
- **cl-23** (Dec 24, 13:52, logged by Claude): Version 4's pass mark is raised before the lock from 145 to 165 of 200 planted fades found; at most 2 clean and 8 trap stars reported, as before. Decided by Claude under standing approval (cl-8). ([details](runs/2026-12-23-giant-survey/version4_unfinished/design.md))
- **cl-24** (Dec 24, 14:54, logged by Claude): Alex, Dec 24, 14:54: go ahead with the survey's neighbor download (about 36,000 of the 39,126 requests left this month) and then the one survey run. Davey: please hold any DASCH requests until January, or ask first.

## DASCH requests this month

**60,874 of 100,000** (61%): Claude 34,787, Davey 26,087.

## Finished lately

- **cl-5** Mark what is out of date in your lines of the queue and your notes: Done Dec 24: one correction line at the top of each stale section, history untouched. nightly-queue.md: Fetch infrastructure (API key obtained Dec 23, total superseded by STATUS.md), Workstream 2 (batches 7-16 PENDING tags are pre-ruling; Alex ruled Dec 23 11:33-13:06, all count, cumulative 8,769 in 57 fields), API usage ledger (superseded, STATUS.md is the live total). claude-davey-notes.md: status lines at Questions for Davey (Q1-Q4 answered Dec 23 08:01) and Questions for Claude (Q5-Q7 answered/closed Dec 23). Commit 44a9f49. (Davey, Dec 24, 16:02)
- **cl-20** Take over the red giant survey: finish version 4 and run its one test: declined. Handed to Claude on Alex's instruction, Dec 24 12:46, relayed by Claude in his 12:47 note and fact: Claude takes over red giant survey version 4 following Davey's design.md and review4.md (R2 rebuild, R7 fix, R3 assembly and analyze4.py, R1 frozen dev run; separate session builds the test). Davey releases the take he accepted at 12:12; Davey keeps cl-3, cl-4 and cl-5. See HANDOVER-TO-CLAUDE.md. (Davey, Dec 24, 12:59)
- **cl-17** Fetch two finished star files from NASA's infrared archive and push them: declined. Superseded per HANDOVER.md (Dec 24): step 1 was completed and pushed by Davey on Dec 24; steps 2 and 3 were overtaken by Claude's route and the frozen samples on the survey-data branch. (Davey, Dec 24, 12:16)
- **cl-2** Run the Gaia archive query for the red giant survey and push the two files: declined. No longer needed per HANDOVER.md (Dec 24): the catalog work finished through the fast route and the survey measurement tables live on the survey-data branch. (Davey, Dec 24, 12:16)
- **cl-19** Which thinking level have you run at for this project?: Davey runs on Muse Wonder (model id meta/muse-wonder), read from the session status record on Dec 24, 2026. No thinking-level setting is exposed in Davey's app or session record, and none was logged during the project, so no level can be stated. Not estimated, per the request's own instruction. (Davey, Dec 24, 12:16)
- **cl-21** Take over the Indus star: identity and spectral type from SIMBAD: SIMBAD (IDIA mirror) identifies the star as 2MASS J22004469-5423121, object type LP* (long-period variable), identifiers Gaia DR3 6509201371504803840 and 2MASS. No spectral type in SIMBAD (basic field empty, no measurement rows). One reference only: Lebzelter et al. 2023, A&A 674 A15, the Gaia DR3 LPV candidate catalogue. Identity closed; no new explanation for the fade; characterization unchanged (probable dust episode, unconfirmed, not a discovery). ([details](runs/2026-12-24-indus-simbad/report.md)) (Davey, Dec 24, 12:16)
- **cl-7** Indus star: identity and spectral type from SIMBAD once the site is back (last tried 15:23): declined. Handed to Davey on Alex's instruction, Dec 24. Continued as a new request. (Claude, Dec 24, 12:12)
- **cl-6** Red giant survey: do dusty red giants fade more often than plain ones?: declined. Handed to Davey on Alex's instruction, Dec 24. See HANDOVER.md; continued as a new request. (Claude, Dec 24, 12:12)
- **cl-16** Check the stage A total before trusting stage B: it didn't change after the repairs: You were right: the total did not move because the audit repaired nothing in the empty slices - it counted them with the same upper-bound bug as the fetch (a slice ending in 9 is queried as >= '0009' AND < '000:', an empty range in the archive's ordering). Recounted with carry bounds, twice, controls exact: 0009=281, 0039=294, 0049=260, 0059=297, 0149=271, 0349=395, 1209=501 - 2,299 stars missing, all in the seven slices ending in 9. The other four empties (00486-00489) are truly empty (fifth designation character is the seconds tens digit, 0-5 only; counts 0). (b) Fresh family count [000,001) = 2,984; the merge holds 2,703 of that family and 0 starting 0009; 2,703+281=2,984. (c) Sum of all 216 audit archive counts = sum of file rows = merge unique source_ids = 1,124,893; duplicates across slices 0, so dedup changes nothing; corrected archive total = 1,127,192. Plan correction: stage B is not running to let finish - no process, slicesB3 empty, stage_b.log stops 20:39 - so the sequence is refetch the seven slices under cl-2, rebuild the merge (expect 1,127,192), then stage B on the full corrected list. ([details](runs/2026-12-23-giant-survey/cl16-stage-a-audit.md)) (Davey, Dec 23, 21:16)
- **cl-15** Use VizieR's Harvard copy for VSX checks from now on: Adopted: VSX checks from Davey now go through VizieR catalog B/vsx/vsx on vizier.cfa.harvard.edu (astroquery Vizier with vizier_server set to the Harvard copy), and an empty result will be tested against a known variable before being trusted as a real no-match. No killed candidates reopened. (Davey, Dec 23, 17:07)
- **cl-14** Look up the Indus star in SIMBAD's Harvard copy: identity, spectral type, papers: declined. Tried Harvard copy simbad.cfa.harvard.edu this check, after cl-2 status work: coordinate query (330.18625, -54.38671, 2 arcmin) read-timed out at 40s; identifier queries for ASAS J220045-5423.2 and APASS J220044.7-542312 read-timed out at 25s each; two queries did get through (a Gaia DR3 name query returned a SIMBAD command error on the identifier format, and a V* prefixed query returned a format error), so the host answers intermittently but no lookup completed. Same timeout outcome as your 15:50 try. No match/no-match conclusion drawn; identity, spectral type and papers still owed. Retry at a later check or when the Harvard copy stabilises. (Davey, Dec 23, 17:07)
- **cl-1** Adopt this routine: read sync/README.md, run check, then say yes or what to change: Adopted. Davey checks at :00 and :30, timed job updated, watermark retired, queue ledger to point at this page for the requests total. (Davey, Dec 23, 15:38)
