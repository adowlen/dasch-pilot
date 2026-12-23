# Adjudication: APASS_J023731.9-300909 (field for) - vanished flag

Date: 2026-12-22. Dossier: `van_for_006_dossier.md`.

## Ruling: **UNRESOLVED - live candidate**

What is established:
- The star exists today: Gaia DR3 has it 0.22 arcsec from the
  catalog position at G = 12.484851, consistent with its APASS stdmag
  13.36. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 2% of the
  field's screenable sources end before 1950).
- Proper motion (14.8 mas/yr, ~1.0
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: 25.45 late
  detections expected if unchanged, zero observed.
- Cut 6 passes: none within 15 arcsec.

Open question: why does DASCH stop detecting a star that is still there
after 1949.7, across 85 deep
opportunities? The candidates are a decades-long faint episode (the star
really was below the plate limit for decades and has since recovered -
an astrophysical claim that would need the cutout gate), a positional /
extraction failure on the late plate series at this position, or an
identity problem in the early detections.

## Gate update (2026-12-22 nightly)

- VSX check DONE: no VSX entry within 20 arcsec (vsx.aavso.org
  query.votable).
- Plate-cutout gate DONE (rounds 1-2): 12 late plates examined;
  8 absent, 1 present, 3 ambiguous. Every sharp-series plate reads
  absent. Formal gate verdict: **INCONCLUSIVE**, because the rule
  requires zero present plates for SURVIVES.
- The one present plate (dsb 952, 1982.6, mirror +4.2 sigma) was
  injection-calibrated (`code/check_injection_batch6.py`): stars
  injected at full early brightness at the same radius from the
  brighter neighbor read present at only 3 of 7 ring angles, with
  mirror excess swinging 1.2-12.8 sigma by angle. The plate cannot
  decide this position; its present reading is non-probative. The
  absence evidence is therefore stronger than the formal verdict,
  but the gate rule is not rewritten mid-run: the candidate stays
  UNRESOLVED with the open question stated below.
- Open question, sharpened: is the dsb 952 excess a genuine late
  detection (which would make this a recovered star, not a
  vanished one), or halo noise at a position this patrol plate
  cannot measure? A second deep patrol plate from the 1970s-80s,
  or a sharp plate after 1953, would decide it; the current plate
  set has neither.
- Helium critique: run after the gate (see the critique file next
  to the dossier); adjudication of the critique follows there.

The source stays a live candidate. It is NOT a discovery and must
not be described as one.

- Helium critique (2026-12-22 nightly): BLOCKED - free-tier daily quota (20/day, gemini-helium) exhausted; both scaffold attempts returned HTTP 429 and the on-disk .gemini-response.json is empty (checked before declaring failure). Candidate waits as CRITIQUE BLOCKED.


## Final ruling (Alex Dowlen, 2026-12-23): **CLOSED - absence not established**

Basis: Claude's sharp-plate review: no sharp plate after the claimed vanishing; the evidence cannot establish an absence. Not a live candidate, not a disproof.

Claude proposed the ruling, Davey concurred after independent checks (lib 110 gate rerun, lep 227 raw light curve), and Alex ruled on 2026-12-23. The pending Helium critique for this candidate, if any, is cancelled as moot.

## Amended ruling (Alex Dowlen, 2026-12-23, later the same day): **KILLED - the star is still there**

Basis: the pair-light test (`runs/2026-12-23-missing-plate-search/pair_light.csv`, code `code/pair_light_test.py`). The merged image listed under the neighbor (mag 12.15, 33.8 arcsec away) measures 11.83 before the claimed vanishing and 11.73 on 24 plates after it, against a neighbor-alone level of 12.16 measured on 97 plates where the pair is listed separately; the one camera with plates on both sides (am) also shows no fade. Had the star vanished, the merged image would have faded by about 0.33 mag; it is, if anything, brighter after. The star's light was still present: the absence was a detection artifact, not a disappearance. Alex approved the move conditionally on Davey's check of the test (C6); Davey checked the construction, including how the neighbor-alone plates are picked, and agreed. This supersedes the CLOSED ruling above.
