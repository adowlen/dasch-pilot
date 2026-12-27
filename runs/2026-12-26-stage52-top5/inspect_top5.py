#!/usr/bin/env python3
"""Stage 5.2 top-5 plate inspection (2026-12-26, Alex approved via Space).

For each candidate, per the stage52_prep.md plan: fetch Starglass cutouts
for the planned faint nights plus bracketing normal nights in the best
series (<=5 per candidate). Measure each cutout independently of the
DASCH pipeline photometry: WCS-registered aperture fluxes for every
refcat star in frame, a robust log-flux vs catalog-mag fit on isolated
neighbour stars, and the target's inferred magnitude residual
(inferred - catalog; positive = fainter than neighbours say it should
be). Also renders full-frame and centre-zoom PNGs for visual defect /
blend / elongation checks.

Outputs: results.json in this directory, plus png/ zooms.
Run with the project venv.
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

CANDS = {
    "gru_src_0018": dict(ra=339.27510, dec=-49.42197, series="am",
                         faint=[1941.425, 1944.467, 1947.602],
                         brackets=["before", "after"],
                         window=(1940.75, 1950.75), baseline=12.512),
    "tel_src_0189": dict(ra=303.06240, dec=-54.98702, series="b",
                         faint=[1938.720, 1938.862, 1940.432],
                         brackets=["nearest"],
                         window=(1937.00, 1947.00), baseline=10.368),
    "lib_src_0133": dict(ra=230.49824, dec=-15.08225, series="b",
                         faint=[1940.641, 1938.643, 1941.255],
                         brackets=["nearest"],
                         window=(1934.50, 1944.50), baseline=10.683),
    "lib_src_0118": dict(ra=230.33873, dec=-15.54697, series="b",
                         faint=[1940.274, 1940.658, 1948.270],
                         brackets=["nearest"],
                         window=(1939.25, 1949.25), baseline=11.478),
    "ind_src_0028": dict(ra=329.22517, dec=-54.77870, series="b",
                         faint=[1905.527, 1909.497, 1901.696],
                         brackets=["nearest"],
                         window=(1901.50, 1911.50), baseline=13.864),
}
COUNTS = {"querycat": 0, "lightcurve": 0, "cutout": 0}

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
        [data[:3,:].ravel(), data[-3:,:].ravel(), data[:,:3].ravel(), data[:,-3:].ravel()])))
    mad = float(np.nanmedian(np.abs(data-border)))
    noise = 1.4826*mad if mad > 0 else 1.0
    for s in stars:
        px, py = wcs.world_to_pixel_values(s["ra"], s["dec"])
        s["px"], s["py"] = float(px), float(py)
        s["in_frame"] = (15 <= s["px"] < w-15 and 15 <= s["py"] < h-15)
        af = aperture_flux(data, s["px"], s["py"]) if s["in_frame"] else None
        s["flux"] = (af[0] - border*af[1]) if af else None
        # peak within 6px
        xi, yi = int(round(s["px"])), int(round(s["py"]))
        s["peak_sig"] = float((np.nanmax(data[max(0,yi-6):yi+7, max(0,xi-6):xi+7]) - border)/noise) if s["in_frame"] else None
    def nearest_d(s):
        return min((np.hypot(s["px"]-o["px"], s["py"]-o["py"]) for o in stars if o is not s and o["in_frame"]), default=1e9)
    tgt = next(s for s in stars if s["is_target"])
    # fit neighbours: isolated, in frame, positive flux, not target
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
        res["fit_slope"] = float(A[0]); res["fit_rms_mag"] = float(np.std(r[keep])/abs(A[0])) if A[0]!=0 else None
        res["neighbor_resid_median_mag"] = float(np.median(r[keep])/A[0])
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
        # witnesses: neighbours within 0.7 mag of target with strong peaks
        wit = [s for s in fit if abs(s["stdmag"]-tgt["stdmag"]) <= 0.7]
        res["n_witness_similar_mag"] = len(wit)
        res["witness_peak_sig_median"] = float(np.median([s["peak_sig"] for s in wit])) if wit else None
    # nearest neighbour of target in frame
    nn = min(( (np.hypot(tgt["px"]-o["px"], tgt["py"]-o["py"])*1.44, o) for o in stars if o is not tgt and o["in_frame"]), key=lambda t: t[0], default=None)
    if nn: res["nearest_inframe_neighbor"] = {"ref_text": nn[1]["ref_text"], "sep_arcsec": float(nn[0]), "stdmag": nn[1]["stdmag"]}
    # render zooms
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
            img = data[max(0,yi-half):yi+half, max(0,xi-half):xi+half]
            cx, cy = tgt["px"]-max(0,xi-half), tgt["py"]-max(0,yi-half)
        fig, ax = plt.subplots(figsize=(5,5))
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
    results = {}
    for stem, cfg in CANDS.items():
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
        def pick_bracket(kind):
            w0, w1 = cfg["window"]
            if kind == "before":
                idx = np.where(ser_mask & np.isfinite(mag) & (t < w0))[0]
                return int(idx[np.argmax(t[idx])]) if len(idx) else None
            if kind == "after":
                idx = np.where(ser_mask & np.isfinite(mag) & (t > w1))[0]
                return int(idx[np.argmin(t[idx])]) if len(idx) else None
            idx = np.where(ser_mask & np.isfinite(mag) & ((t < w0) | (t > w1)))[0]
            if not len(idx): return None
            d = np.minimum(np.abs(t[idx]-w0), np.abs(t[idx]-w1))
            return int(idx[np.argmin(d)])
        jobs = []
        for yr in cfg["faint"]:
            j = pick_faint(yr)
            jobs.append((f"faint_{yr}", j, yr))
        for b in cfg["brackets"]:
            jobs.append((f"bracket_{b}", pick_bracket(b), None))
        for label, j, yr in jobs:
            if j is None:
                r["plates"].append({"label": label, "error": "no matching lightcurve row"})
                continue
            e = {"label": label, "series": str(ser[j]), "platenum": int(plate[j]),
                 "year": float(t[j]), "lc_mag": float(mag[j]), "lim": float(lim[j]) if np.isfinite(lim[j]) else None,
                 "lc_resid_vs_baseline": float(mag[j]-cfg["baseline"])}
            try:
                rel = sess.cutout(int(expid[j])); COUNTS["cutout"] += 1
                e["cutout"] = rel
                if rel:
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
