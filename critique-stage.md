# Critique Stage: Gemini Helium Adversarial Review

Stage 4 of the DASCH pilot pipeline, added 2026-12-21 at Alex Dowlen's
direction. It sits between triage (pilot-design.md, Step 3) and any
publication claim: the screen flags candidates, Davey builds an evidence
dossier per candidate, Gemini Helium receives the dossier blind and attacks
it, and Davey adjudicates. Helium is the critic of record in Alex's other
pipelines (fanfiction, since 2026-12-19) and plays the same role here:
the cold critic whose job is to kill the thing.

**Standing rule: the critique is an input to adjudication, never a
verdict.** Davey verifies every factual claim in a critique against the
data before acting on it (see Adjudication). Helium's measured
hallucination rate is higher than its predecessor's (18% vs 8% on
AA-Omniscience, per the connector doc), so this rule is load-bearing,
not ceremonial.

## Route and invocation

- Free tier only, through the existing helper
  `~/workspace/custom-connectors/custom.google-gemini/bin/gemini.py`
  (connector `custom.google-gemini`, billing-free project). The paid
  connector is never used for this stage; Alex closed the paid route on
  2026-11-25 and that closure governs here too.
- Model pinned: `gemini-helium`, thinking `xhigh`, `--max-tokens 250000`
  (the cap covers thinking tokens; a low cap ends xhigh calls with an
  empty reply). This mirrors the fanfiction critique invocation exactly:
  system instructions from a file, dossier as the prompt file.
- Provenance is mechanical, not attested: after every call, verify the
  helper output's `model_version` reads `gemini-helium`. A critique from
  any other serving model is saved with the mismatch noted at the top
  and does not count as a Helium critique.
- Scaffold: `code/critique_candidate.py` assembles the call, saves the
  raw helper output and the critique next to the dossier, and checks the
  on-disk response file before declaring failure (the exec wrapper can
  kill a long call at ~271s while the response completes on disk - the
  2026-11-18 lesson).

## Dossier contents checklist

A dossier is not ready for critique until every item below is present.
The checklist exists because Helium can only attack what it is handed;
an incomplete dossier produces a critique of the dossier, not of the
candidate. (The dry run below is the standing example of exactly that.)

1. **Target identity**: catalog name and IDs, coordinates, reference
   catalog used (APASS for the pilot), refcat extract size, and the
   candidate claim stated in one sentence - what signal, on which
   points, found by which screen statistic.
2. **Light curve, pre-cut**: total rows, time span, detections vs
   non-detection rows (finite `magcal_magdep` count stated separately -
   most DASCH rows are limiting-magnitude rows, and a dossier that does
   not say so is misleading by omission), magnitude median / MAD /
   range over detections.
3. **Rejection summary**: every cut applied, in order, with the number
   of points each cut removed - never only the total. Standard
   rejections (AFLAGS bits 7/12/13/14/16), the separation cut, defect
   cut, meteor-series handling, each with its own count, plus the
   surviving row and detection counts.
4. **Post-cut statistics**: the screen statistics recomputed on
   surviving points only (robust scatter vs the field noise model,
   chi-square vs constant, Stetson indices, window/trend results as
   applicable), with the number of points that actually carry a usable
   per-point error stated - significance claims must name their n.
5. **Deviant points table**: every point the claim rests on - time,
   magnitude and error, plate number, series, AFLAGS - plus the same
   fields for the nearest-in-time normal points.
6. **Plate cutout references**: cutout file or session reference for
   every load-bearing plate, and a statement of what each cutout shows
   (real stellar image vs defect morphology). No cutout, no claim: a
   candidate whose deviant points have not been eyeballed on the plate
   is not ready for critique.
7. **Comparison-star behavior**: at least two non-variable comparison
   sources from the same plates / same series, with their scatter over
   the same span - the control that separates a star event from a plate
   or series event.
8. **Catalog cross-match**: VSX / GCVS / Gaia variability status, known
   type and period if any, nearest neighbor distance and the
   source-splitting check result (pilot-design.md cut 6), and the
   candidate's color vs the red-emulsion caution (cut 7).
9. **Look-elsewhere accounting**: how many sources the screen ran over
   to produce this candidate, and the candidate's rank among them.

## Blind-critique protocol

- Helium receives the critique instructions
  (`prompts/critique_prompt.md`, as the system file) and the dossier
  (as the prompt file). Nothing else: no Davey commentary, no prior
  candidates' outcomes, no statement of how much Davey likes the
  candidate, no hint of what verdict is wanted. The dossier states the
  claim; it does not argue for it.
- One dossier per call. Batching candidates into one call lets the
  critic grade on a curve and is forbidden.
- The critique comes back in the template's fixed structure: verdict
  recommendation (KILL / NEEDS MORE EVIDENCE / SURVIVES), strongest
  mundane explanation, numbered statistical objections with arithmetic,
  dossier audit, missing evidence, and the conditions under which the
  candidate is real.
- Davey saves the critique verbatim next to the dossier. He never edits
  a critique; his adjudication is a separate file.

## Adjudication

Davey rules on each critique finding, in writing, in an adjudication
note next to the critique:

- **Substantiated**: the finding checks out against the data or the
  plates. It stands and drives the next action (more evidence gathered,
  or the candidate killed).
- **Refuted**: Davey can show, from the data, that the finding is wrong
  (a misread number, a flag bit decoded incorrectly, a plate the critic
  said was unchecked that the cutout file covers). The refutation cites
  the data, not Davey's opinion.
- **Unverifiable from the dossier**: the finding turns on something
  neither the dossier nor the critique establishes. It converts into a
  missing-evidence item, not a win for either side.

**Verification rule for critique claims.** Any factual claim in a
critique - about DASCH, a flag, a plate, a catalog, a statistic - is
treated as an assertion to be checked against the primary source (the
light-curve table, the cutout, DASCH's reduction guide, the catalog)
before it is acted on or repeated. This is the same discipline Alex set
for external-model claims on 2026-11-17 and for Helium specifically on
2026-12-19: the inventions hide in the narrative sentences, and a
confident wrong fact in a critique is worse than no critique, because it
can kill a real candidate or wave through a defect.

Outcome rules:

- A candidate is killed by substantiated findings or by Davey's own
  data checks, never by the critique's recommendation line alone.
- A candidate survives the stage only when every substantiated
  objection has been answered with data and the cutout gate
  (pilot-design.md Step 3) has been passed. SURVIVES from Helium is
  permission to do that work, not a substitute for it.
- If the critique cannot be obtained on the free tier after one retry,
  the candidate waits as CRITIQUE BLOCKED. Nothing is published from an
  uncritiqued dossier. (Same free-only ladder as the fanfiction
  pipeline: one free call, one free retry, then blocked - never the
  paid route.)

## Dry run (2026-12-21)

`candidates/ry_cnc_dryrun_dossier.md` is a format test built from the
RY Cnc verification data: RY Cnc is a known variable, no discovery is
claimed, and the dossier deliberately presents the pipeline's one
extreme kept point (a single 1926 plate ~4.2 mag above the median) as
the test signal, with its gaps (no cutouts pulled yet, no comparison
stars, per-cut rejection counts not yet broken out) left visible rather
than papered over. The critique it produced is saved beside it as
`candidates/ry_cnc_dryrun_dossier.critique.md`, with the raw helper
output in `candidates/ry_cnc_dryrun_dossier.gemini-response.json` and
the exact prompt sent in
`candidates/ry_cnc_dryrun_dossier.assembled-prompt.md`.

Dry-run result (2026-12-21): a real Helium critique, served by
`gemini-helium` (verified in the response's `model_version`), finish
STOP, ~42,700 thinking tokens. Verdict recommendation: KILL - on the
dossier's audit gaps (no cutouts, no comparison stars, no cross-match)
and on two quantitative findings Davey has spot-checked against the
data: (1) the headline "11.6% rejected" is a share of all rows; of
measured detections the rejection rate is 39.8% (425 of 1,067), because
all 425 rejected rows were detections and no non-detection row was
rejected - the dossier's framing diluted the rate by 3.4x; (2) the
test point drives ~53% of the reported reduced chi-square of 10.1,
which falls to ~4.8 without it. One headline claim is deliberately
left as an open adjudication item: the critique notes the test point's
AFLAGS (8913024) has 0-based bit 7 set while the dossier's cut list
names bit 7 as HIGH_BACKGROUND, yet the point carries `reject = 0`.
Davey verified the raw facts (bit 7 is set; the point was kept) but
not which bit daschlab 1.1.2's standard rejections actually mask for
HIGH_BACKGROUND - the dossier may be mixing bit-numbering conventions.
That is the verification rule working as designed: the claim is
recorded, checked as far as the data goes, and not acted on past that.
