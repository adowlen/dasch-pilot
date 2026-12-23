# Adjudication: APASS_J023849.7-303613 (field for) - vanished flag

Date: 2026-12-22. Dossier: `van_for_032_dossier.md`.

## Ruling: **UNRESOLVED - live candidate**

What is established:
- The star exists today: Gaia DR3 has it 0.76 arcsec from the
  catalog position at G = 10.425222, consistent with its APASS stdmag
  11.48. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 2% of the
  field's screenable sources end before 1950).
- Proper motion (43.7 mas/yr, ~2.9
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: 14.26 late
  detections expected if unchanged, zero observed.
- Cut 6 passes: none within 15 arcsec.

Open question: why does DASCH stop detecting a star that is still there
after 1949.0, across 139 deep
opportunities? The candidates are a decades-long faint episode (the star
really was below the plate limit for decades and has since recovered -
an astrophysical claim that would need the cutout gate), a positional /
extraction failure on the late plate series at this position, or an
identity problem in the early detections.

## Gate update (2026-12-22 nightly)

- VSX check DONE: no VSX entry within 20 arcsec (vsx.aavso.org
  query.votable).
- Plate-cutout gate DONE (round 1): am 28053 (1950.7) and rb 17026
  (1952.0) both read the position **absent** (mirror excess -1.4
  and -1.2 sigma); early control plate present; same-plate
  comparison cutout present. Gate verdict: **SURVIVES** the cutout
  gate. Record:
  `runs/2026-12-22-cutout-gate-batch6/van_for_032_cutout_check.json`.
- Open cautions: the two gate plates are both 1950-1952, just after
  the last detection; the screen's 139 deep opportunities run
  through the 1980s but the gate sampled only the earliest. The
  second batch-6 flag sits 0.53 deg away in the same field, so a
  corner-local coverage/extraction effect is not excluded by the
  field-wide control.
- Helium critique: run after the gate (see the critique file next
  to the dossier); adjudication of the critique follows there.

The source stays a live candidate. It is NOT a discovery and must
not be described as one.

- Helium critique (2026-12-22 nightly): BLOCKED - free-tier daily quota (20/day, gemini-helium) exhausted; both scaffold attempts returned HTTP 429 and the on-disk .gemini-response.json is empty (checked before declaring failure). Candidate waits as CRITIQUE BLOCKED, first in the pending queue after the batch-4 five.


## Final ruling (Alex Dowlen, 2026-12-23): **CLOSED - absence not established**

Basis: Claude's sharp-plate review: one sharp plate after the claimed vanishing (1949.0), and the star is on it. Not a live candidate, not a disproof.

Claude proposed the ruling, Davey concurred after independent checks (lib 110 gate rerun, lep 227 raw light curve), and Alex ruled on 2026-12-23. The pending Helium critique for this candidate, if any, is cancelled as moot.
