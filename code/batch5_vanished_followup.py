#!/usr/bin/env python3
"""Batch-5 vanished follow-up: Gaia cross-match + screen-upgrade checks.

Reads the candidate flags from runs/2026-12-22-vanished-batch5/<field>/
stats.jsonl, queries Gaia DR3 (30 arcsec cone, via the gaia_cone /
tap_query machinery in crossmatch_vanished.py), and applies the
campaign screen upgrades established in batches 3-4:

  - PM check: a flag whose nearest Gaia counterpart has a proper
    motion that displaces it by >= 6 arcsec between its last DASCH
    detection and the Gaia epoch (2016.0) is KILLED (the vi2
    T089305111 mechanism: the star walked out of the extraction
    window). 3-6 arcsec is recorded as a partial contributor.
  - Weak statistics: expected late detections lambda = early deep
    detection fraction x sane late deep opportunities; lambda < 3
    (P(0) > 0.05) is KILLED (the aqr S3310033779 precedent,
    lambda ~ 2.4).
  - Coverage cliff: per field, the fraction of screenable-early
    sources whose last detection is before 1950; a flag in a field
    where that fraction exceeds 15% does not survive (batch-4 fields
    ran 0-3%).
  - Cut 6 (15 arcsec): every refcat entry within 15 arcsec is listed;
    a BRIGHTER neighbor within 15 arcsec whose own last detection is
    more than 5 yr later than the flag's is the src_033 flux-filing
    configuration and the flag does not survive.

Outputs in runs/2026-12-22-vanished-batch5/:
  gaia_crossmatch.json  {"field:ref": {stdmag, color, gaia: [...]}}
  gaia_pm.json          {"field:ref": {sep0, G, pm_mas_yr, ...}}
  field_control.json    per-field coverage-cliff statistics
  adjudication_checks.json  per-flag check outcomes and verdicts
"""

import json
import os
import sys

import numpy as np

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
VB = os.path.join(PROJECT, "runs", "2026-12-22-vanished-batch5")
DIM = os.path.join(PROJECT, "runs", "2026-12-22-dimming-batch5")
FIELDS = ["tri", "phe", "cnc", "crt", "cap", "lep"]

sys.path.insert(0, os.path.join(PROJECT, "code"))
from crossmatch_vanished import gaia_cone  # noqa: E402

GAIA_EPOCH = 2016.0


def load_stats(field):
    recs = []
    with open(os.path.join(VB, field, "stats.jsonl")) as f:
        for line in f:
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    return recs


def main():
    all_recs = {}
    field_control = {}
    flags = []
    for field in FIELDS:
        recs = load_stats(field)
        all_recs[field] = {r["ref_text"]: r for r in recs}
        scr = [r for r in recs if r.get("screenable_early")]
        lasts = [r["t_last_det"] for r in scr
                 if r.get("t_last_det") is not None]
        frac_early_end = (float(np.mean([t < 1950.0 for t in lasts]))
                          if lasts else None)
        field_control[field] = {
            "n_screenable_early": len(scr),
            "frac_last_det_before_1950": frac_early_end,
            "median_last_det": float(np.median(lasts)) if lasts else None,
        }
        for r in recs:
            if str(r.get("status", "")).startswith("candidate"):
                flags.append((field, r))
    print(f"flags: {len(flags)}")
    with open(os.path.join(VB, "field_control.json"), "w") as f:
        json.dump(field_control, f, indent=1)

    # census for the cut-6 neighbor check (every refcat entry)
    cens = {}
    for field in FIELDS:
        with open(os.path.join(DIM, field, "census.json")) as f:
            cens[field] = json.load(f)["sources"]

    xmatch, pm_out, checks = {}, {}, {}
    for field, r in flags:
        key = f"{field}:{r['ref_text']}"
        rows = gaia_cone(r["ra_deg"], r["dec_deg"], radius_arcsec=30.0)
        grow = []
        for g in rows:
            bprp = None
            if g.get("phot_bp_mean_mag") is not None and \
                    g.get("phot_rp_mean_mag") is not None:
                bprp = round(g["phot_bp_mean_mag"]
                             - g["phot_rp_mean_mag"], 2)
            grow.append({"sep": round(g["sep_arcsec"], 1),
                         "G": (round(g["phot_g_mean_mag"], 2)
                               if g.get("phot_g_mean_mag") is not None
                               else None),
                         "bprp": bprp})
        xmatch[key] = {"stdmag": r["stdmag"], "color": r.get("color"),
                       "gaia": grow}
        nearest = rows[0] if rows else None
        pm_tot = None
        if nearest is not None and nearest.get("pmra") is not None \
                and nearest.get("pmdec") is not None:
            pm_tot = float(np.hypot(nearest["pmra"], nearest["pmdec"]))
        disp_1950 = (pm_tot * (GAIA_EPOCH - 1950.0) / 1000.0
                     if pm_tot is not None else None)
        disp_lastdet = (pm_tot * (GAIA_EPOCH - r["t_last_det"]) / 1000.0
                        if pm_tot is not None
                        and r.get("t_last_det") is not None else None)
        pm_out[key] = {
            "sep0": (round(nearest["sep_arcsec"], 2)
                     if nearest is not None else None),
            "G": (nearest.get("phot_g_mean_mag")
                  if nearest is not None else None),
            "pm_mas_yr": (round(pm_tot, 1) if pm_tot is not None
                          else None),
            "disp_1950_2016_arcsec": (round(disp_1950, 1)
                                      if disp_1950 is not None else None),
            "disp_lastdet_2016_arcsec": (round(disp_lastdet, 1)
                                         if disp_lastdet is not None
                                         else None),
        }

        # --- upgrade checks ---
        chk = {}
        # weak statistics
        lam = r["early_det_frac_deep"] * r["n_late_deep_opp_sane"]
        chk["expected_late_det"] = round(lam, 2)
        chk["weak_statistics"] = bool(lam < 3.0)
        # PM
        chk["pm_disp_since_lastdet_arcsec"] = pm_out[key][
            "disp_lastdet_2016_arcsec"]
        chk["pm_kill"] = bool(disp_lastdet is not None
                              and disp_lastdet >= 6.0)
        chk["pm_partial"] = bool(disp_lastdet is not None
                                 and 3.0 <= disp_lastdet < 6.0)
        # coverage cliff
        fc = field_control[field]["frac_last_det_before_1950"]
        chk["field_frac_end_before_1950"] = fc
        chk["coverage_cliff"] = bool(fc is not None and fc > 0.15)
        # cut 6: all refcat entries within 15 arcsec
        srcs = cens[field]
        cosd = np.cos(np.radians(r["dec_deg"]))
        neigh = []
        for k, s in srcs.items():
            if k == r["ref_text"]:
                continue
            d = np.hypot((s["ra_deg"] - r["ra_deg"]) * cosd,
                         s["dec_deg"] - r["dec_deg"]) * 3600.0
            if d <= 15.0:
                neigh.append({"ref_text": k, "sep_arcsec": round(float(d), 1),
                              "stdmag": s["stdmag"]})
        chk["refcat_within_15arcsec"] = neigh
        cut6_fail = None
        for nb in neigh:
            if nb["stdmag"] is not None and nb["stdmag"] < r["stdmag"]:
                nrec = all_recs[field].get(nb["ref_text"])
                if nrec is not None and nrec.get("t_last_det") is not None \
                        and r.get("t_last_det") is not None \
                        and nrec["t_last_det"] > r["t_last_det"] + 5.0:
                    cut6_fail = (f"brighter neighbor {nb['ref_text']} at "
                                 f"{nb['sep_arcsec']} arcsec (stdmag "
                                 f"{nb['stdmag']:.2f} vs {r['stdmag']:.2f}) "
                                 f"detected until {nrec['t_last_det']:.1f}, "
                                 f"after the flag's last detection "
                                 f"{r['t_last_det']:.1f}: src_033 flux-filing "
                                 f"configuration")
        chk["cut6_fail"] = cut6_fail

        if chk["pm_kill"]:
            verdict = "KILLED - proper motion"
        elif chk["weak_statistics"]:
            verdict = "KILLED - weak statistics"
        elif chk["coverage_cliff"]:
            verdict = "KILLED - field coverage cliff"
        elif cut6_fail:
            verdict = "HELD - cut 6 neighbor configuration"
        else:
            verdict = "SURVIVES - dossier"
        chk["verdict"] = verdict
        checks[key] = chk
        print(f"{key}: {verdict} (lambda={lam:.2f}, "
              f"pm_disp={pm_out[key]['disp_lastdet_2016_arcsec']}, "
              f"cliff={fc}, cut6={'FAIL' if cut6_fail else 'ok'})")

    with open(os.path.join(VB, "gaia_crossmatch.json"), "w") as f:
        json.dump(xmatch, f, indent=1)
    with open(os.path.join(VB, "gaia_pm.json"), "w") as f:
        json.dump(pm_out, f, indent=1)
    with open(os.path.join(VB, "adjudication_checks.json"), "w") as f:
        json.dump(checks, f, indent=1)
    print("wrote gaia_crossmatch.json, gaia_pm.json, "
          "field_control.json, adjudication_checks.json")


if __name__ == "__main__":
    main()
