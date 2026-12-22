# DASCH campaign phase - 2026-12-22

The coordinated scale campaign Alex approved at the Dec 21 switch point:
two workstreams run as one campaign with a shared queue (this file's
companion is the rewritten `nightly-queue.md`, now in campaign mode).
Workstream 1 finished the 18 Cygnus candidate new LPVs from the Dec 21
LPV slice. Workstream 2 ran the off-plane dimming flagship as a
coordinated 10-field batch with the Program C vanished piggyback.
Mid-campaign, Peter K. G. Williams (DASCH) replied to Alex's rate-limit
request; his guidance was folded in the same day (API key, parallelism,
monthly quota, bulk) - see the infrastructure section.

**Headline: no confirmed discoveries. Workstream 1 closes 17 of 18
Cygnus LPV candidates as artifacts (the 18th is critique-blocked, not
cleared). Workstream 2 adds 1,594 eligible stars with zero dimming
events. The vanished piggyback produced the campaign's only live
candidates: 11 unresolved flags that survive every tabular check and
now wait on plate cutouts.**

## Workstream 1 - the 18 Cygnus candidate new LPVs

Method: every candidate got a full dossier (the 17 without one were
built; cyg 181's was upgraded in place), the Dec 22 campaign upgrades
(bflags blend read, BAD_PLATE_QUALITY + LARGE_DRAD finalist rerun,
depth split at limiting_mag_local 15.5 with Spearman(mag, lim),
all-neighbors check, Gaia DR3 cone via ESAC TAP, VSX re-check), then
Helium critique where the free tier allowed, then written adjudication.

**The campaign's central methodological finding: all 18 candidates fail
the finalist rule.** After cutting AFLAGS bits 8/24, no candidate keeps
its period at FAP < 0.01 within 5%. Every candidate also carries the
OY Cyg depth-censoring signature (Spearman(mag, lim) +0.50 to +0.87;
these stdmag ~15 stars sit at the plate threshold, so shallow plates
register them only near maximum, manufacturing periodicity). Five
candidates reproduce their period on deep plates only; those five got
Helium critiques. Verdicts:

- cyg 181 N03311001107: **KILLED** (Helium KILL, concurred). Finalist
  cut: 112.9 -> 646.7 d, FAP 0.064. 10/10 extremes carry bit 8;
  consecutive-night swings of 1.4-2.5 mag on 1953 j-series plates
  (j 4558/4571/4583: 13.33 -> 14.93 -> 13.53 on three straight nights).
  The slice's flagship candidate is an artifact.
- cyg 492 N0331100515: **KILLED** (Helium KILL, concurred). Finalist
  FAP 0.986; same-night plates j 4515 (13.56) and j 4521 (16.90) on
  1953-09-11 disagree by 3.34 mag.
- cyg 30 N03311007179: **KILLED** (Helium KILL, concurred). Finalist
  FAP 0.957; Helium caught a brighter Gaia neighbor 4.1 arcsec away
  that the APASS refcat does not contain (a genuine dossier gap; the
  all-neighbors check now runs against Gaia too); same-night 2.81 mag
  cliff on 1953-08-07.
- cyg 1479 N033110015104: **KILLED** (Helium KILL, concurred). All 10
  extremes are j-series bit-8 plates; a 3.57 mag overnight drop
  (1953-09-10 -> 11) inside the claimed 131.1 d, 0.79 mag LPV.
- cyg 167 N0331100524: **CRITIQUE BLOCKED** (not cleared). Deep-only LS
  reproduces 311.4 d at FAP 3.3e-05, but the finalist rule fails.
  Critique attempts hit HTTP 503 twice, then the free-tier daily quota
  (HTTP 429, limit 20) after the day's other critiques. First in the
  pending-critique queue; retry after the quota resets.
- KILLED on the campaign's own data checks (dossier + upgrade section +
  adjudication file each; the period reproduces at no clean subset):
  cyg 1714 (bit-8 leaves 29 points, FAP 0.54; deep-only FAP 0.92; the
  Dec 21 period-changer kill stands independently), cyg 172 (deep-only
  peak 283.9 d, not the claimed 1269.3 d; demeaned amplitude 0.38),
  cyg 1068 (deep-only 111.6 d vs 131.2 claimed), cyg 2137 (deep-only
  130.9 d is the field window cluster, not 176.7; changer kill stands),
  cyg 1981 (deep-only 152.6 vs 138.6), cyg 2101 (deep-only FAP 0.97),
  cyg 1420 (deep-only 107.9 vs 1235.1; demeaned amp 0.34), cyg 439
  (deep-only 91.1 d, a 5.7% shift, and bit-8 null), cyg 80 (deep-only
  111.5 vs 176.9), cyg 985 (deep-only 130.2 vs 160.0), cyg 1499
  (deep-only 131.2 = window value, not 163.8), cyg 185 (deep-only
  622.8 vs 433.5 despite a full-sample FAP of 1.8e-10; demeaned amp
  0.28), cyg 242 (deep-only 103.9 vs 1233.9; demeaned amp 0.29).

Net: the Dec 21 slice's "18 candidate new LPVs" were manufactured by
the 1953 j-series bad-plate family plus depth censoring at the plate
threshold. The Cygnus field's 42% variable fraction (vs 2-4% elsewhere)
was field character, exactly as the slice report suspected. Gaia note:
every candidate has a real counterpart within 0.5 arcsec;
phot_variable_flag is NOT_AVAILABLE for all (no information, not a
negative). Screen upgrades recorded in the queue file: neighbor checks
against Gaia (not only the refcat), deep-plate corroboration for
threshold sources, and the finalist rule as a dossier gate.

## Workstream 2 - dimming batch 4 (10 new off-plane fields)

Detector v2, injection-recovery per batch, |b| > 20 deg, B 10-14.
Fields (center, b; census, fetched, eligible):

- um2 (175.0, +65.0, +50.5): 1,707 census, 147 fetched, 134 eligible
- um3 (200.0, +65.0, +51.9): 1,862 census, 147 fetched, 136 eligible
- vi2 (205.0, +8.0, +67.7): 1,936 census, 109 fetched, 99 eligible
- peg (330.0, +25.0, -23.5): 8,731 census, 379 fetched, 325 eligible
- psc (10.0, +15.0, -47.8): census n/a in log, 124 fetched, 108 eligible
- aqr (315.0, -5.0, -30.8): 7,151 census, 276 fetched, 248 eligible
- hya (145.0, -10.0, +30.6): census n/a in log, 203 fetched, 181 eligible
- lib (230.0, -15.0, +34.6): census n/a in log, 160 fetched, 145 eligible
- cet (25.0, -12.0, -71.1): 1,670 census, 101 fetched, 79 eligible
- eri (55.0, -25.0, -52.3): 1,961 census, 162 fetched, 139 eligible

Batch totals: 1,808 fetched, 1,594 eligible. **Zero dimming events
under detector v1 and v2.** Injection recovery (v2): 428/533 = 80.3%
overall; 271/343 = 79.0% in the Liu box (12-20 yr). Deepest real
near-miss: 0.80 mag (peg APASS_J215718.2+250746, 1918-1923) - a watch
item, not a candidate; every field's top near-miss is below the 1.0 mag
bar.

**Cumulative Program A: 2,819 eligible stars across 21 fields, 0
events. Poisson 95% upper limit ~0.13%** of B 10-14 off-plane stars per
DASCH baseline (was ~0.30% before this batch), at ~80% completeness.
Consistent with Liu's in-plane rate; the null keeps getting stronger.

## Program C - vanished piggyback on batch 4

1,808 band sources screened, 1,727 screenable-early, **13 flags**:

- **KILLED**: vi2 T089305111 - Gaia proper motion 183.2 mas/yr; the
  star walked ~12 arcsec out of the extraction window between 1950 and
  the Gaia epoch. aqr S3310033779 - weak statistics (~2.4 late
  detections expected, zero is unremarkable; PM 63 mas/yr partial).
- **UNRESOLVED - live candidates (11)**: peg APASS_J220036.5+245104
  (42 deep opp), peg N0330002573 (134), peg N0330031725 (40),
  hya APASS_J093932.1-092146 (126), hya APASS_J093958.0-100117 (41),
  hya APASS_J094112.4-093512 (127), hya APASS_J094153.2-092840 (61),
  hya S121320232 (46), lib APASS_J152100.8-153213 (341),
  eri S0332010107 (25), eri S033201024 (50).

Each has a dossier and an adjudication file under `candidates/van_*`.
What is established for the 11: Gaia DR3 sees each star today within
0.7 arcsec at a brightness consistent with its catalog magnitude (none
vanished permanently); the DASCH absence is not cut-manufactured (late
raw detections are zero); it is not a field-wide coverage cliff (only
0-3% of each field's screenable sources end before 1950; median last
detection ~1989.7); proper motion is too small to explain it. The open
question - a decades-long faint episode vs a late-series extraction
failure at these positions - is decided by plate cutouts, which are
the required next gate, ahead of Helium critique (blocked today by the
Gemini free-tier daily quota). **These are candidates, not
discoveries, and are reported as unresolved with their open question,
per the standing rule.**

Cumulative Program C flags: 15 (2 killed Dec 21-22 daytime, 2 killed
this batch, 11 unresolved).

## Infrastructure - Peter Williams' reply, folded in

Peter K. G. Williams replied to Alex's rate-limit request on the DASCH
list this morning. Four items:

1. **API key: NOT obtained - Alex action required.** The docs
   (https://dasch.cfa.harvard.edu/dr7/web-apis/#api-keys) say a key
   comes from a Starglass account: create an account at
   starglass.cfa.harvard.edu, sign in, click the head-and-shoulders
   icon (top right); the popup shows the account's 40-character key.
   Creating an account is Alex's personal action, so it was not done
   here. The pipeline is wired and waiting: `code/dasch_fetch.py`'s
   `ensure_api_key()` loads the key from the `DASCHLAB_API_KEY`
   environment variable or from `private/daschlab_api_key.txt`
   (gitignored), and daschlab then uses the full API automatically.
   Both fetch runners call it before creating any client. The key is
   never printed or logged - only whether one is active. All campaign
   fetching ran on the public API (key active: False).
2. **Parallelism: done, measured.** Peter's registered limits are 100
   requests/second and 200 concurrent, with explicit advice to ramp up
   until the limit bites, then back off. Both fetch runners
   (`run_dimming_screen.py`, `run_vanished_dimming.py`) now take
   `--workers N` (thread-local API clients, 429/transient backoff with
   jitter in `dasch_fetch.call_with_backoff`). At 24 workers on the
   public API: cet's remaining 69 sources fetched in 20 s and eri's 162
   in 38 s (0.23-0.29 s/source wall) vs the serial batch-4 fields at
   1.30-1.74 s/source - **a ~6x speedup**, with per-request latency
   (~5 s, server-side) unchanged. With a key there is more headroom.
3. **Monthly quota: instrumented, comfortably inside.** Every run now
   counts actual API requests (per-field `api_requests.json`; the
   parallel cet/eri segment measured 240 requests exactly). December
   2026 ledger (`runs/api-usage-2026-12.json`, reconstructed for the
   pre-instrumentation runs from stats files, labeled as such): batch 4
   dimming 1,898; vanished batch 4 1,808; dimming batches 1-3 1,643;
   session-track estimates 2,576. **Month total ~7,925 of the 100,000
   quota (~8%).** No workstream came near the quota; Workstream 1
   priority never had to be invoked.
4. **Bulk: maintainer-endorsed.** Peter steered large-scale analysis
   to the bulk downloads (https://dasch.cfa.harvard.edu/dr7/bulk-formats/).
   The converter in `bulk/` stands ready (31/31 fixture checks; never
   yet validated against real binary data). The follow-up ask to the
   list is Alex's to send; nothing was emailed from this run.

Incident: a service restart killed the first (serial) vanished
piggyback at um3 57/147. Stats files verified intact; the run was
relaunched with the new parallel fetcher and completed all 10 fields.
The dimming serial run was likewise stopped after lib and finished
(cet, eri) with the parallel fetcher from its resume point.

## Files

- Queue rewritten in campaign mode: `nightly-queue.md`.
- WS1: `candidates/lpv_cyg_*_dossier.md` (18, all with campaign upgrade
  sections), `.critique.md` for 181/492/30/1479, `.adjudication.md`
  for all 18; upgrade data `runs/2026-12-22-campaign-phase/`.
- WS2: `runs/2026-12-22-dimming-batch4/` (per-field stats, v2 stats,
  injections, near-miss, api_requests), `runs/2026-12-22-vanished-batch4/`
  (stats, summary, Gaia cross-match + PM files).
- Code: `code/dasch_fetch.py` (new), `code/campaign_lpv_upgrades.py`,
  `code/campaign_write_adjudications.py`,
  `code/campaign_vanished_dossiers.py`; `--workers` + counting in
  `code/run_dimming_screen.py` and `code/run_vanished_dimming.py`;
  lazy-claim fix in `code/build_lpv_dossiers.py`.
- Push verification: all campaign files pushed to adowlen/dasch-pilot
  in 9 commits (each <= ~3 MB, all approved): c21bbd0, d79cd8f,
  c24fc08, d977522, 604693e, fd096dd, 06579bb, 24246c3, 9582528
  (part 9/9 on top). Verified by read-back: list_commits shows 9582528
  on top; this report and nightly-queue.md read back from the repo.
  (Part 6's first attempt died in a service restart; read-back showed
  it had not landed and the retry landed as fd096dd.)
