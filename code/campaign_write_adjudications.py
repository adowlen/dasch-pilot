#!/usr/bin/env python3
"""Write adjudications for the Cygnus LPV candidates killed by Davey's
own data checks in the 2026-12-22 campaign phase (critique-stage.md
outcome rule: a candidate is killed by substantiated findings or by
Davey's own data checks; these never reached the critique stage
because the claim failed the pre-critique finalist gate - the
BAD_PLATE_QUALITY sensitivity rule the Dec 21 slice's limitations
section imposed on finalists).

Per-candidate deep-only notes are supplied below from the upgrade
results in runs/2026-12-22-campaign-phase/lpv_upgrades.json.
"""

import json
import os

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
UPG = json.load(open(os.path.join(
    PROJECT, "runs", "2026-12-22-campaign-phase", "lpv_upgrades.json")))

DEEP_NOTES = {
    1714: "On deep plates alone there is no periodicity at all (best "
          "period 115.6 d, FAP 0.92). The BAD_PLATE_QUALITY cut leaves "
          "only 29 of 81 points, too few for a rerun. The Dec 21 "
          "period-changer kill of this source (adjudicated, "
          "substantiated) stands independently; the new-LPV claim "
          "dies with it.",
    172: "Deep plates alone peak at 283.9 d (FAP 4.1e-3) - the same "
         "~285 d peak the series-demeaned curve preferred on Dec 21 - "
         "and not at the claimed 1269.3 d. The claim as stated is "
         "dead in every clean subset; the 284 d deep-only peak is a "
         "different, weaker claim and is recorded as a watch note in "
         "the campaign queue, not carried as a candidate.",
    1068: "Deep plates alone peak at 111.6 d (FAP 8.5e-4), 15% from "
          "the claimed 131.2 d and inside the 104-131 d window-"
          "attraction cluster the Dec 21 window check documented. "
          "The claimed period is not reproduced by any clean subset.",
    2137: "Deep plates alone peak at 130.9 d (FAP 1.8e-5) - the "
          "window-cluster value, not the claimed 176.7 d. The Dec 21 "
          "period-changer kill of this source (adjudicated, "
          "substantiated) stands independently; the new-LPV claim "
          "dies with it.",
    1981: "Deep plates alone peak at 152.6 d (FAP 1.2e-4), 10% from "
          "the claimed 138.6 d; the quality-cut rerun collapses to "
          "81.9 d at FAP 0.055. No clean subset reproduces the claim.",
    2101: "Deep plates alone show nothing (best FAP 0.97). The "
          "claimed signal lives entirely in the shallow/quality-"
          "flagged population.",
    1420: "Deep plates alone peak at 107.9 d (FAP 5.3e-3) against a "
          "claimed 1235.1 d; the quality-cut rerun gives 294.9 d at "
          "FAP 0.093. Three subsets, three periods: the claim is a "
          "plate-population artifact.",
    439: "Deep plates alone peak at 91.1 d (FAP 8.0e-3), 5.7% from "
         "the claimed 86.2 d and outside the finalist rule's 5% "
         "tolerance, while the quality-cut rerun is null (96.1 d, "
         "FAP 0.57, 50 points). The claim does not survive either "
         "clean subset at its stated period.",
    80: "Deep plates alone peak at 111.5 d (FAP 1.4e-4), not the "
        "claimed 176.9 d; the quality-cut rerun gives 311.7 d at "
        "FAP 0.053. No clean subset reproduces the claim.",
    985: "Deep plates alone peak at 130.2 d (FAP 2.8e-4) - the "
         "window-cluster value, not the claimed 160.0 d; the "
         "quality-cut rerun is null (90.5 d, FAP 0.72).",
    1499: "Deep plates alone peak at 131.2 d (FAP 1.5e-4) - the "
          "window-cluster value, not the claimed 163.8 d; the "
          "quality-cut rerun gives 1191.0 d at FAP 0.02 with the "
          "amplitude intact but the period unrecognizable.",
    185: "Deep plates alone peak at 622.8 d (FAP 4.6e-3) against a "
         "claimed 433.5 d, despite the strongest formal FAP of the "
         "18 on the full sample (1.8e-10). Formal significance on "
         "the raw population was depth-censoring structure, not a "
         "period.",
    242: "Deep plates alone peak at 103.9 d (FAP 1.0e-4) against a "
         "claimed 1233.9 d; the quality-cut rerun is null (107.7 d, "
         "FAP 0.37). The long claimed period is an era/depth-mix "
         "artifact.",
}

for lid, note in DEEP_NOTES.items():
    o = UPG[str(lid)]
    s = o["bit8_24_ls"]
    d = o["depth_split"]
    b = o["bflags_survivors"]
    g = o["gaia"]["rows"][0] if o["gaia"].get("rows") else None
    base = o["baseline_ls"]
    if "period_d" in s:
        sens = (f"leaves {s['n']} of {o['n_surv_recomputed']} points; "
                f"the rerun's best period is {s['period_d']:.1f} d "
                f"(a {s['period_frac_shift']*100:.0f}% shift), power "
                f"{s['power']:.3f}, FAP {s['fap']:.2e}, folded amplitude "
                f"{s['folded_amplitude_mag']:.2f} mag. The rule requires "
                f"FAP < 0.01 at the claimed period within 5% with "
                f"amplitude >= 0.5 mag: FAILED on every clause that "
                f"applies.")
    else:
        sens = (f"leaves {s['n']} of {o['n_surv_recomputed']} points, "
                f"too few for an LS rerun at all. The rule requires the "
                f"signal to persist: FAILED.")
    lines = [
        f"# Adjudication: {o['ref_text']} (field cyg, local_id {lid}) - "
        f"LPV new_lpv claim",
        "",
        "**Ruling: KILLED on Davey's own data checks** (critique-stage.md "
        "outcome rule), 2026-12-22 campaign phase. The claim failed the "
        "pre-critique finalist gate the Dec 21 slice imposed on its own "
        "finalists, so no Helium critique was run: there was no "
        "surviving claim left to critique. The dossier, including the "
        "section-10 upgrade checks, stands as the record.",
        "",
        f"Claim as dossiered: new LPV, period {base['period_d']:.1f} d, "
        f"folded amplitude {o['orig_amplitude']:.2f} mag, FAP "
        f"{base['fap']:.2e} on {o['n_surv_recomputed']} surviving "
        f"detections.",
        "",
        "## Findings",
        "",
        f"1. **BAD_PLATE_QUALITY sensitivity (finalist rule): "
        f"SUBSTANTIATED against the claim.** Cutting AFLAGS bits 8/24 "
        f"{sens}",
        "",
        f"2. **Depth censoring (OY Cyg rule): SUBSTANTIATED as a "
        f"confound.** Measured magnitude tracks plate depth across the "
        f"whole survivor set: Spearman(mag, limiting_mag_local) = "
        f"{d['spearman_mag_lim']:.2f}; deep-plate median "
        f"{d.get('median_deep', float('nan')):.2f} vs shallow-plate "
        f"median {d.get('median_shallow', float('nan')):.2f}. At "
        f"stdmag {o['stdmag']:.2f} the star sits at the plate "
        f"threshold, so shallow plates register it only near maximum "
        f"light - the exact mechanism that manufactured OY Cyg's "
        f"fake brightening. {note}",
        "",
        f"3. **bflags**: {o['n_blend_flagged']} of "
        f"{o['n_surv_recomputed']} survivors carry a blend-family "
        f"bflag (BLEND {b['BLEND']}, CORRECTED_FOR_BLEND "
        f"{b['CORRECTED_FOR_BLEND']}, DEBLEND_OVERFLOW "
        f"{b['DEBLEND_OVERFLOW']}), including {o['extremes_blend_flagged']} "
        f"of the {o['extremes_n']} extreme points. Recorded; not the "
        f"primary kill mechanism here.",
        "",
        (f"4. **Identity is not the problem.** Gaia DR3 has the star "
         f"at {g['sep_arcsec']:.1f} arcsec (G "
         f"{g['phot_g_mean_mag']:.2f}); VSX still has no entry within "
         f"20 arcsec. The failure is plate photometry at threshold, "
         f"not misidentification." if g else
         "4. Gaia cross-match unavailable for this candidate; VSX "
         "still has no entry within 20 arcsec."),
        "",
        "## Disposition",
        "",
        "Closed. Not a candidate. If a future pass revisits this "
        "field, any new claim for this source must be built on deep "
        "plates only, pass the bit-8/24 sensitivity rule at its "
        "stated period, and carry a depth-censoring control.",
        "",
    ]
    path = os.path.join(
        PROJECT, "candidates",
        f"lpv_cyg_{lid:03d}_new_lpv_dossier.adjudication.md")
    with open(path, "w") as f:
        f.write("\n".join(lines))
    print("wrote", path)
