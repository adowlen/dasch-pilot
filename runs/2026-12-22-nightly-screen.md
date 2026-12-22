# DASCH nightly screen - run report (2026-12-22)

Second night of the standing nightly screen, worked in queue order:
pending critiques first, then Program A (3 new off-plane dimming
fields), Program C piggyback on those fields, then Program B
(Scutum LPV completion). **Headline: no new candidates, and one
pending candidate closed.** AS 281's blocked Helium critique finally
ran and its findings, verified against the dossier, kill the
candidate. OY Cyg's critique is still blocked (quota, then service
availability). Nothing tonight meets the report-to-Alex bar
(a candidate surviving critique), so this file is the record.

## Pending critiques (queue's first item)

- **AS 281 - critique obtained, adjudicated, KILLED.** Retried after
  the free-tier daily quota reset (01:02 MST). The call completed:
  model_version `gemini-helium` verified, ~61,700 thinking tokens.
  Caveat: finish_reason CONTINUATION and the saved text ends
  mid-sentence in Statistical Objection 4; the template's later
  sections were not delivered. Verdict recommendation: KILL.
  Davey verified the load-bearing findings against the dossier:
  the magnitude-matched comparison star S301232146369 brightens on
  10 of 10 deviant plates (mean -1.221 mag, t = -8.65 - arithmetic
  re-derived exactly), the brighter comparison shifts -0.204 mag,
  forming a magnitude-ordered systematic; the headline +3.81 mag
  rests on the single plate mf 40267; and the dossier's "28 nights"
  are 0.01-yr bins over 40 unique calendar dates (verified by
  extraction). Full adjudication:
  `candidates/symb_as_281_adjudication.md` (Update 2026-12-22).
  AS 281 is closed: plate-era photometric systematic, not an
  eruption.
- **OY Cyg - critique still BLOCKED.** Retry 1 at 23:58 MST: HTTP
  429 (free-tier daily quota, limit 20, not yet reset). Retry 2 at
  01:02 MST, after the reset: both attempts HTTP 503 UNAVAILABLE
  (Helium high demand). No critique text produced; the on-disk
  response files hold only error payloads (checked before declaring
  failure, per the standing rule). OY Cyg remains UNRESOLVED and
  first in the critique queue for the next run. Status note added
  to `candidates/symb_oy_cyg_adjudication.md`.

## Program A - off-plane dimming, batch 2

Three new 3x3-grid fields (850-arcsec patches, ~1.2 sq deg each),
all |b| > 20 deg, none previously screened. Same pipeline as the
Dec 21 slice: DASCH standard cuts with detections-only rejection
accounting, detector v1 as run, then the v2 rescreen from saved
arrays, injection-recovery per field, and the near-miss pass.

| field | centre (RA, Dec) | b (deg) | census sources | fetched B 9.9-14.1 | eligible |
|---|---|---|---|---|---|
| uma | 165.00, +55.50 | +55.2 | 1,600 | 106 | 97 |
| boo | 215.00, +35.00 | +69.5 | 1,717 | 128 | 78 |
| her | 257.00, +32.00 | +34.8 | 4,982 | 222 | 191 |
| total | | | 8,299 | 456 | 366 |

Fetched light curves: 1,262,283 rows, 607,808 detections, zero fetch
errors. Median per-field detection rejection rate: uma 34.3%,
her 36.7%, boo 83.6% (boo's extract is by far the most
rejection-heavy of the eight fields screened to date; its eligible
yield, 78 of 128 fetched, reflects that).

**Result: zero dimming candidates.** 270,780 sliding windows tested
(detector v2); no source in any field shows a sustained dimming of
>= 1 mag lasting >= 5 yr under v1 or v2. No dossiers, no new
critiques - nothing survived to build them for.

Injection-recovery (detector v2, 60 trials per field, 160 valid):
overall 126/160 (79%); Liu box (12-20 yr) 83/102 (81%). Per field:
uma 46/56, boo 37/53, her 43/51. Consistent with batch 1's 81%.

Near misses (deepest window per field, gates relaxed): uma 0.42 mag
(N212311114, 1954-1970, cover 0.12); her 0.56 mag
(APASS_J170527.8+322625, 1952.5-1957.5, cover 0.60, 0 series at
depth). One boo source clears the depth floor: **N1332233332**
(stdmag 13.47), 1956-1972 (16 yr), depth 1.13 mag on 10 points -
but cover is 0.25 (gate: >= 0.50) and frac_faint 0.60 (gate:
>= 0.70), so it fails two acceptance gates by wide margins. It is
recorded as a watch item in the leo N202300142 sense, not a
candidate.

Cumulative Program A: 779 eligible sources over 8 fields, zero
events; at the measured mean completeness (~0.80) the Poisson 95%
upper limit tightens to ~0.48% of B 10-14 off-plane stars showing
a >= 1 mag, >= 5 yr dimming in their DASCH baseline.

Data: `runs/2026-12-22-dimming-batch2/<field>/` (census.json,
stats.jsonl v1, stats_v2.jsonl, injections_v2.json, near_miss.json,
survivor arrays). Code change: the four dimming scripts now take
the run directory from `DASCH_RUN_DIR` (default unchanged), and
`run_dimming_screen.py` gained the three new field definitions.

## Program C - vanished-star piggyback (batch-2 fields)

New runner `code/run_vanished_dimming.py` applies the Dec 21
vanished statistic (`run_vanished_screen.process_source`, unchanged)
to the same 456 fetch-band sources, re-fetching full light curves
through the API client (the dimming screen keeps only post-cut
arrays). Scope note: unlike the Dec 21 run, which covered all 517
refcat sources of its field, this piggyback covers only the dimming
fetch band (B 9.9-14.1); a vanished star outside the band is
invisible to it by construction.

**Result: zero flags.** 371 of 456 sources are screenable-early
(>= 8 strong pre-1936 detections spanning >= 4 yr): uma 100/106,
boo 65/128, her 206/222. No candidate_vanished, no
candidate_vanished_bright_end, and no faded-class flags in any
field (1,262,283 rows examined). Data:
`runs/2026-12-22-vanished-batch2/` (per-field stats.jsonl,
summary.json).

First launch of the runner failed on all 456 sources with
KeyError('exp_local_id') - the API light-curve table has no such
column and the statistic does not use it. The run was stopped, the
column dropped, the bad stats deleted, and the rerun completed
clean (zero errors). The failed pass is recorded here rather than
smoothed over.

## Program B - LPV census: Scutum completed

The Dec 21 slice left Scutum partial (204/514 eligible). Tonight's
resume fetched the remaining 310; the field is now complete at
514/514 (327 screened after the >= 60-detection floor). Updated
analysis (`analyze_lpv.py sct`, then the per-series check):

- 9 variable candidates, 6 with significant periods (FAP < 0.01).
- **All 6 periodics sit at P = 361.0-362.5 d, and every one is
  flagged as the 365.25 d seasonal alias.** Amplitudes 2.2-4.0 mag.
  Six unrelated sources sharing the annual alias is a sampling
  family, not six LPVs.
- The per-series check settles it: all 6 are
  `series_artifact_suspect`; after per-series median demeaning,
  every period collapses (best FAP 0.31-0.73, none significant)
  and the era-split changer count drops from 1 to 0. The one
  nominal "changer" (lid 10398, S30030131159) is a member of the
  alias family; its era split compared two alias fits.
- VSX cross-match (vsx.aavso.org query.votable, the working route):
  no entry within 20 arcsec for any of the 6 - moot, given the
  artifact verdict. Novelty would have rested on VSX alone.
- The window/shuffle check found no cluster targets under its
  criteria (its clustering is defined on non-alias shared periods);
  the alias flags plus the series check carry the conclusion.
- Yield for the completed field: known LPVs recovered 0, period
  changers 0, candidate new LPVs 0. Scutum adds nothing to the
  candidate list; the slice's interesting object remains cyg 181
  from Dec 21.

Bookkeeping repairs made along the way (both verified): the sct
window check overwrote `runs/2026-12-21-lpv-slice/window_check.json`
with an empty list; the Dec 21 original (13 entries) was restored
from the GitHub copy. `lpv_summary.json` was regenerated as the
combined 5-field summary (cyg/cas/per/vul from the preserved
main-4 summary plus tonight's annotated sct results; 35 periodic
candidates), and the sct-only annotated summary is saved as
`lpv_summary_sct_full.json`.

## Files

- This report; per-field data under
  `runs/2026-12-22-dimming-batch2/` and
  `runs/2026-12-22-vanished-batch2/`; LPV updates under
  `runs/2026-12-21-lpv-slice/` (stats_sct.jsonl completed,
  lpv_summary.json combined, lpv_summary_sct_full.json,
  analyze_sct_full.out, series_check_sct.out, window_check_sct.out).
- Code: `code/run_vanished_dimming.py` (new); `DASCH_RUN_DIR`
  override in `code/run_dimming_screen.py`,
  `code/rescreen_dimming.py`, `code/run_dimming_injections.py`,
  `code/dimming_near_miss.py`; new field definitions (uma, boo,
  her) in `run_dimming_screen.py`.
- Critiques: `candidates/symb_as_281_dossier.critique.md` +
  `.gemini-response.json` (new, truncated at CONTINUATION - see
  adjudication); adjudication updates in
  `candidates/symb_as_281_adjudication.md` and
  `candidates/symb_oy_cyg_adjudication.md`.
- Nothing submitted, registered, or emailed anywhere; public data
  reads and free-tier Gemini only.
