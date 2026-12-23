# Adjudication: APASS_J152100.8-153213 (field lib) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_lib_110_dossier.md`.

## Ruling: **UNRESOLVED - live candidate (cutout gate SURVIVED)**

What is established:
- The star exists today: Gaia DR3 has it 0.65 arcsec from the
  catalog position at G = 9.90886, consistent with its APASS stdmag
  10.70. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 1% of the field's screenable sources end before 1950).
- Proper motion (40.3 mas/yr, ~2.7 arcsec since 1950) is too small
  to walk it out of the extraction window.
- **Cutout gate (2026-12-22): SURVIVED.** On 8 late deep plates
  spanning 1950-1989 the catalog position carries no flux beyond
  the mag 9.12 neighbor's halo (mirror excess -0.5..+1.7 sigma on
  every plate), while a fainter comparison star (stdmag 11.43) is
  detected at normal magnitudes on the same plates and the early
  control plate reads present. The star was genuinely below the
  plate limit on plates that should have seen it at catalog
  brightness. Detail in the dossier's cutout-gate section.

Open question: a decades-long faint episode (the star really was
below the plate limit for ~40 years and has since recovered) is now
the leading explanation; the alternatives (a position-dependent
extraction failure that leaves no flux on the plate) are excluded
by the cutouts. Next steps: Helium critique of the updated
dossier, then VSX check. It is NOT a discovery and must not be
described as one.

## Helium critique adjudication (2026-12-22)

The critique recommends KILL. Adjudicated claim by claim, with three new analyses run in response (per-series split, post-1942 b-series cutouts, synthetic injection). New data in runs/2026-12-22-cutout-gate/lib_bseries.json and lib_injection.json; summary also appended to the dossier as the cutout gate addendum.

Sustained, in part: the pooled screen statistics are invalid for this star. The per-series split confirms the critique's mechanism for the coarse series: am, ac, ax and ai NEVER produced a good detection in any era (0 of 1,012 pre-1942 deep rows combined), so the "341 deep opportunities" headline and any pooled binomial built on it overstate the evidence. The dossier's opportunity accounting is corrected (851 deep rows after 1942.44, of which only the fine-series subset is probative). The critique is also right that 341 counts only the post-1950 window, that dsb 84's halo defeats the gate (proven by injection: 0/2 synthetic 10.70-mag stars detected there; that plate is discounted), and that the mag 9.12 interferer was under-characterized (it is APASS_J152101.4-153253, stdmag 9.12 at 41.2 arcsec, now recorded).

Not sustained: the kill itself. (1) "The star is in Gaia today" attacks a claim the dossier never made; the candidate is explicitly a decades-long faint episode. (2) The critique's own decisive check - fine-scale series persisting past the cliff with zero detections - was run: the b series (81/197 pre-1942.44) has 26 deep plates after, and image-level checks of its three deepest post-1942 plates show the star PRESENT on b 72149 (1946.65; peak, mirror +8.5 sigma, and a raw LC detection at mag 10.44 rejected by AFLAGS) and ABSENT on b 72879 (1947.46) and b 75474 (1950.59). The disappearance is real at image level and bracketed to 1946.65-1947.46 on the very series that detected the star 81 times; the screen's 1942.4 date was a flag-cut artifact, which cuts against the dossier's framing, not against the event. (3) The gate-calibration objection is answered where it matters: injected 10.70-mag stars at the target's exact radius from the neighbor classify PRESENT on dsr 59 and dsy 74 (4/4), where the real target is absent. (4) The Fisher p = 0.285 test pools the non-probative patrol plates and is superseded by the within-series record.

Ruling: critique NOT sustained as a kill. The candidate SURVIVES the cutout gate on the corrected record (present 1946.65; absent on every probative plate 1947.46-1982.2), with confidence honestly reduced: the probative sample is the b-series record plus two injection-calibrated plates, not 341 plates. Still open, as the critique demands: VSX check, POSS-I/SERC independent confirmation, Gaia characterization of target and neighbor. This is an unresolved candidate with the open question stated, eligible to put to Alex; it is not a discovery.


## Final ruling (Alex Dowlen, 2026-12-23): **KILLED**

Basis: Claude's sharp-plate review (runs/2026-12-23-vanished-star-review) plus Davey's independent rerun of the cutout gate on B 72879: the recorded absence was manufactured by a contaminated adjacent ring sample (the star's own merged lobe); excluding samples within 60 degrees of the star, it is the brightest point on the ring. The star is visible as a lobe on B 72879, B 72601 and B 73463, and the detection collapse tracks the neighbor's image width (134/134 detected under 35 px, 3/68 over 50 px). Merged, not vanished. Davey withdrew his earlier adjudication defense.

Claude proposed the ruling, Davey concurred after independent checks (lib 110 gate rerun, lep 227 raw light curve), and Alex ruled on 2026-12-23. The pending Helium critique for this candidate, if any, is cancelled as moot.
