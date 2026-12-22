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
- Batch 3, 2026-12-22 daytime (runs/2026-12-22-daytime-screen.md): dra (260.00, +62.00, b +34.4; census 3,474, fetched 220, eligible 188), lyn (125.00, +48.00, b +34.3; census 2,667, fetched 176, eligible 162), cvn (197.00, +45.00, b +71.8; census 1,518, fetched 108, eligible 96). Zero dimming candidates under detector v1 and v2; v2 injection recovery 139/170 overall (82%), 90/105 in the Liu box (86%). Cumulative Program A: 1,225 eligible across 11 fields, 0 events, Poisson 95% upper limit ~0.30%. Program C piggyback on the same 504 band sources: 481 screenable-early, 1 vanished flag (dra src_033, killed same day - see Program C). Watch item (not a candidate): dra N1121302437, 0.777 mag / 1910-1926, cover 0.44, 1 series.

Next fields: choose unscreened off-plane fields with dense DASCH coverage (many plates, long baseline), 2-3 per night, record each field's center and source count here as screened.

## Program B - LPV census fields

Long-period variables outside M44: Lomb-Scargle 100-1,000 days plus era-split period comparison (period changers are the prize). Fields from the Dec 21 LPV slice first (runs/2026-12-21-lpv-slice.md); add 1 new field per night after Program A's fields, as time allows.

Status 2026-12-22: Scutum COMPLETED (514/514 eligible, 327 screened). Its 6 significant periodics are all at 361-362.5 d, all alias-flagged to 365.25 d, and all killed by the per-series check (series_artifact_suspect; changers 1 -> 0). Yield zero. All five slice fields are now complete; the next Program B step is a new field (aql was probed Dec 21: 61 eligible red sources, unscreened).

Status 2026-12-22 (daytime): Aquila SCREENED (61 fetched, 60 screened, 58 with >= 60 detections). Its one significant periodic, APASS_J190925.8+061220 (P = 368.0 d, FAP 5.5e-08, amplitude 0.45 mag), is alias-flagged to 365.25 d and killed by the per-series check (period collapses to 135.1 d at FAP 0.998 after demeaning; series_explained = True). Yield zero. All six probed fields (cyg, cas, per, vul, sct, aql) are now screened; combined summary 36 periodic candidates program-wide, with the Dec 21 slice's 18 candidate new LPVs (all Cygnus, incl. cyg 181 = N03311001107) still the open objects. The next Program B step is to PROBE a new field - no probed backlog remains.

## Program C - Vanished-star piggyback

On every field fetched for A or B, run the vanished-star screen (code/run_vanished_screen.py) on the same data at no extra fetch cost. Survivors after the Gaia cross-match get dossiers like any other candidate.

Batch 3 piggyback, 2026-12-22 daytime (runner code/run_vanished_dimming.py on the dra/lyn/cvn dimming sessions): 481 screenable-early of 504 band sources, 1 vanished flag, 0 faded. The flag, APASS_J171544.5+620038 (dra local_id 33), is CLOSED KILLED: cross-match KILLED (no Gaia source within 5.4 arcsec; APASS at early brightness), Helium critique KILL, adjudicated in candidates/src_033_vanished_adjudication.md. Mechanism: a three-entry refcat clump over two real stars; the brighter neighbor entry N1121302437 carries 521 good detections through 1989 (328 in 1950+), so the flux never left the plates. Cumulative Program C flags: 2 (src_251 killed Dec 21, src_033 killed Dec 22).

Screen upgrades from the src_033 adjudication: cut 6 must check EVERY refcat entry within 15 arcsec (especially brighter ones), not only the nearest; dossiers must reconcile the screen record's early-window statistics (year <= 1935 scope) against the decade table before quoting a detection fraction or predicted yield; cross-match kills should cite the Gaia geometry, not only APASS magnitude agreement. Screen upgrade from the OY Cyg adjudication: for very red sources (color >= ~2), corroboration must include deep plates (limiting_mag_local >= 15.5 or within ~0.5 mag of the source's deep-plate level).

## Pending candidates

Retry these blocked critiques before spending free-tier quota on new candidates. Free tier only; check each .gemini-response.json on disk before declaring a call failed, and adjudicate any critique in writing before reporting. Neither candidate is cleared until its critique and adjudication are done.

- (none - the pending list is empty as of the 2026-12-22 daytime screen)

Closed:
- OY Cyg: critique obtained Dec 22 daytime (Helium, verified gemini-helium, ~62,970 thinking tokens, finish CONTINUATION; verdict KILL) and adjudicated KILLED - measured magnitude is a step function of plate depth across all 364 survivors (shallow plates median ~12.0, deep plates ~15.5, Spearman(mag, lim) = 0.79; same-night deep/shallow split on 1947-07-15, j 1591 vs j 1592/1593). Plate-family color-term calibration artifact on a very red star (color 2.87). See `candidates/symb_oy_cyg_adjudication.md`, Update 2026-12-22. Off the pending list.
- APASS_J171544.5+620038 (dra vanished flag, Dec 22 daytime): cross-match KILLED, Helium critique KILL (verified, finish STOP), adjudicated KILLED - refcat blend / detection-assignment artifact; see `candidates/src_033_vanished_adjudication.md`.
- AS 281: critique obtained Dec 22 (Helium, verified; text truncated at CONTINUATION after Objection 4) and adjudicated KILLED - substantiated plate-era photometric systematic (magnitude-matched comparison star brightens mean -1.221 mag on the candidate's own plates, t = -8.65). See `candidates/symb_as_281_adjudication.md`, Update 2026-12-22. Off the pending list.
