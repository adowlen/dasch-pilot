#!/usr/bin/env python3
"""Offline reanalysis of the Stage 5.2 top-5 cutouts (no new requests).

Two things:
1. Plate-selection audit: for each planned night, list every lightcurve
   row in the best series that night (platenum, mag, limiting mag) from
   the cached session lightcurve, and check the fetched plate is the
   deepest plate with a sane magnitude that night.
2. Witness-differential image photometry: for each saved cutout, the
   target's flux is compared only with isolated in-frame neighbours of
   similar catalog magnitude (+-0.7 mag), which cancels plate
   nonlinearity/saturation to first order:
     resid = -2.5*log10(F_tgt / median F_wit)
             - (stdmag_tgt - median stdmag_wit)
   resid > 0 means the target is fainter on this plate than neighbours
   of its own brightness say it should be. The decision quantity is
   resid(faint plates) - resid(bracket plates) for the same star.
Also reports target peak_sig vs witness peak_sig, and the scatter of
witness-vs-witness residuals (leave-one-out) as the plate noise floor.
"""
import json, os, warnings
warnings.filterwarnings("ignore")
import numpy as np
from astropy.io import fits
from astropy.table import Table
from astropy.wcs import WCS

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "results.json")) as f:
    RESULTS = json.load(f)["results"]

def aperture_flux(data, x, y, border, r=5):
    h, w = data.shape
    xi, yi = int(round(x)), int(round(y))
    if xi < r+1 or yi < r+1 or xi >= w-r-1 or yi >= h-r-1:
        return None
    sub = data[yi-r:yi+r+1, xi-r:xi+r+1]
    yy, xx = np.mgrid[-r:r+1, -r:r+1]
    m = xx*xx + yy*yy <= r*r
    return float(np.nansum(sub[m]) - border*m.sum())

def measure(path, stars):
    data = fits.getdata(path).astype(float)
    wcs = WCS(fits.getheader(path))
    h, w = data.shape
    border = float(np.nanmedian(np.concatenate(
        [data[:3,:].ravel(), data[-3:,:].ravel(), data[:,:3].ravel(), data[:,-3:].ravel()])))
    mad = float(np.nanmedian(np.abs(data-border)))
    noise = 1.4826*mad if mad > 0 else 1.0
    for s in stars:
        px, py = wcs.world_to_pixel_values(s["ra"], s["dec"])
        s["px"], s["py"] = float(px), float(py)
        s["in_frame"] = (15 <= s["px"] < w-15 and 15 <= s["py"] < h-15)
        s["flux"] = aperture_flux(data, s["px"], s["py"], border) if s["in_frame"] else None
        xi, yi = int(round(s["px"])), int(round(s["py"]))
        s["peak_sig"] = float((np.nanmax(data[max(0,yi-6):yi+7, max(0,xi-6):xi+7])-border)/noise) if s["in_frame"] else None
    def ndist(s):
        return min((np.hypot(s["px"]-o["px"], s["py"]-o["py"]) for o in stars if o is not s and o["in_frame"]), default=1e9)
    tgt = stars[0]
    wit = [s for s in stars[1:] if s["in_frame"] and s["flux"] and s["flux"] > 0
           and abs(s["stdmag"]-tgt["stdmag"]) <= 0.7 and ndist(s) > 25]
    out = {"n_witnesses": len(wit), "target_flux": tgt["flux"], "target_peak_sig": tgt["peak_sig"]}
    if wit and tgt["flux"] and tgt["flux"] > 0:
        fw = np.array([s["flux"] for s in wit]); mw = np.array([s["stdmag"] for s in wit])
        out["resid_mag"] = float(-2.5*np.log10(tgt["flux"]/np.median(fw)) - (tgt["stdmag"]-np.median(mw)))
        out["witness_peak_sig_median"] = float(np.median([s["peak_sig"] for s in wit]))
        # leave-one-out witness scatter (noise floor, in mag)
        loo = []
        for i, s in enumerate(wit):
            o = [j for j in range(len(wit)) if j != i]
            if o:
                loo.append(-2.5*np.log10(fw[i]/np.median(fw[o])) - (mw[i]-np.median(mw[o])))
        out["witness_loo_scatter_mag"] = float(np.std(loo)) if len(loo) > 2 else None
        out["witness_loo_median_mag"] = float(np.median(loo)) if loo else None
    elif tgt["flux"] is not None and tgt["flux"] <= 0:
        out["resid_mag"] = None; out["target_flux_nonpositive"] = True
    return out

def main():
    audit = {}
    for stem, r in RESULTS.items():
        sessdir = os.path.join(HERE, "sessions", stem)
        rc = Table.read(os.path.join(sessdir, "refcat.ecsv"), format="ascii.ecsv")
        stars = [{"ref_text": str(rc[j]["ref_text"]), "ra": float(rc[j]["pos"].ra.deg),
                  "dec": float(rc[j]["pos"].dec.deg), "stdmag": float(rc[j]["stdmag"])}
                 for j in range(len(rc)) if float(rc[j]["stdmag"]) <= 16.5]
        lcpath = os.path.join(sessdir, "lightcurves", r["ref_text"] + ".ecsv")
        lc = Table.read(lcpath, format="ascii.ecsv")
        t = np.asarray(lc["time"].decimalyear, dtype=float)
        mag = np.asarray(lc["magcal_magdep"].astype(float)) if hasattr(lc["magcal_magdep"], "astype") else np.array([float(x) if x is not None else np.nan for x in lc["magcal_magdep"]])
        lim = np.array([float(x) if x is not None else np.nan for x in lc["limiting_mag_local"]])
        ser = np.array([str(x).lower() for x in lc["series"]])
        platenum = np.array([int(x) for x in lc["platenum"]])
        rows = []
        for p in r["plates"]:
            e = dict(p)
            if p.get("cutout"):
                fpath = os.path.join(sessdir, p["cutout"])
                e["witness"] = measure(fpath, [dict(s) for s in stars])
            # audit: all rows same series within 0.004 yr
            idx = np.where((ser == p.get("series")) & (np.abs(t - p.get("year", 9e9)) < 0.004))[0] if p.get("year") else []
            e["night_rows"] = [{"platenum": int(platenum[i]), "mag": (float(mag[i]) if np.isfinite(mag[i]) else None),
                                "lim": (float(lim[i]) if np.isfinite(lim[i]) else None)} for i in idx]
            sane = [x for x in e["night_rows"] if x["mag"] is not None and 5 < x["mag"] < 20 and x["lim"] is not None]
            e["deepest_sane_platenum"] = max(sane, key=lambda x: x["lim"])["platenum"] if sane else None
            e["fetched_is_deepest_sane"] = (e["deepest_sane_platenum"] == p.get("platenum"))
            rows.append(e)
            w = e.get("witness") or {}
            print(f"{stem} {p['label']} plate {p.get('platenum')} resid {w.get('resid_mag')} "
                  f"nwit {w.get('n_witnesses')} loo_sd {w.get('witness_loo_scatter_mag')} "
                  f"tgt_peak {w.get('target_peak_sig')} wit_peak {w.get('witness_peak_sig_median')} "
                  f"deepest_sane {e['deepest_sane_platenum']} ok {e['fetched_is_deepest_sane']}", flush=True)
        audit[stem] = rows
    with open(os.path.join(HERE, "reanalysis.json"), "w") as f:
        json.dump(audit, f, indent=2)

if __name__ == "__main__":
    main()
