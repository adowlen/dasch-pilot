# DASCH dimming batch 5 + Program C piggyback - 2026-12-22 (high-gear session)

Six new off-plane fields (the usual nightly cadence is 2-3), chosen
with `code/probe_dimming_fields.py` from candidate centers verified
|b| > 26 deg and >= 6.8 deg from every screened field center.
Detector v2 with per-batch injection-recovery; Program C vanished
piggyback on the same fields. Free routes only; nothing is described
as a discovery anywhere in this report.

## Program A batch 5 - 6 fields, 1 detector event, killed on own data

Fields (center, b; census, fetched, eligible):

- tri (25.0, +32.0, -29.8): 3,906 census, 242 fetched, 209 eligible
- phe (15.0, -48.0, -69.1): 2,119 census, 117 fetched, 105 eligible
- cnc (125.0, +15.0, +26.2): 4,193 census, 265 fetched, 246 eligible
- crt (170.0, -15.0, +42.4): 2,745 census, 188 fetched, 168 eligible
- cap (310.0, -20.0, -32.5): 8,054 census, 309 fetched, 254 eligible
- lep (82.0, -20.0, -27.0): 4,561 census, 267 fetched, 230 eligible

Batch totals: 1,388 fetched, 1,212 eligible. Injection recovery
(v2): 247/305 = 81.0% overall; 158/196 = 80.6% in the Liu box
(12-20 yr) - in line with batches 2-4 (79-86%).

**One detector event, killed.** lep T592410861 (stdmag 11.11, color
1.98) returned a completed 1967.5-1975.5 dimming of depth 1.087 mag
under both v1 and v2 - the first event of the campaign. It does not
survive the project's own checks (dossier
`candidates/dimming_lep_265_dossier.md`, adjudication alongside):
the event window is exactly the interval where the dsr/dsy plate
series are the only ones covering the star; a dsb plate inside the
window (1971.97) reads the star at its normal 10.58; and in
1982-84 dsr reads 11.56-11.73 on the same nights dsb reads
10.36-10.95. The dsr series measures this very red star ~1.1 mag
faint whenever it observes it - a series x color term, not an
episode. Screen upgrade recorded in the adjudication: series
corroboration must be independent (no series-coverage confound),
and red sources need an in-window point from a baseline-consistent
series.

Near misses (watch items only): tri APASS_J013819.5+312251, 0.964
mag over 1964-1969 - the deepest of the campaign, just under the
1.0 mag bar; cap S3311110608 0.756; crt S1231132392 0.623; cnc
APASS_J081749.8+144145 0.462; phe APASS_J005946.5-475418 0.299.
Every other field's top near-miss is below the bar, as in batch 4.

**Cumulative Program A: 4,031 eligible stars across 27 fields, 0
surviving events. Poisson 95% upper limit ~0.09%** of B 10-14
off-plane stars per DASCH baseline (was ~0.13% after batch 4), at
~81% completeness. The null keeps getting stronger.

## Program C - vanished piggyback on batch 5

1,388 band sources screened, 1,305 screenable-early, **4 flags, all
in lep**:

- **KILLED**: lep APASS_J053046.9-192500 - weak statistics (expected
  late detections 2.06 if unchanged, so zero is unremarkable; Gaia
  PM 59.2 mas/yr, 4.5 arcsec since the last detection, a partial
  contributor). The aqr batch-4 precedent.
- **UNRESOLVED - live candidates (3)**, dossiers +
  adjudications in `candidates/van_lep_*`: APASS_J052647.1-192334
  (50 deep opp, last det 1949.6), APASS_J052817.8-193143 (55 deep
  opp, last det 1948.1), APASS_J053031.8-193953 (39 deep opp, last
  det 1948.7). All three pass the cross-match and the screen
  upgrades mechanically: present in Gaia DR3 today at
  catalog-consistent brightness (G 12.6-13.2 vs stdmag 13.5-13.8),
  PM ~10-13 mas/yr (negligible), absence not cut-manufactured (late
  raw detections zero), not a field-wide coverage cliff (1.6% of
  lep's screenable sources end before 1950), cut 6 clean (no refcat
  entry within 15 arcsec), and the absences are statistically solid
  (5.6-13.6 late detections expected, zero observed).

One caution the field control cannot clear: all four batch-5 flags
sit within ~1 deg of each other in lep's southwest. That is not a
field-wide cliff, but a corner-local plate-coverage or extraction
effect is not excluded by field-wide statistics. The plate-cutout
gate (2-3 late deep plates per candidate, before any critique) is
what decides it, exactly as for the batch-4 eleven. No critiques
were run on the new flags in this session, by instruction.
**These are candidates, not discoveries.**

Cumulative Program C flags: 19 (5 killed, 14 unresolved).

## API usage

Measured live by the instrumented fetchers: batch 5 dimming 1,442
(1,388 lightcurve + 54 querycat); vanished batch 5 1,388
lightcurve; field probes ~18 estimated (6 sessions x target/refcat/
exposures). December 2026 total: **~10,773 of the 100,000 monthly
quota (~11%)**. Ledger: `runs/api-usage-2026-12.json`.
