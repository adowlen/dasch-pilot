# DASCH daytime screen - 2026-12-22

Extra daytime session running the nightly queue early (Alex's
request). Scope: the pending OY Cyg critique first, then Program A
batch 3 (three new off-plane dimming fields), Program C piggyback on
the same fields, and Program B's last probed field (Aquila). Free
Gemini tier only; nothing submitted or registered anywhere.

**Headline: no surviving candidates. The pending-critique queue is
now empty - both open symbiotic candidates are closed as kills, and
the one new vanished flag from this batch is also killed.**

## 1. OY Cyg critique: landed, KILL, candidate closed

The blocked Helium critique for OY Cyg (symbiotic screen, Dec 21)
ran on the first attempt this session: model_version verified
`gemini-helium`, ~62,970 thinking tokens, finish_reason CONTINUATION
(text ends mid-sentence in Statistical Objection 4; the delivered
portion is complete through the verdict and the load-bearing
objections). Verdict recommendation: **KILL**.

Adjudication (full text in
`candidates/symb_oy_cyg_adjudication.md`, Update 2026-12-22): every
load-bearing claim checked against the survivor array. The decisive
check is our own: measured magnitude is a step function of plate
depth across all 364 survivors - plates with limiting mag < 15.5
read median 11.94-12.18 (n=115); plates >= 15.5 read 15.37-15.61
(n=249); Spearman(mag, lim) = 0.79; no point on a plate deeper than
15.5 reads brighter than 14.71. Same-night control: on 1947-07-15
the deep plate j 1591 (lim 16.29) reads 15.19 while the shallow
j 1592/j 1593 (lim 13.34/14.33) read 11.85/11.81 at nearly identical
instrumental mag. Every bright point in the 83-year curve sits on a
shallow plate. **Ruling: plate-family color-term calibration
artifact on a very red star (color 2.87). OY Cyg is CLOSED.**

Screen upgrade recorded: for very red sources (color >= ~2),
corroboration must include deep plates (limiting_mag_local >= 15.5
or within ~0.5 mag of the source's deep-plate level); a bright group
carried only by shallow plates is a plate-family artifact until
shown otherwise.

## 2. Program A batch 3: three new fields, zero candidates

Fields (never previously screened; |b| > 20 deg; detector v2,
standard cuts, detections-only accounting):

| Field | Center (RA, Dec) | b | Census | Fetched | Eligible | Rows | Detections | Windows |
|---|---|---|---|---|---|---|---|---|
| dra | 260.0, +62.0 | +34.4 | 3,474 | 220 | 188 | 721,227 | 338,989 | 148,099 |
| lyn | 125.0, +48.0 | +34.3 | 2,667 | 176 | 162 | 593,813 | 316,866 | 121,382 |
| cvn | 197.0, +45.0 | +71.8 | 1,518 | 108 | 96 | 311,653 | 150,091 | 73,854 |
| **Batch** | | | **7,659** | **504** | **446** | **1,626,693** | **805,946** | **343,335** |

Median detection rejection rate 33-36% per field. Zero events under
detector v1 and v2. Injection recovery (v2): 139/170 = 82% overall;
in the Liu box (12-20 yr, >= 1.0 mag) 90/105 = 86%; per field
81-84% overall. Deepest real dimming anywhere in the batch:
dra N1121302437, 0.777 mag over 1910-1926 on 8 points (cover 0.44,
1 series) - below the floor, a watch item for a deeper pass, not a
candidate. (This is the bright neighbor of the Program C flag
below; see the adjudication for its role there.)

**Cumulative Program A: 1,225 eligible sources across 11 fields,
zero dimming events.** Poisson 95% upper limit at completeness
~0.81: **~0.30%** of B 10-14 off-plane stars per DASCH baseline
(was ~0.48% after batch 2). Still consistent with Liu's in-plane
rate; the flagship's value remains the completeness-measured null
plus whatever a much larger denominator buys.

## 3. Program C batch 3: one flag, cross-match KILL, adjudicated

Vanished screen on the batch-3 fields (`code/run_vanished_dimming.py`,
now with a `DASCH_VANISHED_DIR` override): 481 of 504 band sources
screenable-early. Flags: **1 candidate_vanished** (dra), 0 faded.

The flag: **APASS_J171544.5+620038** (dra local_id 33; RA 258.93553,
Dec +62.01063; APASS stdmag 14.03). 19 good early detections
(median 13.76) to 1940.66, then zero post-cut detections across 160
deep late opportunities. Full dossier:
`candidates/src_033_vanished_dossier.md`; adjudication:
`candidates/src_033_vanished_adjudication.md`. Outcome: **KILLED**,
in three independent layers:

- **Cross-match (script verdict KILLED):** APASS stdmag 14.03 vs
  early DASCH median 13.76 (+0.27). Gaia geometry is stronger: no
  Gaia source within 5.4 arcsec of the candidate; the two Gaia
  sources in the clump sit 0.37 and 0.19 arcsec from the two
  neighboring refcat entries.
- **Cut autopsy:** unlike the Dec 21 bright-end case, the absence is
  NOT manufactured by the cuts - the raw table holds only 2 late
  detections (1986.25, 1988.43, at normal brightness).
- **Helium critique (landed on retry after a 503; verdict KILL;
  model_version verified) + adjudication:** the critique caught
  that the dossier's cut-6 check examined only the nearest neighbor.
  The brighter entry N1121302437 (7.8 arcsec) carries **521 good
  detections spanning 1896-1989, 328 of them in 1950+, including one
  on the dossier's own first deep-absence plate**. The clump's flux
  never left the plates; the pipeline filed it under the neighbor's
  name in the late era. The critique also caught two real dossier
  defects (early-window statistics quoted unscoped: 0.28 vs the
  decade table's 0.106; 19/39.0 yr early-window figures presented as
  whole-sample), both substantiated and converted into screen
  upgrades (see the adjudication). VSX route failed twice this run
  (RemoteDisconnected, then 403); moot post-kill.

## 4. Program B: Aquila screened, yield zero; all probed fields done

Aquila (287.5, +6.0; probed Dec 21): 61 eligible red sources
fetched, 60 screened, 58 with >= 60 detections, 2 variable
candidates, 1 significant periodic: APASS_J190925.8+061220,
P = 368.0 d, FAP 5.5e-08, amplitude 0.45 mag - alias-flagged to the
365.25 d seasonal period, and the per-series check **kills it**
(period collapses to 135.1 d at FAP 0.998 after per-series
demeaning; series_explained = True). VSX: no entry within
20 arcsec. Yield zero.

With Aquila done, **all six probed LPV fields are screened**
(cyg, cas, per, vul, sct, aql). Combined summary regenerated:
36 periodic candidates program-wide, of which the Dec 21 slice's
18 candidate new LPVs (all Cygnus) remain the program's open
objects; cyg 181 (N03311001107) is still the most interesting.
Program B's next field must be newly probed - the queue now says
so.

## 5. Code changes this session

- `code/run_dimming_screen.py`: batch-3 fields (dra, lyn, cvn)
  added to FIELDS.
- `code/run_vanished_dimming.py`: `DASCH_VANISHED_DIR` env override
  for the output directory (defaults unchanged).
- `code/crossmatch_vanished.py`: `DASCH_VANISHED_RUN_DIR` env
  override for the run directory (defaults unchanged).

## 6. State after this session

- Pending Helium critiques: **none.** OY Cyg KILLED (closed),
  AS 281 KILLED (closed Dec 22 nightly), src_033 KILLED (closed).
- Program A cumulative: 11 fields, 1,225 eligible, 0 events,
  95% upper limit ~0.30%.
- Program B: all probed fields screened; next field needs a probe.
- Standing by the queue rule, nothing in this report is reported to
  Alex as a discovery: there are no survivors. The session's news
  is bookkeeping - the queue is clear and the screens are sharper
  (deep-plate corroboration rule for red sources; all-neighbors
  cut 6; scoped early-window statistics).
