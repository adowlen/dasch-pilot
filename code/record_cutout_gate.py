#!/usr/bin/env python3
"""Record the 2026-12-22 plate-cutout gate in the van_* dossiers and
rewrite their adjudication files with the gate rulings.

Dossier sections are generated from the run JSONs
(runs/2026-12-22-cutout-gate/<stem>_cutout_check.json); adjudication
texts are hand-written per candidate below (the rulings incorporate
the documented adjudication overlays: hya_081's core-less shoulder
excesses, peg_199's and hya_164's cut-6 blends, eri_157's deep-plate
presence). Run with the project venv.
"""

import json
import os

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN = os.path.join(PROJECT, "runs", "2026-12-22-cutout-gate")
CAND = os.path.join(PROJECT, "candidates")

METHOD = """Method: daschlab cutouts (835x835 px, 1.44 arcsec/px, WCS-
registered) on late deep plates (year >= 1950, limiting_mag_local in
[m_early+1.0, m_early+3.5], after the last good detection), selected
round-robin across series, plus one early control plate where the
star was detected near m_early. Each cutout is measured with
aperture photometry (r = 4 px) at the WCS-predicted position of
every refcat star, a peak/prominence finder, and a mirror test: the
target's aperture is compared against the local halo level of the
strongest nearby interferer, modeled from a 12-angle ring at the
target's own radius (adjacent-angle samples). A plate reads
"present" only with a genuine peak at the position or a mirror
excess >= 4 sigma over the local halo model; "absent" requires
excess <= 2 sigma with plate sensitivity proven (in-frame witness
stars of similar magnitude detected, or comparison stars detected
at normal magnitudes on the same plates from their own light
curves); anything else is "ambiguous" or "contaminated". The
classifier was calibrated on the control plates and on visual
inspection of the contested cutouts (code/check_vanished_cutouts.py,
runs/2026-12-22-cutout-gate/)."""


def fmt_plate(p):
    t = (p.get("analysis") or {}).get("target") or {}
    m = t.get("mirror_test") or {}
    mir = m.get("excess_sig")
    return (f"| {p['series']} | {p['platenum']} | {p['year']:.1f} | "
            f"{p['lim']:.2f} | {p.get('status', '?')} | "
            f"{'yes' if t.get('peak') else 'no'} | "
            f"{t.get('aperture_sig', float('nan')):.0f} | "
            f"{mir:.1f} |" if mir is not None else
            f"| {p['series']} | {p['platenum']} | {p['year']:.1f} | "
            f"{p['lim']:.2f} | {p.get('status', '?')} | "
            f"{'yes' if t.get('peak') else 'no'} | "
            f"{t.get('aperture_sig', float('nan')):.0f} | - |")


def dossier_section(stem, verdict_line):
    with open(os.path.join(RUN, f"{stem}_cutout_check.json")) as f:
        d = json.load(f)
    lines = ["", "## Plate cutout gate (2026-12-22)", "", METHOD, ""]
    lines.append(f"Interferer geometry: nearest refcat neighbor "
                 f"{d['nearest_neighbor']['ref_text']} "
                 f"(stdmag {d['nearest_neighbor']['stdmag']:.2f}) at "
                 f"{d['nearest_neighbor']['sep_arcsec']:.1f} arcsec; "
                 f"{len(d['refcat_within_15arcsec'])} refcat entries "
                 f"within 15 arcsec. Comparison stars detected at "
                 f"normal magnitudes on the late plates: "
                 f"{d['comparisons_detected_on_late']}.")
    lines.append("")
    lines.append("| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for p in d.get("late_plates", []):
        if p.get("cutout"):
            lines.append(fmt_plate(p))
    for p in d.get("round2_plates", []):
        if p.get("cutout"):
            lines.append(fmt_plate(p) + " (round 2, sharp series)")
    cp = d.get("control_plate")
    if cp and cp.get("cutout"):
        lines.append(fmt_plate(cp) + " (early control)")
    lines.append("")
    lines.append(verdict_line)
    lines.append("")
    return "\n".join(lines)


VERDICTS = {
    "van_lib_110": (
        "**Gate verdict: SURVIVES (absent branch).** All 8 late deep "
        "plates (1950-1989, five series families) read absent: the "
        "catalog position sits inside the saturated halo of the mag "
        "9.12 neighbor 41 arcsec away on the coarse patrol plates, "
        "but the mirror test shows zero excess over the neighbor's "
        "own halo at the target's radius on every plate, and the "
        "comparison star (stdmag 11.43, fainter than the target) is "
        "detected at normal magnitudes on the same plates. The early "
        "control reads present. The star is genuinely not on these "
        "plates at anything near its catalog brightness."),
    "van_peg_373": (
        "**Gate verdict: SURVIVES (absent branch).** All 8 late deep "
        "plates read absent. The position is blended with two "
        "neighbors (stdmag 14.58 at 9.5 arcsec, stdmag 11.77 at 12.5 "
        "arcsec); the control plate (1917, star detected at 13.37) "
        "calibrates the blend, reading +3.7 sigma of mirror excess "
        "in the identical geometry, while every late plate reads "
        "<= 2 sigma - the target's contribution to the blend is "
        "gone. Witness stars prove plate sensitivity throughout."),
    "van_hya_149": (
        "**Gate verdict: SURVIVES (absent branch).** 15 plates: 0 "
        "present, 8 absent, 7 ambiguous. Two deep patrol plates "
        "(dsb 707, dnb 856) initially read present under a 3-point "
        "mirror test; the ring halo model and visual inspection "
        "showed a merged blend dominated by the stdmag ~10.9 (Gaia "
        "G 9.6) neighbor 26 arcsec away, with no core at the target "
        "position. The sharp-series plates (rb, ac, am, rh, ax, "
        "1950-1953) show no target image. Not an extraction failure "
        "at catalog brightness."),
    "van_hya_081": (
        "**Gate verdict: SURVIVES (faint branch), by adjudication "
        "over the raw plate count.** 15 plates: 11 absent, 1 "
        "ambiguous, 3 read present - but all three (rh 15236, rb "
        "16629, dsy 198) are core-less halo-shoulder excesses "
        "(peak = None on every plate) inside the saturated halo of "
        "the stdmag 10.4 neighbor 28 arcsec away, and the cleanest "
        "plate (rb 16659, target position outside the neighbor's "
        "image) shows nothing. No plate shows the star at anything "
        "like its early brightness (early median 13.38, plate limits "
        "15.1-16.3). The shoulder excesses (target aperture above "
        "the neighbor's far-side halo on 3 plates) leave open "
        "whether the star sits ~2 mag down inside the halo rather "
        "than fully absent - a faint episode, not an extraction "
        "failure. That sub-question goes to critique."),
    "van_hya_164": (
        "**Gate verdict: DIES (cut-6 blend).** The cutouts cannot "
        "decide this candidate and were never going to: a brighter "
        "refcat star (S1213231125, stdmag 12.23) sits 5.7 arcsec "
        "away and a second entry (stdmag 14.63) at 4.8 arcsec - "
        "inside one DASCH image width. Every plate, including the "
        "early control, is a single blended image (control aperture "
        "signal 61 sigma is the blend, not the target). Per the "
        "queue's cut 6 (every refcat entry within 15 arcsec, "
        "especially brighter ones), the candidate's photometry was "
        "never separable; the flag is a blend artifact."),
    "van_eri_157": (
        "**Gate verdict: DIES (extraction failure).** The star IS "
        "on the late deep plates: mf 39414 (1951) and b 75650 "
        "(1951) read present (mirror excess 7.8 and 6.6 sigma, "
        "aperture signal ~30-34 sigma), and b 76608 (1953) shows a "
        "compact core at the catalog position on visual inspection "
        "(aperture signal 30 sigma; the automated reading is "
        "'ambiguous' only because the 13.8-mag neighbor 16 arcsec "
        "away contaminates the halo ring at that small radius). "
        "Shallower plates (lim <= 16.0) read absent - this red "
        "(color 1.22) star sits near their blue-band limit - but on "
        "the deepest plates the flux is present at a level DASCH "
        "extracts for witness stars, and the pipeline recorded "
        "nothing after 1948.9. The absence is an extraction "
        "failure; the candidate dies."),
    "van_hya_196": (
        "**Gate verdict: SURVIVES (absent branch).** Both late deep "
        "plates read absent (dsb 727: aperture signal 2.7 sigma, "
        "flat; rb 16659: mirror excess -0.2 sigma with witnesses at "
        "8 sigma). The control plate is blend-limited (stdmag 13.1 "
        "neighbor at 16 arcsec; control mirror excess +3.9 sigma, "
        "aperture 12.8 sigma), so the calibration is weaker than "
        "for the other survivors, but the late plates' own witness "
        "stars prove sensitivity and the target position carries "
        "no excess over the neighbor's halo."),
    "van_peg_199": (
        "**Gate verdict: DIES (deblend artifact).** An equal-"
        "brightness refcat companion (APASS_J220036.9+245102, "
        "stdmag 13.7 vs the target's 13.80) sits 6 arcsec away - "
        "4 px, inside one DASCH image on every plate. Flux IS "
        "present at the blend position on late plates (mc 40228, "
        "1980: aperture signal 34.6 sigma with a peak at the "
        "position; dny 1360, 1967: peak at the position), so the "
        "pair never vanished; DASCH simply stopped filing flux "
        "under this entry after 1946.8. A deblend/catalog artifact "
        "of exactly the src_033 family. The candidate dies."),
    "van_hya_103": (
        "**Gate verdict: SURVIVES (absent branch).** rb 16659 and "
        "ac 41913 read absent with witnesses; dsb 707 reads "
        "ambiguous (3.5 sigma shoulder excess inside the stdmag "
        "12.9 neighbor's halo at 26 arcsec, no core - the same "
        "patrol-plate pattern adjudicated for hya J093932). The "
        "control reads present (mirror excess 8.9 sigma). No plate "
        "shows the star at catalog brightness."),
    "van_peg_377": (
        "**Gate verdict: SURVIVES (absent branch).** Both late deep "
        "plates read absent (mc 37104 at lim 17.4, rh 15489 at lim "
        "16.1; mirror excesses -0.6 and -0.1 sigma with witnesses "
        "at 11-15 sigma). This is the reddest candidate (color "
        "1.79); the queue's red-source rule requires deep-plate "
        "corroboration, and these are the deepest plates in its "
        "set - they show nothing. The control reads present "
        "(12.9 sigma)."),
    "van_eri_148": (
        "**Gate verdict: SURVIVES (absent branch).** mf 39414 and "
        "rb 17024 read absent (mirror excess 0.5 and -0.1 sigma, "
        "witnesses at 28 and 11 sigma); b 75708 reads ambiguous "
        "(broad flux at the position, mirror excess 2.7 sigma, no "
        "core). The control reads present (7.3 sigma). Only 25 "
        "deep opportunities exist for this candidate, the fewest "
        "of the eleven; the two clean plates are decisive against "
        "presence at catalog brightness."),
}

ADJUDICATIONS = {
    "van_lib_110": """# Adjudication: APASS_J152100.8-153213 (field lib) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_lib_110_dossier.md`.

## Ruling: **UNRESOLVED - live candidate (cutout gate SURVIVED)**

What is established:
- The star exists today: Gaia DR3 has it 0.65 arcsec from the
  catalog position at G = 9.90886, consistent with its APASS stdmag
  10.70. It did not vanish permanently.
- The DASCH absence holds after the standard cuts (no late detection
  survives them; raw late detections are not counted here and are not
  claimed to be zero), and is not a field-wide coverage effect (field control in the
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
""",
    "van_peg_373": """# Adjudication: N0330002573 (field peg) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_peg_373_dossier.md`.

## Ruling: **UNRESOLVED - live candidate (cutout gate SURVIVED)**

What is established (dossier): the star is in Gaia DR3 today at
catalog brightness; the late absence is not cut-manufactured and
not a field-wide coverage cliff; proper motion is too small.

**Cutout gate (2026-12-22): SURVIVED.** All 8 late deep plates
read absent. The position is blended with two refcat neighbors
(stdmag 14.58 at 9.5 arcsec; stdmag 11.77 at 12.5 arcsec), so the
gate ran as a differential measurement: the early control (1917,
star detected at 13.37) reads +3.7 sigma of mirror excess in the
identical blend geometry, and every late plate reads <= 2 sigma.
The target's contribution to the blend is gone on plates whose
witness stars prove sensitivity. Detail in the dossier's
cutout-gate section.

Open question: decades-long faint episode vs a blend-dependent
extraction change. The control calibration argues the measurement
would have seen the star's flux in the blend had it been there.
Next steps: Helium critique of the updated dossier, then VSX
check. It is NOT a discovery and must not be described as one.
""",
    "van_hya_149": """# Adjudication: APASS_J094112.4-093512 (field hya) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_hya_149_dossier.md`.

## Ruling: **UNRESOLVED - live candidate (cutout gate SURVIVED)**

What is established (dossier): the star is in Gaia DR3 today at
catalog brightness (G = 12.59, 0.5 arcsec); the late absence is
not cut-manufactured and not a field-wide coverage cliff; proper
motion is too small. Its last good detection (1938.2) is the
earliest of the eleven.

**Cutout gate (2026-12-22): SURVIVED.** 15 plates examined: 0
present, 8 absent, 7 ambiguous. Two deep patrol plates (dsb 707,
dnb 856) read present under the first (3-point mirror) halo model;
the ring halo model and direct visual inspection showed a merged
blend dominated by the bright neighbor (Gaia G 9.6) 26 arcsec
away, with no core at the target position on any plate. The
sharp-series plates of 1950-1953 (rb, ac, am, rh, ax) show no
target image. Detail in the dossier's cutout-gate section.

Open question: a decades-long faint episode beginning before
1938 is the leading explanation. Next steps: Helium critique of
the updated dossier, then VSX check. It is NOT a discovery and
must not be described as one.
""",
    "van_hya_081": """# Adjudication: APASS_J093932.1-092146 (field hya) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_hya_081_dossier.md`.

## Ruling: **UNRESOLVED - live candidate (cutout gate SURVIVED, faint branch)**

What is established (dossier): the star is in Gaia DR3 today at
catalog brightness (G = 12.52, 0.5 arcsec); the late absence is
not cut-manufactured and not a field-wide coverage cliff; proper
motion is too small.

**Cutout gate (2026-12-22): SURVIVED, by adjudication over the
raw plate count.** 15 plates: 11 absent, 1 ambiguous, 3 read
present. The three (rh 15236, rb 16629, dsy 198) are core-less
halo-shoulder excesses (no peak at the position on any plate)
inside the saturated halo of the stdmag 10.4 neighbor 28 arcsec
away; the cleanest plate (rb 16659, target position outside the
neighbor's image) shows nothing, as do the other sharp plates.
No plate shows the star at anything like its early brightness
(13.38 against plate limits of 15.1-16.3), so the extraction-
failure-at-catalog-brightness branch is excluded. The shoulder
excesses leave a genuine sub-question - fully absent, or ~2 mag
faded inside the halo - which is recorded here rather than
resolved by fiat. Detail in the dossier's cutout-gate section.

Open question: depth of the faint episode. Next steps: Helium
critique of the updated dossier (with this caveat in it), then
VSX check. It is NOT a discovery and must not be described as one.
""",
    "van_hya_164": """# Adjudication: APASS_J094153.2-092840 (field hya) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_hya_164_dossier.md`.

## Ruling: **KILLED - cut-6 brighter-neighbor blend**

The candidate fails the queue's cut 6, which the dossier stage
under-weighted: a brighter refcat star (S1213231125, stdmag
12.23) sits 5.7 arcsec from the target and a second entry
(S1213231126, stdmag 14.63) at 4.8 arcsec. At DASCH plate
resolution (~1.44 arcsec/px, image widths of several px) the
three sources are one blended image on every plate.

**Cutout gate (2026-12-22): undecidable, and moot.** All 8 late
plates and the early control read ambiguous; the control's
aperture signal (61 sigma) is the blend's flux, not the target's.
The star's early "detections" were never separable from the
brighter companion's, so its later "absence" is a deblend
artifact of the src_033/V840 Cen family, not an astrophysical
signal. Closed. It was never a discovery claim.
""",
    "van_eri_157": """# Adjudication: S033201024 (field eri) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_eri_157_dossier.md`.

## Ruling: **KILLED - present on late plates (extraction failure)**

**Cutout gate (2026-12-22): DIES.** The star is visibly present
on the deepest late plates: mf 39414 (1951) and b 75650 (1951)
read present with mirror excesses of 7.8 and 6.6 sigma and
aperture signals of ~30-34 sigma, and b 76608 (1953) shows a
compact core at the catalog position on visual inspection. On
those plates DASCH extracts witness stars of similar magnitude;
it recorded nothing for this source after 1948.9. The shallower
plates (lim <= 16.0) read absent, consistent with this red
(color 1.22) star sitting near their blue-band limit, but the
screen's claim - never detected after 1948.9 despite 50 deep
opportunities - is a pipeline extraction failure on the plates
that matter. Closed. It was never a discovery claim.
""",
    "van_hya_196": """# Adjudication: S121320232 (field hya) - vanished flag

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
""",
    "van_peg_199": """# Adjudication: APASS_J220036.5+245104 (field peg) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_peg_199_dossier.md`.

## Ruling: **KILLED - deblend artifact (cut-6 pair)**

The candidate is half of an unresolvable pair: APASS_J220036.9+
245102 (stdmag 13.7) sits 6 arcsec away, 4 px at the cutout
scale, inside one DASCH image on every plate ever taken of this
field. The queue's cut 6 (every refcat entry within 15 arcsec,
especially brighter ones) disqualifies the flag on its own.

**Cutout gate (2026-12-22): the pair never vanished.** Flux is
present at the blend position on late plates (mc 40228, 1980:
aperture signal 34.6 sigma with a peak at the position; dny
1360, 1967: peak at the position). DASCH detected the target's
entry until 1946.8 and then stopped filing flux under it - the
src_033 failure family (flux filed under the neighbor's entry),
not an astrophysical disappearance. The control-plate analysis
also failed outright (NaN statistics in the blend), a further
sign the pair is below the pipeline's resolution. Closed. It
was never a discovery claim.
""",
    "van_hya_103": """# Adjudication: APASS_J093958.0-100117 (field hya) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_hya_103_dossier.md`.

## Ruling: **UNRESOLVED - live candidate (cutout gate SURVIVED)**

What is established (dossier): the star is in Gaia DR3 today at
catalog brightness; the late absence is not cut-manufactured and
not a field-wide coverage cliff; proper motion is too small.

**Cutout gate (2026-12-22): SURVIVED.** rb 16659 and ac 41913
read absent with witness-proven sensitivity; dsb 707 reads
ambiguous (3.5 sigma core-less shoulder excess inside the stdmag
12.9 neighbor's halo at 26 arcsec - the patrol-plate pattern
adjudicated in detail for hya J093932). The control reads
present at 8.9 sigma. No plate shows the star at catalog
brightness. Detail in the dossier's cutout-gate section.

Open question: decades-long faint episode. Next steps: Helium
critique of the updated dossier, then VSX check. It is NOT a
discovery and must not be described as one.
""",
    "van_peg_377": """# Adjudication: N0330031725 (field peg) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_peg_377_dossier.md`.

## Ruling: **UNRESOLVED - live candidate (cutout gate SURVIVED)**

What is established (dossier): the star is in Gaia DR3 today at
catalog brightness; the late absence is not cut-manufactured and
not a field-wide coverage cliff; proper motion is too small.

**Cutout gate (2026-12-22): SURVIVED.** Both late deep plates
read absent (mc 37104, lim 17.4: mirror excess -0.6 sigma; rh
15489, lim 16.1: -0.1 sigma; witnesses at 11-15 sigma). This is
the reddest of the eleven (color 1.79), and the queue's
red-source rule cuts in the candidate's favor here: the deepest
plates in its set are exactly the ones that show nothing. The
control reads present at 12.9 sigma. Detail in the dossier's
cutout-gate section.

Open question: decades-long faint episode (for a red source,
a B-band episode is also the easiest to hide in). Next steps:
Helium critique of the updated dossier, then VSX check. It is
NOT a discovery and must not be described as one.
""",
    "van_eri_148": """# Adjudication: S0332010107 (field eri) - vanished flag

Date: 2026-12-22 (cutout gate added same day). Dossier: `van_eri_148_dossier.md`.

## Ruling: **UNRESOLVED - live candidate (cutout gate SURVIVED)**

What is established (dossier): the star is in Gaia DR3 today at
catalog brightness; the late absence is not cut-manufactured and
not a field-wide coverage cliff; proper motion is too small.
With 25 deep opportunities this is the thinnest file of the
eleven.

**Cutout gate (2026-12-22): SURVIVED.** mf 39414 and rb 17024
read absent (mirror excess 0.5 and -0.1 sigma; witnesses at 28
and 11 sigma); b 75708 reads ambiguous (broad flux, 2.7 sigma,
no core). The control reads present at 7.3 sigma. The two clean
plates are decisive against presence at catalog brightness.
Detail in the dossier's cutout-gate section.

Open question: decades-long faint episode. Next steps: Helium
critique of the updated dossier, then VSX check. It is NOT a
discovery and must not be described as one.
""",
}


def main():
    for stem, verdict in VERDICTS.items():
        dpath = os.path.join(CAND, f"{stem}_dossier.md")
        with open(dpath) as f:
            text = f.read()
        if "## Plate cutout gate (2026-12-22)" not in text:
            text = text.rstrip() + "\n" + dossier_section(stem, verdict)
            with open(dpath, "w") as f:
                f.write(text)
            print(stem, "dossier section appended")
        apath = os.path.join(CAND, f"{stem}_dossier.adjudication.md")
        with open(apath, "w") as f:
            f.write(ADJUDICATIONS[stem])
        print(stem, "adjudication rewritten")


if __name__ == "__main__":
    main()
