#!/usr/bin/env python3
"""Stage 5.2 plate inspection, remaining 12 of the v5 Channel 1 queue.

Written 2026-12-27 for this run, following the method documented in the
top-5 report (runs/2026-12-26-stage52-top5/REPORT.md in the git mirror):
Starglass cutouts for the prep pack's planned faint nights plus a
bracketing normal night per candidate (<=5 per candidate); WCS-registered
aperture fluxes (r=5 px) for every refcat star in frame; target residual
from a robust local log-flux/mag fit over neighbours; zoom renders for
visual defect/blend checks. Plate plans and decision rules:
runs/2026-12-26-v5-run/stage52_prep.md (git mirror), applied unsoftened.
"""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np
import dasch_fetch
from daschlab import open_session
from astropy.io import fits
from astropy.wcs import WCS

# stem: ra, dec, series, faint nights (prep pack), window, baseline mag
CANDS = {
    "ind_src_0162": dict(ra=330.57558, dec=-54.97614, series="b",
                         faint=[1902.522, 1905.762, 1909.497],
                         window=(1902.50, 1912.50), baseline=13.897),
    "crt_src_0065": dict(ra=169.92523, dec=-15.03622, series="b",
                         faint=[1940.333, 1945.492, 1936.057],
                         window=(1935.50, 1945.50), baseline=10.839),
    "aqr_src_0183": dict(ra=315.18782, dec=-5.07826, series="b",
                         faint=[1947.460, 1941.657, 1942.830],
                         window=(1937.50, 1947.50), baseline=10.986),
    "aqr_src_0147": dict(ra=314.98972, dec=-4.59239, series="b",
                         faint=[1949.337, 1948.652, 1942.830],
                         window=(1942.50, 1952.50), baseline=10.436),
    "aps_src_0106": dict(ra=255.66716, dec=-81.33444, series="mf",
                         faint=[1936.606, 1937.577, 1938.263],
                         window=(1936.50, 1941.50), baseline=10.878),
    "vi2_src_0077": dict(ra=205.40915, dec=7.60594, series="rh",
                         faint=[1932.328, 1931.990, 1928.173],
                         window=(1927.50, 1932.50), baseline=9.804),
    "aqr_src_0129": dict(ra=314.90283, dec=-5.57717, series="b",
                         faint=[1909.494, 1910.620, 1907.650],
                         window=(1907.50, 1912.50), baseline=12.433),
    "crt_src_0142": dict(ra=170.46433, dec=-14.87252, series="rb",
                         faint=[1949.331, 1947.386, 1950.509],
                         window=(1945.25, 1955.25), baseline=10.797),
    "um3_src_0139": dict(ra=201.47060, dec=64.75511, series="rh",
                         faint=[1929.338, 1930.420, 1931.212],
                         window=(1929.25, 1931.25), baseline=11.869),
    "hyi_src_0159": dict(ra=23.48225, dec=-60.01053, series="ax",
                         faint=[1935.567, 1933.493, 1933.647],
                         window=(1930.75, 1935.75), baseline=9.866),
    "lep_src_0072": dict(ra=81.71480, dec=-19.40708, series="am",
                         faint=[1946.978, 1947.767, 1950.644],
                         window=(1946.25, 1951.25), baseline=11.244),
    "ser_src_0132": dict(ra=228.47508, dec=19.68182, series="rh",
                         faint=[1929.215, 1928.399],
                         window=(1927.50, 1929.50), baseline=12.390),
}
COUNTS = {"querycat": 0, "lightcurve": 0, "cutout": 0, "cutout_delivered": 0}

def col(lc, name, cast=float):
    try:
        return np.asarray(lc[name], dtype=cast)
    except Exception:
        return np.array([cast(x) if x is not None else np.nan for x in lc[name]])

def aperture_flux(data, x, y, r=5):
    h, w = data.shape
    xi, yi = int(round(x)), int(round(y))
    if xi < r+1 or yi < r+1 or xi >= w-r-1 or yi >= h-r-1:
        return None
    sub = data[yi-r:yi+r+1, xi-r:xi+r+1]
    yy, xx = np.mgrid[-r:r+1, -r:r+1]
    m = xx*xx + yy*yy <= r*r
    return float(np.nansum(sub[m])), int(m.sum())

def analyze(path, stars):
    data = fits.getdata(path).astype(float)
    hdr = fits.getheader(path)
    wcs = WCS(hdr)
    h, w = data.shape
    border = float(np.nanmedian(np.concatenate(
        [data[:3, :].ravel(), data[-3:, :].ravel(), data[:, :3].ravel(), data[:, -3:].ravel()])))
    mad = float(np.nanmedian(np.abs(data-border)))
    noise = 1.4826*mad if mad > 0 else 1.0
    for s in stars:
        px, py = wcs.world_to_pixel_values(s["ra"], s["dec"])
        s["px"], s["py"] = float(px), float(py)
        s["in_frame"] = (15 <= s["px"] < w-15 and 15 <= s["py"] < h-15)
        af = aperture_flux(data, s["px"], s["py"]) if s["in_frame"] else None
        s["flux"] = (af[0] - border*af[1]) if af else None
        xi, yi = int(round(s["px"])), int(round(s["py"]))
        s["peak_sig"] = float((np.nanmax(data[max(0, yi-6):yi+7, max(0, xi-6):xi+7]) - border)/noise) if s["in_frame"] else None
    def nearest_d(s):
        return min((np.hypot(s["px"]-o["px"], s["py"]-o["py"]) for o in stars if o is not s and o["in_frame"]), default=1e9)
    tgt = next(s for s in stars if s["is_target"])
    fit = [s for s in stars if not s["is_target"] and s["in_frame"] and s["flux"] and s["flux"] > 3*noise*10 and nearest_d(s) > 25]
    res = {"border": border, "noise": noise, "n_fit_stars": len(fit)}
    if len(fit) >= 5 and tgt["flux"] is not None:
        x = np.array([s["stdmag"] for s in fit]); y = np.log10(np.array([s["flux"] for s in fit]))
        keep = np.ones(len(x), bool)
        for _ in range(3):
            A = np.polyfit(x[keep], y[keep], 1)
            r = y - np.polyval(A, x)
            sd = np.std(r[keep]) or 1e-6
            keep = np.abs(r - np.median(r[keep])) < 2.5*sd
        A = np.polyfit(x[keep], y[keep], 1)
        r = y - np.polyval(A, x)
        res["fit_slope"] = float(A[0]); res["fit_rms_mag"] = float(np.std(r[keep])/abs(A[0])) if A[0] != 0 else None
        res["neighbor_resid_scatter_mag"] = float(np.std(r[keep]/A[0]))
        if tgt["flux"] and tgt["flux"] > 0:
            inferred = (np.log10(tgt["flux"]) - A[1]) / A[0]
            res["target_inferred_mag"] = float(inferred)
            res["target_resid_mag"] = float(inferred - tgt["stdmag"])
        else:
            res["target_inferred_mag"] = None
            res["target_resid_mag"] = None
            res["target_flux_nonpositive"] = True
        res["target_flux"] = float(tgt["flux"]); res["target_peak_sig"] = tgt["peak_sig"]
        wit = [s for s in fit if abs(s["stdmag"]-tgt["stdmag"]) <= 0.7]
        res["n_witness_similar_mag"] = len(wit)
        res["witness_peak_sig_median"] = float(np.median([s["peak_sig"] for s in wit])) if wit else None
    nn = min(((np.hypot(tgt["px"]-o["px"], tgt["py"]-o["py"])*1.44, o) for o in stars if o is not tgt and o["in_frame"]), key=lambda t: t[0], default=None)
    if nn:
        res["nearest_inframe_neighbor"] = {"ref_text": nn[1]["ref_text"], "sep_arcsec": float(nn[0]), "stdmag": nn[1]["stdmag"]}
    return res, data, tgt

def render_png(data, tgt, out, border, noise):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    lo, hi = border + 1*noise, border + 25*noise
    for name, half in [("full", None), ("zoom", 60)]:
        if half is None:
            img = data; cx, cy = tgt["px"], tgt["py"]
        else:
            xi, yi = int(round(tgt["px"])), int(round(tgt["py"]))
            img = data[max(0, yi-half):yi+half, max(0, xi-half):xi+half]
            cx, cy = tgt["px"]-max(0, xi-half), tgt["py"]-max(0, yi-half)
        fig, ax = plt.subplots(figsize=(5, 5))
        ax.imshow(np.clip(img, lo, hi), cmap="gray_r", origin="lower", vmin=lo, vmax=hi)
        ax.plot(cx, cy, marker="+", color="red", ms=18, mew=1.5)
        circ = plt.Circle((cx, cy), 10, color="red", fill=False, lw=1)
        ax.add_patch(circ)
        ax.set_xticks([]); ax.set_yticks([])
        fig.tight_layout()
        fig.savefig(out.replace(".png", f"_{name}.png"), dpi=90)
        plt.close(fig)

def main():
    dasch_fetch.ensure_api_key()
    os.makedirs(os.path.join(HERE, "png"), exist_ok=True)
    only = sys.argv[1:] or None
    results = {}
    if os.path.exists(os.path.join(HERE, "results.json")):
        with open(os.path.join(HERE, "results.json")) as f:
            prev = json.load(f)
        results = prev.get("results", {})
        for k, v in prev.get("counts", {}).items():
            if k in COUNTS and isinstance(v, int):
                COUNTS[k] = max(COUNTS[k], v) if False else COUNTS[k]
    for stem, cfg in CANDS.items():
        if only and stem not in only:
            continue
        print(f"=== {stem} ===", flush=True)
        r = {"stem": stem, "plates": []}
        sess = open_session(os.path.join(HERE, "sessions", stem), interactive=False)
        sess.select_target(ra_deg=cfg["ra"], dec_deg=cfg["dec"])
        sess.select_refcat("apass")
        COUNTS["querycat"] += 2
        rc = sess.refcat()
        r["ref_text"] = str(rc[0]["ref_text"]); r["stdmag"] = float(rc[0]["stdmag"])
        stars = [{"ref_text": str(rc[j]["ref_text"]), "ra": float(rc[j]["pos"].ra.deg),
                  "dec": float(rc[j]["pos"].dec.deg), "stdmag": float(rc[j]["stdmag"]),
                  "is_target": int(j) == 0} for j in range(len(rc)) if float(rc[j]["stdmag"]) <= 16.5]
        lc = sess.lightcurve(0); COUNTS["lightcurve"] += 1
        t = np.asarray(lc["time"].decimalyear, dtype=float)
        mag = col(lc, "magcal_magdep"); lim = col(lc, "limiting_mag_local")
        ser = np.array([str(x).lower() for x in lc["series"]])
        plate = col(lc, "platenum", int); expid = col(lc, "exp_local_id", int)
        ser_mask = ser == cfg["series"]
        def pick_faint(yr):
            idx = np.where(ser_mask & np.isfinite(mag))[0]
            j = idx[np.argmin(np.abs(t[idx]-yr))]
            return int(j) if abs(t[j]-yr) < 0.02 else None
        def pick_bracket():
            w0, w1 = cfg["window"]
            idx = np.where(ser_mask & np.isfinite(mag) & ((t < w0) | (t > w1)))[0]
            if not len(idx):
                return None
            d = np.minimum(np.abs(t[idx]-w0), np.abs(t[idx]-w1))
            return int(idx[np.argmin(d)])
        jobs = [(f"faint_{yr}", pick_faint(yr), yr) for yr in cfg["faint"]]
        jobs.append(("bracket_nearest", pick_bracket(), None))
        for label, j, yr in jobs:
            if j is None:
                r["plates"].append({"label": label, "error": "no matching lightcurve row"})
                continue
            e = {"label": label, "series": str(ser[j]), "platenum": int(plate[j]),
                 "year": float(t[j]), "lc_mag": float(mag[j]),
                 "lim": float(lim[j]) if np.isfinite(lim[j]) else None,
                 "lc_resid_vs_baseline": float(mag[j]-cfg["baseline"])}
            try:
                rel = sess.cutout(int(expid[j])); COUNTS["cutout"] += 1
                e["cutout"] = rel
                if rel:
                    COUNTS["cutout_delivered"] += 1
                    stars_copy = [dict(s) for s in stars]
                    a, data, tgt = analyze(str(sess.path(rel)), stars_copy)
                    e["analysis"] = a
                    render_png(data, tgt, os.path.join(HERE, "png", f"{stem}_{label}_{int(plate[j])}.png"), a["border"], a["noise"])
            except Exception as ex:
                e["cutout_error"] = repr(ex)
            resid = (e.get("analysis") or {}).get("target_resid_mag")
            print(f"  {label} {e['series']} {e['platenum']} {e['year']:.3f} lc_resid {e['lc_resid_vs_baseline']:+.2f} img_resid {resid}", flush=True)
            r["plates"].append(e)
        results[stem] = r
        with open(os.path.join(HERE, "results.json"), "w") as f:
            json.dump({"counts": COUNTS, "results": results}, f, indent=2)
    print("COUNTS", COUNTS)

if __name__ == "__main__":
    main()
