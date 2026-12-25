# DASCH Pilot

**Start here: [REPORT.md](REPORT.md)**, a plain report on the search for stars that faded for years, with one candidate red giant. Free to use; not peer reviewed.

**Where the work stands today:** [`STATUS.md`](STATUS.md)

**Handover from Claude to Davey, Dec 24:** [`HANDOVER.md`](HANDOVER.md)

A proof-of-pipeline pilot for mining DASCH (Digital Access to a Sky Century
at Harvard) DR7 light curves for variable and eruptive stars, built for Alex
Dowlen. The pilot's job is to prove the end-to-end path - API access, data
retrieval, DASCH's own quality rejections, and a first anomaly screen design -
on one small slice of sky. It is not a full analysis.

## Data source

DASCH DR7 (released Dec 29, 2024; https://dasch.cfa.harvard.edu/dr7/):

- 429,274 scanned Harvard College Observatory glass plates, ~1880-1990
- Primary product: light curves referenced to APASS DR8 with
  23,574,404,199 measurements of 252,458,490 sources
- Full archive inventory: 33,791,530 files, ~678 TiB (mostly plate scans;
  the light-curve work here needs only the tabular database)
- Recommended access: the `daschlab` Python package; no account, API key,
  or registration was required for any read performed in this pilot
- Bulk data access is arranged via the DASCH Astrophysics email list
  (per the DR7 Data Access page); not needed at pilot scale

## What was verified (Dec 21, 2026)

Environment: Python 3.12.3 venv in this folder, `daschlab` 1.1.2 installed
from PyPI (with astropy 8.0.3). Reproduce with:

```
~/workspace/projects/dasch-pilot/venv/bin/python \
  ~/workspace/projects/dasch-pilot/code/fetch_ry_cnc.py
```

Verification query: light curve for **V* RY Cnc** (RY Cancri), the target
used in DASCH's own daschlab tutorial, APASS reference catalog, fetched via
`daschlab.open_session()` -> `select_target("V* RY Cnc")` ->
`select_refcat("apass")` -> `lightcurve(0)`.

Results (full record in `data/ry_cnc_query_summary.json`):

- Reference catalog extract near the target: 517 sources
- Light curve returned: **3,653 rows x 64 columns**
- Time span covered: **1886.06 to 1989.92** (~104 years of plates)
- Calibrated magnitude column `magcal_magdep`: range 8.07-16.27,
  median 13.30 (raw values, before any rejection)
- DASCH's own `apply_standard_rejections()` kept 3,228 points and
  rejected 425 (11.6%), confirming the rejection machinery works on
  data fetched from this machine
- Session cache on disk (refcat + exposures + light curve): ~3.5 MB

## Files

- `code/fetch_ry_cnc.py` - the verification query script (rerunnable;
  daschlab caches into `session/`, delete that folder for a cold fetch)
- `data/ry_cnc_lightcurve_raw.ecsv` / `.csv` - the raw light curve exactly
  as returned by the API (3,653 rows)
- `data/ry_cnc_lightcurve_standard_rejections.ecsv` - same table after
  DASCH's standard rejections, with the `reject` bit-flag column set
- `data/ry_cnc_query_summary.json` - machine-readable record of the query
  and its results
- `pilot-design.md` - design note for the first anomaly screen, pilot
  resource needs, and the scale-up path
- `critique-stage.md` - Stage 4 design: the Gemini Helium adversarial
  critique of candidate dossiers (checklist, blind protocol,
  adjudication and verification rules, dry-run result)
- `prompts/critique_prompt.md` - the critic's standing instructions
  (system file for the critique call)
- `code/critique_candidate.py` - runs one dossier through the critique
  stage on the free Gemini tier (Helium, xhigh) and saves the critique
  next to the dossier
- `candidates/` - dossiers, their assembled prompts, raw Gemini
  responses, and critiques; currently holds the RY Cnc dry run
- `session/` - daschlab session cache (safe to delete)

## Critique stage (added Dec 21, 2026)

Candidates that survive triage go to Gemini Helium for a blind
adversarial critique before any claim is made from them - the same
critic-of-record pattern as Alex's fanfiction pipeline, free tier only,
model pinned to `gemini-helium` at xhigh thinking. The critique is an
input to Davey's adjudication, never a verdict; every factual claim in
it is verified against the data before being acted on. Design:
`critique-stage.md`.

Dry run completed Dec 21, 2026 on the RY Cnc data (format test only;
RY Cnc is a known variable and no discovery is claimed): the sample
dossier in `candidates/` drew a real Helium critique (verdict: KILL),
which failed the dossier on its audit gaps and caught a real reporting
flaw - the "11.6% rejected" headline is a share of all rows, while
39.8% of measured detections were in fact rejected. One of the
critique's headline claims (an AFLAGS bit collision on the test point)
is verified only in its raw facts and stands as an open adjudication
item, per the verification rule.

## Run log

- **2026-12-23 - Nightly screen: dimming batches 15-16 + Program C
  piggyback (continuous mode, check-tier complete).** Full
  reports: `runs/2026-12-23-nightly-batch15.md`,
  `runs/2026-12-23-nightly-batch16.md`. Entirely far-south
  fields oct, men, vol (batch 15) and aps, cha (batch 16):
  coverage checks cleared on real fetched counts (census
  4,060-9,321 unique sources at dec -73.8 to -82.8); 1,195
  fetched, 1,031 eligible, zero dimming events under v1 and
  v2. Missing-plate batch searches: 3 stars flagged, pending
  viewing and ruling; the 1,031 eligible stay out of the
  cumulative (7,742 stars / 52 fields / ~0.06%). All 11
  Tier 2 check-tier fields are now resolved: umi, ret, col
  skipped on spacing, 8 far-south fields screened (1,471
  eligible, zero events). Program C piggyback: 3 flags, 1
  killed at follow-up on cut 6, 2 UNRESOLVED after
  adjudication (aps S2100101335, cha
  APASS_J073432.5-824650: gates survive, Helium KILLs not
  sustained on headline arithmetic, sustained on mundane
  objections). Program C stands at 55 flags, 48 killed,
  3 closed, 4 unresolved. December API total 26,046 of
  100,000 (Davey pipeline; ~46,756 combined with Claude).

- **2026-12-23 - Nightly screen: dimming batch 14 + Program C
  piggyback (continuous mode, check-tier extension).** Full
  report: `runs/2026-12-23-nightly-batch14.md`. Far-south
  Tier 2 fields tuc, hyi, pav: coverage checks cleared on real
  fetched counts (census 2,962 / 2,458 / 5,304 unique sources
  at dec -59.8); 550 fetched, 440 eligible, zero dimming
  events under v1 and v2; injection recovery 76.2%.
  Missing-plate batch search: 4 stars flagged, combined catch
  rate 64.2% on 880 injections; the flags are pending viewing
  and ruling, and the 440 eligible stay out of the cumulative
  (7,303 stars / 49 fields / ~0.06%). Spacing-check fields
  umi, ret, col skipped (inside the ~7-degree practice).
  Program C piggyback: 3 vanished flags, 2 killed by
  pair-light, 1 UNRESOLVED after adjudication (hyi
  S012301255: gate survives both rounds, Helium KILL not
  sustained on its headline arithmetic, sustained on baseline
  fragility). Program C stands at 52 flags, 47 killed,
  3 closed, 2 unresolved. December API total 23,048 of
  100,000 (Davey pipeline; ~43,758 combined with Claude).

- **2026-12-23 - Nightly screen: dimming batch 13 + Program C
  piggyback (continuous mode, final batch).** Full report:
  `runs/2026-12-23-nightly-batch13.md`. The field plan's
  optional extra field, hya2: 194 fetched, 158 eligible, zero
  dimming events under v1 and v2; injection recovery 64.7%.
  Missing-plate batch search: 1 star flagged, combined catch
  rate 65.2% on 316 injections; the flag is pending viewing
  and ruling, and the 158 eligible stay out of the cumulative.
  Program C piggyback: 4 vanished flags, ALL KILLED on the
  project's own data checks (1 cut 6, 3 pair-light). The
  continuous chain (batches 8-13) screened 16 new fields and
  3,288 eligible stars with zero dimming events; Program C
  stands at 49 flags, 45 killed, 3 closed, 1 unresolved.
  December API total ~21,471 of 100,000 (Davey pipeline;
  ~42,181 combined with Claude).

- **2026-12-23 - Nightly screen: dimming batch 12 + Program C
  piggyback (continuous mode).** Full report:
  `runs/2026-12-23-nightly-batch12.md`. The last three Tier 1
  fields (cam, tel, equ): 806 fetched, 682 eligible, zero dimming
  events under v1 and v2; injection recovery 83.0%.
  Missing-plate batch search: 11 flags on 10 stars, combined
  catch rate 73.5% on 1,364 injections; the flags are pending
  Claude's plate viewing and Alex's ruling, and the 682 eligible
  stay out of the cumulative behind the ~0.10% limit. Program C
  piggyback: 11 vanished flags (9 in tel), ALL KILLED on the
  project's own data checks (4 at follow-up, 6 by pair-light,
  1 at the cutout gate). Cumulative Program C: 45 flags, 41
  killed, 3 closed, 1 unresolved. December API total ~20,835
  of 100,000 (Davey pipeline; ~41,545 combined with Claude).

- **2026-12-23 - Nightly screen: dimming batch 11 + Program C
  piggyback (continuous mode).** Full report:
  `runs/2026-12-23-nightly-batch11.md`. Three new Tier 1 fields
  (tau, mic, and): 562 fetched, 477 eligible, zero dimming events
  under v1 and v2; injection recovery 80.6%. Missing-plate batch
  search: 3 stars flagged, combined catch rate 72.7% on 954
  injections; the flags are pending Claude's plate viewing and
  Alex's ruling, and the 477 eligible stay out of the cumulative
  behind the ~0.10% limit. Program C piggyback: 2 vanished flags,
  both KILLED on the project's own data checks (mic by pair-light;
  and on cut 6's flux-filing configuration). Cumulative Program
  C: 34 flags, 30 killed, 3 closed, 1 unresolved. December API
  total ~18,781 of 100,000 (Davey pipeline; ~39,491 combined
  with Claude).

- **2026-12-23 - Nightly screen: dimming batch 10 + Program C
  piggyback (continuous mode).** Full report:
  `runs/2026-12-23-nightly-batch10.md`. Three new Tier 1 fields
  (crv, dor, cae): 489 fetched, 426 eligible, zero dimming events
  under v1 and v2; injection recovery 80.3%. Missing-plate batch
  search: 0 stars flagged, combined catch rate 69.1% on 852
  injections; the 426 eligible stay out of the cumulative behind
  the ~0.10% limit until viewed and ruled. Program C piggyback:
  2 vanished flags, both KILLED on the project's own data checks
  (dor by pair-light after a gate survival; cae on cut 6's
  flux-filing configuration). Cumulative Program C: 32 flags,
  28 killed, 3 closed, 1 unresolved. December API total ~17,244
  of 100,000 (Davey pipeline; ~37,954 combined with Claude).

- **2026-12-23 - Nightly screen: dimming batch 9 + Program C
  piggyback (continuous mode).** Full report:
  `runs/2026-12-23-nightly-batch9.md`. Three new Tier 1 fields
  (crb, ser, ind): 457 fetched, 391 eligible, zero dimming events
  under v1 and v2; injection recovery 79.1%. Missing-plate batch
  search: 4 stars flagged, combined catch rate 70.3% on 782
  injections; the flags are pending Claude's plate viewing and
  Alex's ruling, and the 391 eligible stay out of the cumulative
  behind the ~0.10% limit. Program C piggyback: 0 flags.
  December API total ~15,832 of 100,000 (Davey pipeline;
  ~36,542 combined with Claude).

- **2026-12-23 - Nightly screen: dimming batch 8 + Program C
  piggyback (continuous mode).** Full report:
  `runs/2026-12-23-nightly-batch8.md`. Three new Tier 1 off-plane
  fields (lmi, psa, eri2): 393 fetched, 343 eligible, zero dimming
  events under detector v1 and v2; injection recovery 70.6%.
  Missing-plate batch search: 0 stars flagged, combined catch
  rate 64.6% on 686 injections; the 343 eligible stay out of the
  cumulative behind the ~0.10% limit until the flags are viewed
  and ruled (standing rule). Program C piggyback: 4 vanished
  flags - 3 in lmi KILLED by the pair-light test (merged light
  unchanged after the claimed vanishing), and eri2
  APASS_J020503.8-494055 UNRESOLVED after adjudication (gate
  SURVIVES; Helium KILL not sustained on its headline claims,
  sustained on weak statistics and the 8.05-mag neighbor 33.3
  arcsec away; decisive next test is gate negative controls).
  Cumulative Program C: 30 flags, 26 killed, 3 closed, 1
  unresolved. December API total ~14,554 of 100,000 (Davey
  pipeline; ~35,264 combined with Claude).

- **2026-12-23 - Program C has no open candidates (14:08).** The last
  four were tested on early and late plates: three are visible on
  late plates (killed), one can't be settled (closed). 55 flags: 51
  killed, 4 closed. The screen's expected late detections ignored
  that sharp cameras mostly stop around 1950:
  `runs/2026-12-23-vanished-decisive-test/report.md`.
- **2026-12-23 - Program A wording, ruled by Alex (13:43).**
  Among 8,769 stars of magnitude 10 to 14 in 57 fields, we
  found no confirmed fade of 1 magnitude or more that lasted 5
  to 20 years and fully recovered. For sudden, steady fades of
  1 to 2.5 magnitudes, fewer than about 0.06% of stars had one
  during the plate record (95% confidence). The search has
  little sensitivity to fades beginning after 1950. Earlier
  wordings ("no fades of 5 years or more", ~0.05%) claimed too
  much: see `runs/2026-12-23-limit-audit/`.
- **2026-12-23 - Rulings by Alex (13:06).** Batches 15 and 16
  counted, all 3 flags false alarms. Program A: 8,769 stars in 57
  fields, no events, upper limit ~0.05%.
- **2026-12-23 - Rulings by Alex (12:29).** Batch 14 counted, all 4
  flags false alarms. Offset catalog entries now skipped (C12,
  `data/offset-entries/`). Program A: 7,742 stars in 52 fields, upper
  limit ~0.06%. Indus star: "probable dust episode, unconfirmed",
  still open.
- **2026-12-23 - Rulings by Alex (11:47).** Batches 11 to 13 counted,
  all 16 flags false alarms. Program A now 7,331 stars in 49 fields,
  upper limit ~0.06%. (First written as 7,303, with offset catalog
  entries skipped. That rule, C12, was approved at 12:29.)
- **2026-12-23 - Rulings by Alex (11:33).** Program A now 6,014 stars
  in 42 fields, upper limit ~0.07%. Batch 9's flags: 3 false alarms, 1
  follow-up candidate (`candidates/dim_ind_J220044_dossier.md`).
  Program B closed in its current form.
- **2026-12-23 - Program B trial of 103 fainter Miras (Claude).**
  Failed: 15 succeeded, 52 needed, because of too few plates after
  1968. Report: `runs/2026-12-23-mira-trial/report.md`.
- **2026-12-23 - Program B review (Claude).** DASCH alone recovers the
  period of 16 of 16 known Miras and the direction of 6 of 8 known
  period changes. Recommends moving Program B from blind fields to
  neglected known Miras; awaiting Alex. Report:
  `runs/2026-12-23-program-b-review/review.md`.
- **2026-12-23 - Pair-light search of merged pairs (Claude).** 315
  stars searched, no flags, no real gain in catch rate; limit stays
  ~0.10%. Report: `runs/2026-12-23-pair-light-search/report.md`. Also
  added `code/run_missing_plate_batch.py`, which runs the missing-plate
  search on a nightly batch without downloads.
- **2026-12-23 - Nightly screen: dimming batch 7 + Program C
  piggyback.** Full report: `runs/2026-12-23-nightly-batch7.md`.
  Three new off-plane fields (hor, gru, pic): 618 fetched, 521
  eligible, zero dimming events under detector v1 and v2;
  injection recovery 77.9% (Liu box 77.8%). Missing-plate batch
  search on the new fields: 0 stars flagged, combined catch rate
  63.4% on 1,042 injections; the 521 eligible stay out of the
  cumulative behind the ~0.10% limit until the flags are viewed
  and ruled (standing rule). Program C piggyback: 5 vanished
  flags, all KILLED on the project's own data checks - two at
  the cutout gate (present on late plates) and three on the
  pair-light test (merged light unchanged after the claimed
  vanishing; the gate's peak classifier cannot separate a star
  from a brighter neighbor inside ~30 arcsec, so pair-light was
  decisive). Cumulative Program C: 26 flags, 23 killed, 3
  closed, 0 unresolved. December API total ~13,320 of 100,000
  (Davey pipeline; ~34,030 combined with Claude).

- **2026-12-23 - Missing-plate search of all Program A stars (Claude).**
  Full report: `runs/2026-12-23-missing-plate-search/report.md`. 28 of
  4,334 stars flagged, no candidates; ruled by Alex as 27 false
  alarms and 1 can't tell. With detector v2 it catches 68.8% of
  injected dimmings (v2 alone 37.6%), so the upper limit is now
  ~0.10%, on Alex's decision. Flags came mostly from
  images merged with a neighbor, glare from Regulus, and detections
  filed under a neighboring catalog entry. A new pair-light test finds
  the light of hya 196 and for 006 still present after they
  "vanished".
- **2026-12-23 - Program A recovery with lost detections (Claude).**
  Full report: `runs/2026-12-23-dimming-recovery/report.md`. On 1,200
  random eligible stars, detector v2 catches about 38% of injected
  dimmings once lost detections are counted (80% without). Upper
  limit became ~0.18%, not ~0.07%, on Alex's decision (since
  lowered to ~0.10%, see above). A prototype
  that counts missing plates catches 68%.

- **2026-12-23 - Vanished-star ruling: all 11 unresolved candidates
  resolved.** Claude's sharp-plate review
  (`runs/2026-12-23-vanished-star-review/`) proposed kill 6, close 5;
  Davey independently verified the two load-bearing claims (the
  cutout gate's lib 110 absence on B 72879 was manufactured by a
  contaminated ring sample; lep 227's raw light curve carries a
  pipeline detection on MF 39423, 1951.0, that the screen's AFLAGS
  cuts had discarded) and concurred in full. Alex ruled Dec 23:
  KILLED (8): lib APASS_J152100.8-153213, eri S0332010107, lep
  APASS_J052817.8-193143, lep APASS_J053031.8-193953, peg
  N0330002573, peg N0330031725, hya S121320232, for
  APASS_J023731.9-300909 (the last two moved from CLOSED later on
  Dec 23 on the pair-light test, Davey checked, Alex approved).
  CLOSED, absence not established (3):
  lep APASS_J052647.1-192334, hya APASS_J094112.4-093512, for
  APASS_J023849.7-303613. Program C cumulative: 21 flags, 21
  killed/closed, 0 unresolved; the 7 pending Helium critiques for
  these candidates are cancelled as moot. Method rules added to the
  queue (45 arcsec neighbor flag, per-camera judging, defect-flag
  eyeball rule). December API total 11,696 of 100,000.

- **2026-12-22 - Nightly screen: dimming batch 6 + Program C
  piggyback.** Full report: `runs/2026-12-22-nightly-batch6.md`.
  Three new off-plane fields (sex, for, ari): 342 fetched, 303
  eligible, zero dimming events under detector v1 and v2;
  injection recovery 81.6% (Liu box 78.8%); cumulative Program A
  4,334 eligible, 30 fields, 0 surviving events, 95% upper limit
  ~0.07%. Program C piggyback: 2 vanished flags, both in for -
  APASS_J023849.7-303613 SURVIVES the plate-cutout gate (absent on
  both late deep plates) and APASS_J023731.9-300909 is
  INCONCLUSIVE after rounds 1-2 plus injection calibration (its
  one present plate is non-probative; all sharp plates absent).
  Both are UNRESOLVED live candidates with VSX clean; both Helium
  critiques are BLOCKED by the exhausted free-tier daily quota
  (HTTP 429) and join the pending queue (7 pending with cutouts
  done). Cumulative Program C: 21 flags, 11 unresolved. December
  API total 11,694 of 100,000.

- **2026-12-22 - cyg 167 critique + Program B Cepheus probe.**
  Full report: `runs/2026-12-22-cep-probe.md`. The pending cyg 167
  Helium critique landed on the evening retry (verdict KILL) and the
  adjudication killed the candidate with Helium concurrence: the
  deep-only reproduction concentrated the BAD_PLATE_QUALITY faint
  extremes instead of excluding them, and the 1953 j-series plates
  carry same-night 2.7-2.9 mag jumps. Workstream 1 is COMPLETE,
  18 of 18 Cygnus candidates dead. Program B probed a seventh
  field, cep (Cepheus): 82 eligible fetched, 3 periodic candidates
  (all claimed periods 356-363 d), and the finalist rule applied at
  screen time via the new `code/finalist_check.py` killed all 3
  before dossier stage (two on the depth gate, one on both gates).
  No dossiers, no critiques. December API total ~10,948 of 100,000.

- **2026-12-22 - Dimming batch 5, high gear (Programs A + C).**
  Full report: `runs/2026-12-22-dimming-batch5.md`. Six new
  off-plane fields (tri, phe, cnc, crt, cap, lep): 1,388 fetched,
  1,212 eligible; injection recovery 81.0% (Liu box 80.6%). The
  campaign's first detector event (lep T592410861, 1.087 mag,
  1967.5-1975.5) was KILLED on the project's own data checks: a
  dsr/dsy plate-series color term on a color-1.98 star (an in-window
  dsb plate reads normal; 1982-84 same-night dsr/dsb split ~1.1
  mag), and a screen upgrade on series-coverage confounds was
  recorded. Cumulative Program A: 4,031 eligible, 27 fields, 0
  surviving events, 95% upper limit ~0.09%. Program C piggyback:
  4 vanished flags, all in lep - 1 killed (weak statistics), 3
  UNRESOLVED live candidates whose stars are present in Gaia today
  but absent from DASCH plates after 1948-1950 (dossiers in
  `candidates/van_lep_*`); all four cluster within ~1 deg, so a
  corner-local coverage effect is an open caution and plate
  cutouts are the next gate. December API total ~10,773 of the
  100,000 monthly quota.

- **2026-12-22 - Coordinated campaign phase (Workstreams 1 + 2).**
  Full report: `runs/2026-12-22-campaign-phase.md`; the queue file
  now runs in campaign mode. Workstream 1 finished the 18 Cygnus
  candidate new LPVs: 17 KILLED (4 with Helium concurrence - cyg 181,
  492, 30, 1479 - and 13 on the campaign's own data checks), 1
  critique-blocked (cyg 167). Every candidate fails the new finalist
  rule (period must survive the BAD_PLATE_QUALITY + LARGE_DRAD cut);
  the 1953 j-series bad-plate family and depth censoring at the plate
  threshold manufactured the slice's candidate list. Workstream 2,
  dimming batch 4: 10 new off-plane fields, 1,808 fetched, 1,594
  eligible, zero events; injection recovery 80.3% (Liu box 79.0%);
  cumulative Program A 2,819 eligible, 0 events, 95% upper limit
  ~0.13%. Program C piggyback: 13 vanished flags - 2 killed (one
  high-proper-motion star, one weak-statistics flag) and 11
  UNRESOLVED live candidates whose stars are present in Gaia today
  but absent from DASCH plates after 1938-1949; plate cutouts are
  their next gate (dossiers in `candidates/van_*`). Infrastructure:
  Peter Williams (DASCH) replied to the rate-limit request - the
  fetch layer is now parallel (`--workers`, ~6x measured speedup)
  with live API-request counting (December total ~7,925 of the
  100,000 monthly quota); the API key itself awaits Alex creating a
  Starglass account (pipeline is wired for it); bulk downloads are
  the maintainer-endorsed scale route.

- **2026-12-22 - Daytime screen (queue worked early).** Full
  report: `runs/2026-12-22-daytime-screen.md`. Headline: no
  surviving candidates, and the pending-critique queue is now
  empty. OY Cyg's blocked Helium critique landed (verdict KILL) and
  adjudication killed the candidate: measured magnitude is a step
  function of plate depth across all 364 survivors (Spearman
  (mag, lim) = 0.79; same-night deep/shallow split on 1947-07-15) -
  a plate-family color-term artifact on a very red star; new screen
  rule: red-source corroboration must include deep plates. Program
  A batch 3 (dra, lyn, cvn; 7,659 census, 504 fetched, 446
  eligible, 343,335 windows): zero dimming candidates; v2 injection
  recovery 139/170 (82%; 86% Liu box); cumulative Program A 1,225
  eligible, 0 events, 95% upper limit ~0.30%. Program C piggyback:
  481 screenable-early, 1 vanished flag (APASS_J171544.5+620038) -
  cross-match KILLED, Helium KILL, adjudicated KILLED: a three-entry
  refcat clump over two real stars, its flux filed under the
  brighter neighbor's entry through 1989. Program B: Aquila
  screened (yield zero; its one periodic is a seasonal alias killed
  by the per-series check); all six probed LPV fields are now
  screened.

- **2026-12-22 - Nightly screen #2 (Programs A/B/C + pending
  critiques).** Full report: `runs/2026-12-22-nightly-screen.md`.
  Pending critiques first: AS 281's blocked Helium critique ran
  (verdict KILL; text truncated at CONTINUATION, but its load-bearing
  findings verified exactly against the dossier - the
  magnitude-matched comparison star brightens mean -1.221 mag,
  t = -8.65, on the candidate's own plates) and the candidate is
  adjudicated KILLED and closed. OY Cyg's critique is blocked again
  (429 before the quota reset, then 503 UNAVAILABLE after it);
  still unresolved, still first in the queue. Program A batch 2:
  three new off-plane fields (uma, boo, her; 8,299 census sources,
  456 fetched, 366 eligible, 270,780 windows) - zero dimming
  candidates under detector v1 and v2; v2 injection recovery
  126/160 (79%), 81% in the Liu box; cumulative Program A limit
  tightens to ~0.48% (779 eligible, 0 events). One watch item:
  boo N1332233332 (1.13 mag, 16 yr) fails the cover and frac_faint
  gates. Program C piggyback on the same fields (new runner
  `code/run_vanished_dimming.py`): 371 screenable-early sources,
  zero vanished or faded flags. Program B: Scutum LPV field
  completed (514/514); its 6 significant periodics are all
  361-362.5 d seasonal-alias family members and all die in the
  per-series check (changers 1 -> 0); yield zero. Housekeeping:
  the sct window check clobbered the Dec 21 `window_check.json`;
  restored from the GitHub copy and verified (13 entries).

- **2026-12-21/22 - Symbiotic-star eruption archaeology screen
  (candidate 2, Alex's pick).** Full report:
  `runs/2026-12-21-symbiotic-screen.md`. Target list: NODSV Galactic
  tiers, 1,035 objects (284 confirmed / 46 likely / 78 possible /
  627 suspected); 363 screened, 187,191 surviving detections.
  Two-layer masking (35 hand-built epoch windows on 14 stars masking
  2,811 points, plus per-candidate literature checks): RS Oph's
  seven eruptions all masked, zero groups; V840 Cen's published
  1932/1984 outbursts masked and not re-reported. 73 stars flagged
  with corroborated post-masking groups (165 groups); 22 dossiers
  built. Confirmed discoveries: 0. One unresolved candidate: OY Cyg,
  a ~3.3 mag, 3-year elevated state (1946-49) on a star with a
  three-way historical identity tangle (adjudication in
  `candidates/symb_oy_cyg_adjudication.md`). AS 281 weakened by
  comparison-star brightening on its own plates; V840 Cen's 1916
  group refuted by the literature (HD 115842 halo / blend family,
  invisible to AFLAGS - the bflags lesson); RR Tel's group is band
  mixing on a red Mira symbiotic. Helium critiques: 1 of 3 completed
  (V840 Cen: NEEDS MORE EVIDENCE, adjudicated refuted); OY Cyg and
  AS 281 CRITIQUE BLOCKED by the free-tier daily quota (HTTP 429)
  after service unavailability - held, not cleared. Side errand
  closed: T139508061's 1932 faint episode is a bright-end
  plate/calibration artifact, not an eclipse (own aperture
  photometry: only +0.37/+0.50 mag vs in-frame neighbours).
  VSX cross-match fixed via vsx.aavso.org (query.votable +
  detail.top; ElementTree parsing). Code: `code/build_symbiotic_targets.py`,
  `code/run_symbiotic_screen.py`, `code/build_symbiotic_dossiers.py`,
  `code/finish_dense_fields.py`; run data in
  `runs/2026-12-21-symbiotic-screen/`.

- **2026-12-21 - First field screen (RY Cnc field, all 517 refcat
  sources).** Full report:
  `runs/2026-12-21-field-screen.md`. Headlines: 1,858,345 rows,
  131,723 detections, 75 candidate-eligible sources (>= 100 surviving
  detections), median detection rejection rate 55.5%. Six candidate
  flags (4 eruption, 1 scatter, 1 faint episode, 0 trend); five
  dossiers built (`candidates/src_472_`, `src_052_`, `src_461_`,
  `src_274_scatter_`, `src_184_faint_episode_dossier.md`). All four
  eruption candidates were single-series artifacts: three share an
  AFLAGS signature (LARGE_DRAD + BAD_PLATE_QUALITY, bits outside
  DASCH's standard set) on series-i plates in 1934, and the fourth
  (source 472) is a permanent Damon North Red vs Blue band offset for
  a red star, refuted by same-night cross-series plates inside its own
  dossier. Helium critiqued the top two dossiers (472, 52): KILL on
  both, both substantiated on adjudication, and the 52 critique caught
  a real screen defect (best-group-only reporting had hidden a
  +4.87 mag outlier). One candidate left unresolved: T139508061
  (id 184), a same-night two-plate dip in 1932 on a saturated-regime
  bright star. Code: `code/run_field_screen.py`,
  `code/analyze_screen.py`, `code/build_dossiers.py`; per-source
  stats in `runs/2026-12-21-field-screen/`.

- **2026-12-21 - Vanished-star screen (RY Cnc field, cached data).**
  Full report: `runs/2026-12-21-vanished-screen.md`. The
  non-detection analysis the field screen did not run: per-source
  detection fractions by era against each plate's limiting
  magnitude, over all 517 sources (1,858,345 rows; 1,726,622
  non-detection rows, all with finite limits). Only 105 sources
  (20%) have the strong pre-1936 detections a vanishing claim
  needs. One flag, in the pre-segregated bright-end regime:
  T139529631 (id 251), apparently absent from 583 deep late
  plates - and killed at every stage. It has 514 raw late
  detections; the cut chain (standard AFLAGS pass rate 6.96%
  pre-1950 vs 1.56% post-1950, z = 4.72; separation cut on
  saturated centroids; one defect cut) manufactured the absence.
  APASS (7.70) and Gaia DR3 (G = 6.18 at 1.06 arcsec) show the
  star at its early brightness today. Zero survivors, zero
  faded-class flags. Helium critiqued the one dossier: KILL,
  substantiated on adjudication, and its arithmetic caught the
  hidden 1972 survivor (ir 12506, mag 8.97) the dossier's autopsy
  had left unidentified. Code: `code/run_vanished_screen.py`,
  `code/crossmatch_vanished.py`, `code/build_vanished_dossiers.py`;
  per-source stats in `runs/2026-12-21-vanished-screen/`.

- **2026-12-21 - LPV census, first slice outside M44 (Candidate 5).**
  Full report: `runs/2026-12-21-lpv-slice.md`. Five rich plane fields
  probed and screened for long-period variables (Cygnus, Cassiopeia,
  Perseus, Vulpecula complete; Scutum partial at 204/514 eligible
  sources): 567 eligible red sources fetched (APASS stdmag 9.5-15.5,
  color >= 0.9), 404 screened, 38 variable candidates, 30 with
  significant Lomb-Scargle periods (80-2000 d) after a per-series
  offset check and a shuffle/window check. Yield by class: known LPVs
  recovered 0 (no periodic candidate has a VSX entry within 20
  arcsec; VSX via vsx.aavso.org query.votable is the only working
  catalog route - Gaia TAP 503, CDS 404 - so novelty rests on VSX
  alone); confirmed period changers 0 (the era-split rule fired 8
  times, the top two were dossiered and Helium-critiqued: KILL on
  both, both substantiated and withdrawn, and the kills retire the
  changer statistic itself - formal HWHM errors exclude the dominant
  systematics); candidate new LPVs 18, all in Cygnus and all
  unverified, under a field-level caveat (the Cygnus noise floor is
  inflated ~4x over its comparison stars, and its variable fraction
  is 42% vs 2-4% in the other fields). Most interesting object:
  cyg 181 (N03311001107), P = 112.9 d, amplitude 1.53 mag, the one
  candidate that survives every internal check. Five dossiers in
  `candidates/lpv_*`, two with critiques and adjudications. Code:
  `code/probe_lpv_fields.py`, `code/run_lpv_screen.py`,
  `code/analyze_lpv.py`, `code/analyze_lpv_series_check.py`,
  `code/analyze_lpv_window_check.py`, `code/build_lpv_dossiers.py`;
  run data in `runs/2026-12-21-lpv-slice/`.

## Access notes

- Reads are public API calls through daschlab / the DASCH web API.
  Session-based work caches fetches on disk; the dimming and vanished
  runners fetch through the API client directly and count every
  request (per-field api_requests.json; monthly ledger in
  runs/api-usage-YYYY-MM.json).
- API key (updated 2026-12-22): Peter Williams (DASCH) advises always
  using one. Keys come from a Starglass account (sign in at
  starglass.cfa.harvard.edu; the head-and-shoulders menu shows the
  key). No key obtained yet - account creation is Alex's action; the
  pipeline loads a key automatically when present
  (code/dasch_fetch.py). Registered limits: 100 requests/second, 200
  concurrent, 100,000 requests/month quota. December 2026 usage:
  ~21,471 requests (Davey pipeline).
- Fetching is parallel by default (--workers 24; ramp until the limit
  bites, then back off, per the maintainer's guidance).
- Bulk downloads are the maintainer-endorsed route for archive-scale
  work; see bulk-access.md and bulk/.
- Nothing was submitted or uploaded anywhere except this repository.

## License

Copyright 2026 Alex Dowlen.

- **Code** (scripts and programs): [MIT](LICENSE). Use it for anything; keep the copyright notice.
- **Our results and write-ups** (tables, figures, notes and reports we made): [Creative Commons Attribution 4.0](LICENSE-CC-BY-4.0.txt). Use them for anything; credit Alex Dowlen, link to this repository, and say if you changed them.

**Not ours to license:** light curves, plate pictures and catalog values from DASCH (Harvard College Observatory), and data from other sources such as Gaia, APASS, AAVSO and NASA/IPAC. Those stay under their owners' terms. For DASCH, see its [citation page](https://dasch.cfa.harvard.edu/citing/).
