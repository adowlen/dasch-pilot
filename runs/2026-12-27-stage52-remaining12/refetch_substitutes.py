#!/usr/bin/env python3
"""Substitute faint nights for null Starglass returns (crt_src_0142, ser_src_0132).

crt_src_0142: all three planned rb faint plates returned null; substitute
other dossier anomalous nights 1948.245, 1946.183, 1947.211 (same series rb).
ser_src_0132: rh 299 (1928.399) returned null; substitute 1929.258 (+0.63).
Reuses the existing sessions and the same analyze/render code.
"""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import inspect_remaining12 as base
from daschlab import open_session

SUBS = {
    "crt_src_0142": [1948.245, 1946.183, 1947.211],
    "ser_src_0132": [1929.258],
}

def main():
    base.dasch_fetch.ensure_api_key()
    with open(os.path.join(base.HERE, "results.json")) as f:
        doc = json.load(f)
    results = doc["results"]; counts = doc["counts"]
    for stem, years in SUBS.items():
        cfg = base.CANDS[stem]
        r = results[stem]
        sess = open_session(os.path.join(base.HERE, "sessions", stem), interactive=False)
        sess.select_target(ra_deg=cfg["ra"], dec_deg=cfg["dec"])
        sess.select_refcat("apass")
        rc = sess.refcat()
        stars = [{"ref_text": str(rc[j]["ref_text"]), "ra": float(rc[j]["pos"].ra.deg),
                  "dec": float(rc[j]["pos"].dec.deg), "stdmag": float(rc[j]["stdmag"]),
                  "is_target": int(j) == 0} for j in range(len(rc)) if float(rc[j]["stdmag"]) <= 16.5]
        lc = sess.lightcurve(0)
        t = np.asarray(lc["time"].decimalyear, dtype=float)
        mag = base.col(lc, "magcal_magdep"); lim = base.col(lc, "limiting_mag_local")
        ser = np.array([str(x).lower() for x in lc["series"]])
        plate = base.col(lc, "platenum", int); expid = base.col(lc, "exp_local_id", int)
        ser_mask = ser == cfg["series"]
        for yr in years:
            idx = np.where(ser_mask & np.isfinite(mag))[0]
            j = int(idx[np.argmin(np.abs(t[idx]-yr))])
            if abs(t[j]-yr) >= 0.02:
                r["plates"].append({"label": f"sub_{yr}", "error": "no matching lightcurve row"})
                continue
            e = {"label": f"sub_{yr}", "series": str(ser[j]), "platenum": int(plate[j]),
                 "year": float(t[j]), "lc_mag": float(mag[j]),
                 "lim": float(lim[j]) if np.isfinite(lim[j]) else None,
                 "lc_resid_vs_baseline": float(mag[j]-cfg["baseline"])}
            try:
                rel = sess.cutout(int(expid[j])); counts["cutout"] += 1
                e["cutout"] = rel
                if rel:
                    counts["cutout_delivered"] += 1
                    a, data, tgt = base.analyze(str(sess.path(rel)), [dict(s) for s in stars])
                    e["analysis"] = a
                    base.render_png(data, tgt, os.path.join(base.HERE, "png", f"{stem}_{e['label']}_{int(plate[j])}.png"), a["border"], a["noise"])
            except Exception as ex:
                e["cutout_error"] = repr(ex)
            print(stem, e["label"], e["series"], e["platenum"], e["year"], "cutout:", e.get("cutout"), "resid:", (e.get("analysis") or {}).get("target_resid_mag"), flush=True)
            r["plates"].append(e)
        with open(os.path.join(base.HERE, "results.json"), "w") as f:
            json.dump({"counts": counts, "results": results}, f, indent=2)
    print("COUNTS", counts)

if __name__ == "__main__":
    main()
