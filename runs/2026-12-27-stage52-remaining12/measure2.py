#!/usr/bin/env python3
"""Second-pass measurement of the remaining-12 evidence cutouts (offline).

Same three methods as the top-5 second pass:
 A witness: neighbours within +-1.0 mag of target, isolated >15 px;
   resid = -2.5log10(F_tgt/median F_wit) - (mag_tgt - median mag_wit),
   with leave-one-out scatter for the witnesses.
 B local fit: neighbours within +-2.0 mag, isolated >15 px, robust
   linear log10(flux) vs mag fit; resid = inferred_mag - catalog mag.
 C morphology: target image axis ratio (second moments above
   border+5noise in a 21px box) vs witness median axis ratio.
Decision quantity: differential resid(faint) - resid(bracket), computed
by the analysis step from measure2.json + results.json.
"""
import json, os, warnings
warnings.filterwarnings("ignore")
import numpy as np
from astropy.io import fits
from astropy.table import Table
from astropy.wcs import WCS

HERE = os.path.dirname(os.path.abspath(__file__))

def apflux(data, x, y, border, r=5):
    h, w = data.shape
    xi, yi = int(round(x)), int(round(y))
    if xi < r+1 or yi < r+1 or xi >= w-r-1 or yi >= h-r-1:
        return None
    sub = data[yi-r:yi+r+1, xi-r:xi+r+1]
    yy, xx = np.mgrid[-r:r+1, -r:r+1]
    m = xx*xx + yy*yy <= r*r
    return float(np.nansum(sub[m]) - border*m.sum())

def axis_ratio(data, x, y, border, noise):
    xi, yi = int(round(x)), int(round(y))
    if xi < 11 or yi < 11 or xi >= data.shape[1]-11 or yi >= data.shape[0]-11:
        return None
    sub = data[yi-10:yi+11, xi-10:xi+11].astype(float) - (border + 5*noise)
    sub = np.clip(sub, 0, None)
    if sub.sum() <= 0:
        return None
    yy, xx = np.mgrid[0:21, 0:21]
    cx = (xx*sub).sum()/sub.sum(); cy = (yy*sub).sum()/sub.sum()
    sxx = ((xx-cx)**2*sub).sum()/sub.sum(); syy = ((yy-cy)**2*sub).sum()/sub.sum()
    sxy = ((xx-cx)*(yy-cy)*sub).sum()/sub.sum()
    tr = sxx+syy; det = sxx*syy - sxy*sxy
    disc = max(tr*tr/4 - det, 0.0)
    l1 = tr/2 + np.sqrt(disc); l2 = max(tr/2 - np.sqrt(disc), 1e-9)
    return float(np.sqrt(l1/l2))

def measure(path, stars):
    data = fits.getdata(path).astype(float)
    wcs = WCS(fits.getheader(path))
    h, w = data.shape
    border = float(np.nanmedian(np.concatenate(
        [data[:3, :].ravel(), data[-3:, :].ravel(), data[:, :3].ravel(), data[:, -3:].ravel()])))
    mad = float(np.nanmedian(np.abs(data-border)))
    noise = 1.4826*mad if mad > 0 else 1.0
    for s in stars:
        px, py = wcs.world_to_pixel_values(s["ra"], s["dec"])
        s["px"], s["py"] = float(px), float(py)
        s["in_frame"] = (15 <= s["px"] < w-15 and 15 <= s["py"] < h-15)
        s["flux"] = apflux(data, s["px"], s["py"], border) if s["in_frame"] else None
    def ndist(s):
        return min((np.hypot(s["px"]-o["px"], s["py"]-o["py"]) for o in stars if o is not s and o["in_frame"]), default=1e9)
    tgt = stars[0]
    out = {"target_flux": tgt["flux"]}
    wit = [s for s in stars[1:] if s["in_frame"] and s["flux"] and s["flux"] > 0
           and abs(s["stdmag"]-tgt["stdmag"]) <= 1.0 and ndist(s) > 15]
    out["n_witA"] = len(wit)
    if wit and tgt["flux"] and tgt["flux"] > 0:
        fw = np.array([s["flux"] for s in wit]); mw = np.array([s["stdmag"] for s in wit])
        out["residA"] = float(-2.5*np.log10(tgt["flux"]/np.median(fw)) - (tgt["stdmag"]-np.median(mw)))
        loo = []
        for i in range(len(wit)):
            o = [j for j in range(len(wit)) if j != i]
            if o:
                loo.append(-2.5*np.log10(fw[i]/np.median(fw[o])) - (mw[i]-np.median(mw[o])))
        out["looA_sd"] = float(np.std(loo)) if len(loo) > 2 else None
    fit = [s for s in stars[1:] if s["in_frame"] and s["flux"] and s["flux"] > 0
           and abs(s["stdmag"]-tgt["stdmag"]) <= 2.0 and ndist(s) > 15]
    out["n_fitB"] = len(fit)
    if len(fit) >= 5 and tgt["flux"] and tgt["flux"] > 0:
        x = np.array([s["stdmag"] for s in fit]); y = np.log10(np.array([s["flux"] for s in fit]))
        keep = np.ones(len(x), bool)
        for _ in range(3):
            A = np.polyfit(x[keep], y[keep], 1)
            r = y - np.polyval(A, x)
            sd = np.std(r[keep]) or 1e-6
            keep = np.abs(r-np.median(r[keep])) < 2.5*sd
        A = np.polyfit(x[keep], y[keep], 1)
        out["residB"] = float((np.log10(tgt["flux"])-A[1])/A[0] - tgt["stdmag"])
        out["fitB_rms_mag"] = float(np.std((y-np.polyval(A, x))[keep]/A[0]))
    tar = axis_ratio(data, tgt["px"], tgt["py"], border, noise)
    war = [axis_ratio(data, s["px"], s["py"], border, noise) for s in wit]
    war = [a for a in war if a]
    out["target_axis_ratio"] = tar
    out["witness_axis_ratio_median"] = float(np.median(war)) if war else None
    return out

def main():
    with open(os.path.join(HERE, "results.json")) as f:
        res = json.load(f)["results"]
    out_all = {}
    for stem, r in res.items():
        sessdir = os.path.join(HERE, "sessions", stem)
        rc = Table.read(os.path.join(sessdir, "refcat.ecsv"), format="ascii.ecsv")
        stars = [{"ref_text": str(rc[j]["ref_text"]), "ra": float(rc[j]["pos"].ra.deg),
                  "dec": float(rc[j]["pos"].dec.deg), "stdmag": float(rc[j]["stdmag"])}
                 for j in range(len(rc)) if float(rc[j]["stdmag"]) <= 16.5]
        rows = []
        for p in r["plates"]:
            if not p.get("cutout"):
                rows.append({"label": p["label"], "error": p.get("cutout_error") or "no cutout returned"})
                continue
            fp = os.path.join(sessdir, p["cutout"])
            m = measure(fp, [dict(s) for s in stars])
            m["label"] = p["label"]; m["file"] = os.path.basename(fp)
            m["platenum"] = p["platenum"]; m["year"] = p["year"]
            rows.append(m)
            print(stem, p["label"], {k: (round(v, 3) if isinstance(v, float) else v) for k, v in m.items() if k not in ("label", "file")}, flush=True)
        out_all[stem] = rows
    with open(os.path.join(HERE, "measure2.json"), "w") as f:
        json.dump(out_all, f, indent=2)

if __name__ == "__main__":
    main()
