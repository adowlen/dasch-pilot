# DASCH Nightly Screen Queue

The nightly screen works this queue top to bottom, one night at a time. Every run updates this file (fields screened, candidates pending, candidates adjudicated) and the README run log, and pushes text outputs to GitHub (adowlen/dasch-pilot).

## Standing rules (every program)

- DASCH standard cuts with detections-only rejection accounting; AFLAGS are 1-based (see pilot-design.md). Read bflags before flagging: blend/halo contamination (the V840 Cen 1916 family, refuted Dec 21) is invisible to AFLAGS cuts, so blend-flagged points must be cut or down-weighted.
- Eruption/dimming corroboration must span at least 2 different plate series.
- Dossier EVERY flagged point/group, not just the best per source.
- Cross-match every candidate against VSX/known variables by the best working route available; novelty is UNVERIFIED if no route works that night.
- Top candidates go through the Helium critique scaffold (free tier only; check the .gemini-response.json on disk before declaring a call failed). Adjudicate each critique claim in writing.
- Report to Alex ONLY candidates that survive critique (verdict SURVIVES, or unresolved after adjudication with the open question stated). Routine nights are silent.
- Nothing is ever described as a discovery. Candidates are candidates until Alex says otherwise.

## Program A - Off-plane dimming search (flagship queue)

Liu 2026 covered |b| < 10 deg, B 10-13.5, 12-20 yr dimmings. This program covers |b| > 20 deg, B 10-14, sustained dimmings >= 1 mag lasting >= 5 years, with injection-recovery measured per field batch.

Fields screened:
- (the Dec 21 dimming slice records its fields in runs/2026-12-21-dimming-slice.md; continue from there, never re-screen a listed field)
- Batch 2, 2026-12-22 (runs/2026-12-22-nightly-screen.md): uma (165.00, +55.50, b +55.2; census 1,600, fetched 106, eligible 97), boo (215.00, +35.00, b +69.5; census 1,717, fetched 128, eligible 78), her (257.00, +32.00, b +34.8; census 4,982, fetched 222, eligible 191). Zero dimming candidates under detector v1 and v2; v2 injection recovery 126/160 overall (79%), 83/102 in the Liu box (81%). Program C piggyback on the same 456 band sources: 371 screenable-early, zero vanished/faded flags. Watch item (not a candidate): boo N1332233332, 1.13 mag / 16 yr, fails cover (0.25) and frac_faint (0.60) gates.

Next fields: choose unscreened off-plane fields with dense DASCH coverage (many plates, long baseline), 2-3 per night, record each field's center and source count here as screened.

## Program B - LPV census fields

Long-period variables outside M44: Lomb-Scargle 100-1,000 days plus era-split period comparison (period changers are the prize). Fields from the Dec 21 LPV slice first (runs/2026-12-21-lpv-slice.md); add 1 new field per night after Program A's fields, as time allows.

Status 2026-12-22: Scutum COMPLETED (514/514 eligible, 327 screened). Its 6 significant periodics are all at 361-362.5 d, all alias-flagged to 365.25 d, and all killed by the per-series check (series_artifact_suspect; changers 1 -> 0). Yield zero. All five slice fields are now complete; the next Program B step is a new field (aql was probed Dec 21: 61 eligible red sources, unscreened).

## Program C - Vanished-star piggyback

On every field fetched for A or B, run the vanished-star screen (code/run_vanished_screen.py) on the same data at no extra fetch cost. Survivors after the Gaia cross-match get dossiers like any other candidate.

## Pending candidates

Retry these blocked critiques before spending free-tier quota on new candidates. Free tier only; check each .gemini-response.json on disk before declaring a call failed, and adjudicate any critique in writing before reporting. Neither candidate is cleared until its critique and adjudication are done.

- OY Cyg, symbiotic eruption screen (Dec 21): dossier `candidates/symb_oy_cyg_dossier.md`, adjudication `candidates/symb_oy_cyg_adjudication.md`. Critique status: BLOCKED again Dec 22 - retry 1 hit the free-tier daily quota (HTTP 429), retry 2 after the reset hit HTTP 503 UNAVAILABLE twice (Helium high demand); no critique text produced. State: unresolved, a roughly 3.3 mag elevated state 1946.7-1949.9 (76 points, 3 series, 44 nights, comparison stars quiet, nothing in reachable literature); identity is a documented three-way historical tangle and the symbiotic classification is only "suspected." Still first in the critique queue.

Closed:
- AS 281: critique obtained Dec 22 (Helium, verified; text truncated at CONTINUATION after Objection 4) and adjudicated KILLED - substantiated plate-era photometric systematic (magnitude-matched comparison star brightens mean -1.221 mag on the candidate's own plates, t = -8.65). See `candidates/symb_as_281_adjudication.md`, Update 2026-12-22. Off the pending list.
