#!/usr/bin/env python3
"""Stage 5.2 Indus cluster pilot: plate-image inspection of ind_src_0028 ONLY.

Prep pack: runs/2026-12-26-v5-run/stage52_prep.md, rank 5 plan (4 cutouts):
  faint  1901.696  series b plate 28516  dossier resid +0.39
  faint  1905.527  series b plate 36406  dossier resid +0.71
  faint  1909.497  series b plate 40557  dossier resid +0.89 (shared w/ ind_src_0162)
  bracket 1902.376 series b plate 29777  catalog resid -0.00 (in-window normal)

Per cutout: WCS-registered aperture photometry of the target and every
refcat star in frame; per-plate zero point from the non-target stars;
target residual vs catalog; neighbor median residual + scatter (field
stability); target centroid offset and second-moment elongation vs the
neighbor population; a local defect scan around the target; PNG stamps
for visual inspection.

Usage: fetch_and_measure.py [extra_faint_or_bracket platenums...]
Run with the project venv. Counts every API operation.
"""
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
HERE = os.path.dirname(os.path.abspath(__file__))
SESS_DIR = os.path.join(HERE, "sessions", "ind_src_0028")
os.makedirs(SESS_DIR, exist_ok=True)

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import dasch_fetch  # noqa: E402
from daschlab import open_session  # noqa: E402
from astropy.io import fits  # noqa: E402
from astropy.wcs import WCS  # noqa: E402
from astropy.time import Time  # noqa: E402
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RA, DEC = 329.22517, -54.77870
REF_TEXT = "APASS_J215654.0-544643"
# platenum -> (label, dossier/catalog resid)
PLAN = {
    28516: ("faint", 0.39),
    36406: ("faint", 0.71),
    40557: ("faint", 0.89),
    29777: ("bracket", 0.00),
}
COUNTS = {"querycat": 0, "lightcurve": 0, "cutout": 0}


def aperture(data, x, y, r=5.0, r_in=8.0, r_out=13.0):
    """Aperture flux with annulus background; also centroid + moments."""
    h, w = data.shape
    x0, x1 = max(0, int(x - r_out - 1)), min(w, int(x + r_out + 2))
    y0, y1 = max(0, int(y - r_out - 1)), min(h, int(y + r_out + 2))
    yy, xx = np.mgrid[y0:y1, x0:x1]
    rr = np.hypot(xx - x, yy - y)
    sub = data[y0:y1, x0:x1]
    ann = sub[(rr >= r_in) & (rr <= r_out)]
    if ann.size < 20:
        return None
    bg = float(np.median(ann))
    ap = rr <= r
    flux = float(np.sum(sub[ap] - bg))
    npix = int(ap.sum())
    # centroid + second moments on background-subtracted aperture (clip neg)
    wgt = np.clip(sub[ap] - bg, 0, None)
    if wgt.sum() <= 0:
        return {"flux": flux, "bg": bg, "npix": npix, "centroid": None}
    xs, ys = xx[ap], yy[ap]
    cx = float(np.sum(wgt * xs) / wgt.sum())
    cy = float(np.sum(wgt * ys) / wgt.sum())
    mxx = float(np.sum(wgt * (xs - cx) ** 2) / wgt.sum())
    myy = float(np.sum(wgt * (ys - cy) ** 2) / wgt.sum())
    mxy = float(np.sum(wgt * (xs - cx) * (ys - cy)) / wgt.sum())
    tr = mxx + myy
    det = np.sqrt(max(0.0, ((mxx - myy) / 2) ** 2 + mxy ** 2))
    elong = float((tr / 2 + det) / max(1e-9, (tr / 2 - det))) if tr > 0 else None
    return {"flux": flux, "bg": bg, "npix": npix,
            "centroid": [cx, cy], "elong": elong,
            "fwhm_like": float(2.355 * np.sqrt(tr / 2)) if tr > 0 else None}


def defect_scan(data, x, y):
    """Look for plate defects near (not on) the target: extreme pixels and
    quadrant asymmetry in a 41x41 box excluding the central r<=6 disk."""
    h, w = data.shape
    x0, x1 = max(0, int(x - 20)), min(w, int(x + 21))
    y0, y1 = max(0, int(y - 20)), min(h, int(y + 21))
    sub = data[y0:y1, x0:x1].astype(float)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    rr = np.hypot(xx - x, yy - y)
    ring = sub[(rr > 6) & (rr <= 20)]
    med = float(np.median(ring))
    mad = float(np.median(np.abs(ring - med))) * 1.4826
    out = {"ring_median": med, "ring_mad": mad}
    if mad > 0:
        hi = ring[ring > med + 8 * mad]
        lo = ring[ring < med - 8 * mad]
        out["n_pix_gt_med+8mad"] = int(hi.size)
        out["n_pix_lt_med-8mad"] = int(lo.size)
        out["frac_extreme"] = float((hi.size + lo.size) / ring.size)
    # quadrant medians of the ring (a scratch/defect crossing one side
    # shows up as one quadrant far from the others)
    quads = {}
    for name, m in [("NE", (xx > x) & (yy > y)), ("NW", (xx <= x) & (yy > y)),
                    ("SE", (xx > x) & (yy <= y)), ("SW", (xx <= x) & (yy <= y))]:
        q = sub[m & (rr > 6) & (rr <= 20)]
        quads[name] = float(np.median(q)) if q.size else None
    out["quadrant_medians"] = quads
    vals = [v for v in quads.values() if v is not None]
    if vals and mad > 0:
        out["quad_spread_in_mad"] = float((max(vals) - min(vals)) / mad)
    return out


def analyze(path, stars, label):
    with fits.open(path) as hdul:
        hdu = next(h for h in hdul if h.data is not None)
        data = hdu.data.astype(float)
        wcs = WCS(hdu.header)
    rows = []
    for s in stars:
        px = wcs.all_world2pix(s["ra"], s["dec"], 0)
        x, y = float(px[0]), float(px[1])
        if not (15 < x < data.shape[1] - 15 and 15 < y < data.shape[0] - 15):
            continue
        ap = aperture(data, x, y)
        if ap is None or not np.isfinite(ap["flux"]) or ap["flux"] <= 0:
            continue
        rows.append({**s, "x": x, "y": y, "flux": ap["flux"],
                     "inst_mag": -2.5 * np.log10(ap["flux"]),
                     "centroid": ap.get("centroid"), "elong": ap.get("elong"),
                     "fwhm_like": ap.get("fwhm_like")})
    rows = [r for r in rows if np.isfinite(r["stdmag"])]
    tgt = [r for r in rows if r["is_target"]]
    oth = [r for r in rows if not r["is_target"]]
    if not tgt or len(oth) < 5:
        return {"error": f"target or neighbors missing: tgt={len(tgt)} oth={len(oth)}"}
    tgt = tgt[0]
    resid = np.array([r["inst_mag"] - r["stdmag"] for r in oth])
    med = float(np.median(resid))
    mad = float(np.median(np.abs(resid - med)) * 1.4826)
    keep = np.abs(resid - med) <= max(3 * mad, 0.15)
    oth_k = [r for r, k in zip(oth, keep) if k]
    zp = float(np.median([r["inst_mag"] - r["stdmag"] for r in oth_k]))
    nres = np.array([r["inst_mag"] - zp - r["stdmag"] for r in oth_k])
    # color-matched neighbors (|color diff| <= 0.25 where color known)
    cm = [r for r in oth_k if r.get("color") is not None
          and tgt.get("color") is not None
          and abs(r["color"] - tgt["color"]) <= 0.25]
    cm_res = (np.array([r["inst_mag"] - zp - r["stdmag"] for r in cm])
              if len(cm) >= 3 else np.array([]))
    elongs = np.array([r["elong"] for r in oth_k if r["elong"]])
    coff = None
    if tgt["centroid"]:
        coff = float(np.hypot(tgt["centroid"][0] - tgt["x"],
                              tgt["centroid"][1] - tgt["y"]))
    defect = defect_scan(data, tgt["x"], tgt["y"])
    # stamp PNG (91x91 px around target, target marked)
    half = 45
    x0, y0 = int(round(tgt["x"])), int(round(tgt["y"]))
    stamp = data[max(0, y0 - half):y0 + half + 1, max(0, x0 - half):x0 + half + 1]
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.imshow(data, cmap="gray_r", origin="lower",
              vmin=np.percentile(stamp, 3), vmax=np.percentile(stamp, 99.5))
    ax.plot([tgt["x"] - 13, tgt["x"] - 5], [tgt["y"], tgt["y"]], "r", lw=1.4)
    ax.plot([tgt["x"], tgt["x"]], [tgt["y"] + 5, tgt["y"] + 13], "r", lw=1.4)
    for r in oth:
        ax.plot(r["x"], r["y"], "o", mfc="none", mec="#1f77b4", ms=10)
    ax.set_xlim(x0 - half, x0 + half)
    ax.set_ylim(y0 - half, y0 + half)
    ax.set_title(label)
    ax.axis("off")
    png = os.path.join(HERE, f"stamp_{label}.png")
    fig.tight_layout()
    fig.savefig(png, dpi=95)
    plt.close(fig)
    # Magnitude-matched zero point: plate emulsion response is nonlinear,
    # so the primary target residual uses only neighbors within 0.75 mag
    # of the target; a robust linear inst-vs-catalog fit is the cross-check.
    mm = [r for r in oth_k if abs(r["stdmag"] - tgt["stdmag"]) <= 0.75]
    if len(mm) >= 5:
        zp_mm = float(np.median([r["inst_mag"] - r["stdmag"] for r in mm]))
        mm_res = np.array([r["inst_mag"] - zp_mm - r["stdmag"] for r in mm])
        mm_out = {"n_mag_matched": len(mm), "zp_mag_matched": zp_mm,
                  "target_resid_magmatched": float(
                      tgt["inst_mag"] - zp_mm - tgt["stdmag"]),
                  "mag_matched_resid_mad": float(
                      np.median(np.abs(mm_res - np.median(mm_res))) * 1.4826)}
    else:
        mm_out = {"n_mag_matched": len(mm), "zp_mag_matched": None,
                  "target_resid_magmatched": None,
                  "mag_matched_resid_mad": None}
    xs = np.array([r["stdmag"] for r in oth_k])
    ys = np.array([r["inst_mag"] for r in oth_k])
    coef = np.polyfit(xs, ys, 1)
    for _ in range(2):
        pred = np.polyval(coef, xs)
        rr = ys - pred
        s = np.median(np.abs(rr - np.median(rr))) * 1.4826
        m = np.abs(rr - np.median(rr)) <= max(3 * (s or 0.3), 0.3)
        if m.sum() >= 5:
            coef = np.polyfit(xs[m], ys[m], 1)
    fit_out = {"fit_slope": float(coef[0]),
               "target_resid_fit": float(
                   tgt["inst_mag"] - np.polyval(coef, tgt["stdmag"]))}
    return {
        **mm_out, **fit_out,
        "target_resid_mag": float(tgt["inst_mag"] - zp - tgt["stdmag"]),
        "target_inst_mag": float(tgt["inst_mag"]),
        "zero_point": zp,
        "n_neighbors_used": len(oth_k),
        "neighbor_resid_median": float(np.median(nres)),
        "neighbor_resid_mad": float(np.median(np.abs(nres - np.median(nres))) * 1.4826),
        "n_color_matched": int(cm_res.size),
        "color_matched_resid_median": (float(np.median(cm_res)) if cm_res.size else None),
        "target_centroid_offset_px": coff,
        "target_elong": tgt["elong"],
        "neighbor_elong_median": (float(np.median(elongs)) if elongs.size else None),
        "target_fwhm_like": tgt["fwhm_like"],
        "defect_scan": defect,
        "stamp": os.path.basename(png),
        "neighbors": [{"ref_text": r["ref_text"], "stdmag": r["stdmag"],
                       "resid": float(r["inst_mag"] - zp - r["stdmag"])}
                      for r in oth_k],
    }


def main():
    if not dasch_fetch.ensure_api_key():
        print("NO API KEY")
        return 1
    try:
        sess = open_session(SESS_DIR, interactive=False)
    except TypeError:
        sess = open_session(SESS_DIR)
    sess.select_target(ra_deg=RA, dec_deg=DEC)
    sess.select_refcat("apass")
    COUNTS["querycat"] += 2
    rc = sess.refcat()
    tgt_row = None
    for j in range(len(rc)):
        if str(rc[j]["ref_text"]) == REF_TEXT:
            tgt_row = rc[j]
            break
    if tgt_row is None:
        print("target not in refcat; first rows:",
              [str(rc[j]["ref_text"]) for j in range(min(5, len(rc)))])
        return 1
    stars = []
    for j in range(len(rc)):
        if float(rc[j]["stdmag"]) > 15.5:
            continue
        stars.append({"ref_text": str(rc[j]["ref_text"]),
                      "ra": float(rc[j]["pos"].ra.deg),
                      "dec": float(rc[j]["pos"].dec.deg),
                      "stdmag": float(rc[j]["stdmag"]),
                      "color": (float(rc[j]["color"])
                                if np.isfinite(rc[j]["color"]) else None),
                      "is_target": str(rc[j]["ref_text"]) == REF_TEXT})
    lc = sess.lightcurve(int(tgt_row["local_id"]))
    COUNTS["lightcurve"] += 1
    t = Time(np.asarray(lc["time"].jd, dtype=float), format="jd").decimalyear
    ser = np.asarray([str(s) for s in lc["series"]])
    plate = np.asarray(lc["platenum"], dtype=int)
    expid = np.asarray(lc["exp_local_id"], dtype=int)
    mag = np.asarray(lc["magcal_magdep"], dtype=float)
    lim = np.asarray(lc["limiting_mag_local"], dtype=float)
    results = {"target": REF_TEXT, "ra": RA, "dec": DEC,
               "catalog_stdmag": float(tgt_row["stdmag"]),
               "catalog_color": float(tgt_row["color"]), "plates": []}
    for pn, (label, exp_resid) in PLAN.items():
        idx = np.where((ser == "b") & (plate == pn))[0]
        if len(idx) == 0:
            results["plates"].append({"platenum": pn, "label": label,
                                      "error": "plate not in lightcurve"})
            continue
        i = int(idx[0])
        e = {"platenum": pn, "label": label, "series": "b",
             "year": float(t[i]), "lc_mag": float(mag[i]),
             "limiting_mag_local": float(lim[i]),
             "expected_resid": exp_resid,
             "exp_local_id": int(expid[i])}
        try:
            rel = sess.cutout(int(expid[i]))
            COUNTS["cutout"] += 1
            e["cutout"] = rel
            e["analysis"] = analyze(str(sess.path(rel)), stars,
                                    f"b{pn}_{label}_{t[i]:.3f}")
        except Exception as ex:  # noqa: BLE001
            e["cutout_error"] = repr(ex)
        results["plates"].append(e)
        a = e.get("analysis") or {}
        print(f"b{pn} {label} {t[i]:.3f} lc={mag[i]:.2f} "
              f"target_resid={a.get('target_resid_mag')} "
              f"neigh_med={a.get('neighbor_resid_median')} "
              f"neigh_mad={a.get('neighbor_resid_mad')} "
              f"err={e.get('cutout_error') or a.get('error')}")
    results["api_counts"] = COUNTS
    with open(os.path.join(HERE, "results_ind_src_0028.json"), "w") as f:
        json.dump(results, f, indent=1)
    print("counts:", COUNTS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
