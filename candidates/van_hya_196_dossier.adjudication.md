# Adjudication: S121320232 (field hya) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_hya_196_dossier.md`.

## Ruling: **UNRESOLVED - live candidate (cutout gate SURVIVED)**

What is established (dossier): the star is in Gaia DR3 today at
catalog brightness; the late absence is not cut-manufactured and
not a field-wide coverage cliff; proper motion is too small.

**Cutout gate (2026-12-22): SURVIVED.** Both late deep plates
read absent (dsb 727 flat at the position; rb 16659 mirror
excess -0.2 sigma with witness stars at 8 sigma). The control
plate is blend-limited (stdmag 13.1 neighbor at 16 arcsec;
control mirror excess +3.9 sigma), so this candidate's
calibration is the weakest of the survivors - recorded here
plainly. The late plates' own witnesses prove their sensitivity.
Detail in the dossier's cutout-gate section.

Open question: decades-long faint episode vs an extraction
failure that leaves no flux (excluded by the cutouts for the
plates examined). Next steps: Helium critique of the updated
dossier, then VSX check. It is NOT a discovery and must not be
described as one.

## Critique status (2026-12-22)

The Helium critique was attempted twice on 2026-12-22 (initial run and a retry round) and blocked both times: the free-tier calls returned no complete response (empty .gemini-response.json on disk, verified). The critique remains pending; the gate ruling above stands on the cutout evidence and is not final until a critique is adjudicated.


## Final ruling (Alex Dowlen, 2026-12-23): **CLOSED - absence not established**

Basis: Claude's sharp-plate review: sharp plates end in 1939 and both later ones are smeared; the evidence cannot establish an absence. Not a live candidate, not a disproof.

Claude proposed the ruling, Davey concurred after independent checks (lib 110 gate rerun, lep 227 raw light curve), and Alex ruled on 2026-12-23. The pending Helium critique for this candidate, if any, is cancelled as moot.

## Amended ruling (Alex Dowlen, 2026-12-23, later the same day): **KILLED - the star is still there**

Basis: the pair-light test (`runs/2026-12-23-missing-plate-search/pair_light.csv`, code `code/pair_light_test.py`). The merged image listed under the neighbor (mag 13.08, 15.9 arcsec away) measures 12.67 before the claimed vanishing and 12.66 on 251 plates after it, against a neighbor-alone level of 13.15 measured on 29 plates where the pair is listed separately; cameras ac, ax and rb agree individually. Had the star vanished, the merged image would have faded by about half a magnitude. It did not fade at all, so the star's light was still present on the plates where the pipeline lists nothing: the absence was a detection artifact, not a disappearance. Alex approved the move conditionally on Davey's check of the test (C6); Davey checked the construction, including how the neighbor-alone plates are picked, and agreed. This supersedes the CLOSED ruling above.
