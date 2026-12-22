# DASCH Campaign Queue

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

- API key: use one when available. daschlab reads `DASCHLAB_API_KEY` at client creation; `code/dasch_fetch.py` `ensure_api_key()` also loads `private/daschlab_api_key.txt`. STATUS: no key yet - obtaining one needs Alex to create a Starglass account (starglass.cfa.harvard.edu; sign in; head-and-shoulders icon shows the 40-char key). All fetch entry points already call ensure_api_key(). Never print or commit the key.
- Parallelism: fetch with `--workers 24` (both runners support it; thread-local clients, backoff on 429). Registered limits are 100 req/s and 200 concurrent; Peter's advice is to ramp up until the limit bites, then back off. Measured on the public API at 24 workers: 0.23-0.29 s/source vs ~1.5 s/source serial (~6x).
- Monthly quota: 100,000 API requests/month for key users. Count actual requests every run (per-field api_requests.json) and keep the ledger in runs/api-usage-YYYY-MM.json current. December 2026 total: ~7,925 (~8% of quota). If a month ever runs hot, Workstream 1 (candidates in hand) has priority over new-field screening.
- Bulk downloads are the maintainer-endorsed route for archive-scale work (docs: dasch.cfa.harvard.edu/dr7/bulk-formats; converter in bulk/, fixture-verified, unvalidated on real data). The follow-up ask to the DASCH list is Alex's to send.

## Pending critiques (work these FIRST, in this order)

Free tier only; check each .gemini-response.json on disk before declaring a call failed; adjudicate in writing before reporting. The Gemini free-tier daily quota for gemini-helium is 20 requests/day and was exhausted on 2026-12-22 - retry after it resets.

1. **cyg 167 (N0331100524)** - LPV candidate; dossier + campaign upgrades complete (candidates/lpv_cyg_167_new_lpv_dossier.md). Deep-only LS reproduces 311.4 d at FAP 3.3e-05, but the finalist rule fails. Critique blocked 2026-12-22 (HTTP 503 x2 rounds, then the daily 429). NOT cleared.
2. **The 11 unresolved vanished candidates** (below) - critiques come AFTER their plate cutouts, not before.

## Workstream 1 - Cygnus LPV candidates (COMPLETE except cyg 167)

All 18 dossiers, upgrade checks, and adjudications are in candidates/lpv_cyg_*. Full report: runs/2026-12-22-campaign-phase.md.

- KILLED with Helium concurrence (4): cyg 181 N03311001107, cyg 492 N0331100515, cyg 30 N03311007179, cyg 1479 N033110015104. Decisive family: the 1953 j-series bad plates (same-night multi-mag contradictions; 10/10 extremes carry BAD_PLATE_QUALITY in three of them) plus finalist-rule collapse.
- KILLED on own data checks (13): cyg 1714, 172, 1068, 2137, 1981, 2101, 1420, 439, 80, 985, 1499, 185, 242 - every one fails the finalist rule and reproduces its period at no clean subset (deep-only peak absent, insignificant, or at a different/window-cluster period). For 1714 and 2137 the Dec 21 period-changer kills stand independently.
- CRITIQUE BLOCKED (1): cyg 167 - see Pending critiques.

Program B consequence: all six probed LPV fields (cyg, cas, per, vul, sct, aql) are screened and the Cygnus candidate list is closed. The next Program B step is to PROBE a new field; apply the finalist rule at screen time so artifact candidates die before dossier stage.

## Workstream 2 - Program A off-plane dimming (flagship)

Liu 2026 covered |b| < 10 deg, B 10-13.5, 12-20 yr dimmings. This program covers |b| > 20 deg, B 10-14, sustained dimmings >= 1 mag lasting >= 5 years, detector v2, injection-recovery measured per batch. Never re-screen a listed field.

Fields screened (batches 1-3 detailed in the run reports; cumulative through batch 3: 11 fields, 1,225 eligible, 0 events, UL ~0.30%):
- Slice (2026-12-21): rycnc field + virgo, coma, leo, sgp (413 eligible).
- Batch 2 (2026-12-22 nightly): uma, boo, her (366 eligible; recovery 79%, Liu box 81%).
- Batch 3 (2026-12-22 daytime): dra, lyn, cvn (446 eligible; recovery 82%, Liu box 86%). Watch item: dra N1121302437, 0.777 mag / 1910-1926.
- Batch 4 (2026-12-22 campaign; runs/2026-12-22-campaign-phase.md): um2 (134), um3 (136), vi2 (99), peg (325), psc (108), aqr (248), hya (181), lib (145), cet (79), eri (139) eligible; 1,808 fetched; zero events v1+v2; recovery 428/533 = 80.3% (Liu box 271/343 = 79.0%). Deepest near-miss 0.80 mag (peg APASS_J215718.2+250746) - watch item only.

**Cumulative Program A: 2,819 eligible across 21 fields, 0 events, Poisson 95% upper limit ~0.13%.**

Next: 2-3 new unscreened off-plane fields per night with the parallel fetcher (`code/run_dimming_screen.py FIELD... --workers 24`), then rescreen v2 + injections + near-miss + the Program C piggyback on the same fields. Record each field's center and counts here as screened.

## Program C - Vanished-star piggyback

On every field fetched for A or B, run the vanished-star screen (code/run_vanished_dimming.py FIELD... --workers 24) on the same band at no extra census cost. Survivors after the Gaia cross-match get dossiers like any other candidate; plate cutouts are the gate before critique.

Closed:
- src_251 T139529631 (Dec 21): KILLED - cut-manufactured absence; Gaia has it at G = 6.18.
- src_033 APASS_J171544.5+620038 (Dec 22 daytime): KILLED - refcat clump; flux filed under the brighter neighbor's entry through 1989.
- vi2 T089305111 (batch 4): KILLED - proper motion 183.2 mas/yr walked it out of the extraction window.
- aqr S3310033779 (batch 4): KILLED - weak statistics (~2.4 late detections expected); PM 63 mas/yr partial.

**UNRESOLVED - live candidates (batch 4, dossiers + adjudications in candidates/van_*):** lib APASS_J152100.8-153213 (341 deep opp), peg N0330002573 (134), hya APASS_J094112.4-093512 (127), hya APASS_J093932.1-092146 (126), hya APASS_J094153.2-092840 (61), eri S033201024 (50), hya S121320232 (46), peg APASS_J220036.5+245104 (42), hya APASS_J093958.0-100117 (41), peg N0330031725 (40), eri S0332010107 (25).

Established for all 11: present in Gaia today at catalog brightness; absence not cut-manufactured; not a field-wide coverage cliff; PM too small. Open question: decades-long faint episode vs late-series extraction failure at these positions. NEXT STEP, before any critique: plate cutouts on 2-3 late deep plates per candidate, strongest (most deep opportunities) first - lib, peg N0330002573, hya J094112, hya J093932 first. Then Helium critique, then adjudication. They are candidates, not discoveries.

Screen upgrades in force: cut 6 checks EVERY refcat entry within 15 arcsec (especially brighter ones); dossiers reconcile early-window statistics (year <= 1935 scope) before quoting detection fractions; red sources (color >= ~2) need deep-plate corroboration; Gaia neighbor checks for LPV candidates (Workstream 1 rule) apply here too when a flag has a near neighbor.

## API usage ledger

- 2026-12: ~7,925 requests total (~8% of the 100,000 monthly quota). Detail: runs/api-usage-2026-12.json. Batch 4 dimming 1,898 (cet/eri segment measured live: 240); vanished batch 4 1,808 (1,604 measured live); earlier runs reconstructed from stats files / labeled estimates.
