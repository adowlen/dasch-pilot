# Program B: decision memo on the next direction

For Alex Dowlen, 2026-12-23. Prepared by Davey from the project files
(pilot-design.md, nightly-queue.md, critique-stage.md,
runs/2026-12-21-lpv-slice.md, runs/2026-12-22-campaign-phase.md,
runs/2026-12-22-cep-probe.md, runs/api-usage-2026-12.json,
candidate-menu.md). Anything not directly in those files is labeled
[inference].

## 1. What Program B has established, and what it cost

Program B is the LPV census: Candidate 5 from the Dec 21 menu,
screening rich Galactic-plane fields for long-period variables on
DASCH's century baseline, with era-split period comparison to catch
secular period changers.

**Established:**

- **Seven fields probed, six screened, zero live finalists.** The
  Dec 21 slice fetched 567 eligible red sources across cyg, cas,
  per, vul and a partial sct (204 of 514 eligible; aql was probed
  only). Thirty sources reached significant periodicity. Eighteen
  were classified candidate new LPVs, all in Cygnus. The Dec 22
  campaign then killed all 18: five with Helium concurrence (cyg
  181, 492, 30, 1479, 167), thirteen on the project's own data
  checks. The Dec 22 evening Cepheus probe (82 eligible, 82
  fetched, 76 screened) produced 3 periodic candidates, all
  screen-killed before dossier stage. No LPV candidate from any
  field is currently a finalist.
- **The artifact families are now characterized, and they are the
  real product so far.** (a) The 1953 j-series bad-plate family:
  same-night swings of 1.4-3.6 mag, extremes carrying AFLAGS bit 8
  (BAD_PLATE_QUALITY), which is not in the standard cut set.
  (b) Depth censoring at the plate threshold: candidates sit at
  stdmag ~15, shallow plates register them only near maximum, and
  that manufactures periodicity (Spearman(mag, lim) +0.50 to +0.87
  across the Cygnus 18). (c) Window attraction: clustered periods
  around ~131 d and the annual window (all three Cepheus claims
  sat at 356-363 d). (d) A brighter neighbor 4.1 arcsec away,
  invisible to the APASS refcat, caught only by the Gaia DR3 cone
  (cyg 30).
- **The finalist rule exists and now runs at screen time.** A
  periodic candidate is not a finalist unless its period survives
  the bits 8/24 cut at FAP < 0.01 within 5% of the claimed period;
  red/threshold sources must also reproduce on deep plates only,
  and deep-only reproduction counts only on the jointly clean
  subset (the cyg 167 lesson). Cepheus was the proof: its three
  candidates died in `code/finalist_check.py` with no dossiers
  built and no critiques spent.
- **Field character dominates yield.** Cygnus produced variable
  candidates from 42% of screened sources; Cassiopeia 2.4%,
  Perseus 2 of 52, Vulpecula 1 of 49. The slice report calls this
  the run's most important methodological result: field selection
  and per-field noise character matter at least as much as source
  physics. All seven fields so far are |b| < 8 plane fields.
- **Two honest gaps in the result.** First, the slice recovered
  **zero known LPVs**: no periodic candidate had a VSX entry of
  any type within 20 arcsec, so the pipeline's recovery rate on
  real LPVs has never been measured. The null is uncalibrated; it
  cannot yet distinguish "the plane fields hold no findable new
  LPVs" from "the screen, as gated, would not pass a real one."
  Second, the period-changer statistic was retired by the two
  Helium kills (HWHM peak widths are not period uncertainties
  under systematics); its specified replacement (bootstrap or
  systematic-aware errors, a measured false-positive rate on
  control fields) has not been built [inference: no run record
  shows it built]. One dossier, cas 1739 (era periods 376.7 vs
  279.3 d, incoherent after demeaning), sits unresolved with no
  claim.

**Cost:**

- **API requests: 709 on Davey's ledger** (617 for the Dec 21 LPV
  slice, 92 for the Cepheus probe; runs/api-usage-2026-12.json).
  The Dec 22 Cygnus adjudication campaign added no comparable
  fetch cost: the curves were already ingested, and re-screening
  an ingested field costs no new API calls (candidate-menu.md).
  Against the December total of ~32,400 of 100,000 (queue ledger,
  both drivers), Program B's field work is about 2%.
- **Time: parts of three session blocks across two days** (Dec 21
  slice, shared with the symbiotic and field screens; Dec 22
  daytime campaign phase, shared with Program A batch 4; Dec 22
  evening, the cyg 167 critique retry plus the Cepheus probe).
- **The expensive input was dossier labor, not requests**
  [inference from the run records]: 18 full dossiers built or
  upgraded, each with the campaign's upgrade checks (bflags read,
  finalist rerun, depth split, all-neighbors, Gaia cone, VSX
  re-check), five Helium critiques landed and adjudicated in
  writing, thirteen further written adjudications. That cost is
  exactly what the screen-time finalist rule now prevents.

## 2. Three options

### Option 1: Finish Scutum, then keep probing plane fields

Complete the one unfinished field (sct has 310 of 514 eligible
sources unfetched; it is the richest eligible set of the slice),
including the artifact checks its one preliminary candidate
(S3003012580, P = 362.1 d, 4.0 mag amplitude, never checked) never
received, then continue with fresh plane fields under the
screen-time finalist rule.

- **Question it answers:** is the plane-field LPV null general, or
  was Cygnus a bad field? Each additional field is another draw
  from the same regime.
- **Expected yield:** on the Cepheus pattern, roughly 3 periodic
  candidates per 80 fetched, all expected to die at screen time.
  A surviving finalist is possible but is not the base case
  [inference]. The certain yield is a firmer null and more
  field-noise characterization.
- **Cost:** ~310 fetches to finish Scutum (one request per source
  by the ledger convention, so ~320 requests with querycat), one
  evening session; a fresh field costs what Cepheus cost (~92
  requests, one session). Dossier labor near zero unless something
  survives the finalist rule.

### Option 2: One mid-latitude control field with known LPVs in it

Probe and screen one field at |b| roughly 10-35, chosen so that
catalogued (VSX) LPVs fall inside it, with the identical screen
and the screen-time finalist rule. DASCH's own commissioning
census ran on the M44 field (b about +32); an M44-adjacent or
comparable mid-latitude field is the natural hunting ground
[inference: field choice needs one probe pass to confirm eligible
counts and known-LPV content].

- **Question it answers:** the calibration question the whole
  census turns on. Would this pipeline, as now gated, recover
  LPVs that are certainly there, and do the plane artifact
  families (1953 j-series, depth censoring, window attraction)
  weaken off the plane? It also gives the retired changer
  statistic's replacement its control field: known-LPV era splits
  measure the rule's false-positive behavior on real variables.
- **Expected yield:** recovery (or non-recovery) of the field's
  known LPVs is a result either way, and it converts the existing
  seven-field null from an anecdote into a bounded statement. Any
  new candidate that survives the finalist rule at mid-latitude,
  where crowding and threshold effects are weaker, starts with a
  cleaner prior than any plane candidate did [inference].
- **Cost:** one probe plus one screen: Cepheus-scale, ~100-600
  requests depending on the field's eligible count [inference:
  scaled from the cep probe's 92 for 82 eligible and the slice's
  field sizes], one evening session. Dossier labor only for
  anything that survives, plus short recovery notes on the known
  objects.

### Option 3: Wind Program B down and feed Program A

Close the census at seven fields, keep the finalist rule and
`finalist_check.py` as standing infrastructure, and give the
session capacity Program B probes have used (about one evening
session per probe) to Program A, which is mid-campaign at 4,334
eligible stars, 0 events, and a ~0.10% upper limit that tightens
with every field.

- **Question it answers:** none for Program B; it banks the
  methodological yield (artifact families, finalist rule,
  field-character finding) and spends the time where the flagship
  limit is still moving.
- **Expected yield:** Program A gains roughly 2-3 fields per
  freed session on top of the nightly batches [inference: a probe
  session and a batch session are comparable blocks in the run
  records]. The cost is real: the LPV null stays at seven plane
  fields, uncalibrated, and the known-LPV recovery question stays
  open indefinitely. Scutum stays 60% unfetched.

## 3. Recommendation

**Option 2: one mid-latitude control field with known LPVs in it,
screened exactly as Cepheus was.**

Reasons, in order of weight:

1. **It is the only option that makes the existing result mean
   something.** Seven plane fields produced zero finalists and
   zero recovered known LPVs. Until the pipeline is shown to pass
   a real LPV, the null cannot be quoted as a property of the sky
   rather than of the screen. One control field settles which.
2. **It is cheap because of work already paid for.** The finalist
   rule runs at screen time; Cepheus cost 92 requests and no
   dossiers. The control probe is the same shape of spend, and
   its candidates, real or artifact, resolve at the screen.
3. **Its outcome decides Program B's fate on evidence.** If known
   LPVs are recovered and nothing new survives, Option 3 becomes
   the obvious next step and the wind-down statement writes
   itself. If candidates survive at mid-latitude, Program B has
   a direction with a cleaner prior than the plane ever offered.
   Option 1, by contrast, spends the same session re-measuring
   the regime whose artifacts are already characterized, and
   Option 3 spends nothing but leaves the calibration question,
   the one the census was built to answer, permanently open.

Suggested first move if Alex approves: a probe-only pass over two
or three candidate mid-latitude fields (refcat plus exposure
counts plus a VSX cone census of each, no fetches), pick the one
with the most catalogued LPVs per eligible source, and screen it
the following session.
