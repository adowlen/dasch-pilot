#!/usr/bin/env python3
"""One-off evidence checks for the dra vanished candidate
APASS_J171544.5+620038 (vanished batch 3, local_id 33):
VSX retry, neighbor light curve (source-splitting check), and the
late-window cut autopsy. Writes dra_candidate_checks.json next to
this file. API-client fetches only (no session)."""
import json
import os
import sys
import urllib.parse
import urllib.request

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import run_field_screen as R  # noqa: E402
import run_vanished_screen as V  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
import astropy.units as u  # noqa: E402
from daschlab.apiclient import ApiClient  # noqa: E402
from daschlab.lightcurves import _query_lc  # noqa: E402

CAND = "APASS_J171544.5+620038"
RA, DEC = 258.935531, 62.010629
M_EARLY = 13.756738662719727


def vsx_cone(ra, dec, radius_arcsec=20):
    url = ("https://www.aavso.org/vsx/index.php?view=query.votable&"
           + urllib.parse.urlencode({
               "coords": f"{ra} {dec}", "ident": "", "format": "votable",
               "special": "all", "type": "all", "rad": radius_arcsec / 3600.0}))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", "replace")


def fetch(client, gsc, refnum):
    return _query_lc(client, "apass", gsc, refnum)


def era_stats(lc):
    t = np.asarray(lc["time"].decimalyear, dtype=float)
    mag = R.col_as_float(lc, "magcal_magdep")
    afl = R.col_as_int(lc, "aflags")
    det = np.isfinite(mag)
    d = np.where(det)[0]
    surv = d[(afl[d] & R.STANDARD_BAD) == 0]
    if len(surv):
        pos = lc["pos"][surv]
        mp = SkyCoord(np.nanmean(pos.ra.deg), np.nanmean(pos.dec.deg),
                      unit=u.deg)
        far = np.asarray(mp.separation(pos).arcsec > 15.0)
        surv = surv[~far]
    surv = surv[(afl[surv] & R.DEFECT) == 0]
    tt = t[surv]
    return {
        "n_rows": int(len(lc)), "n_det_raw": int(det.sum()),
        "n_det_good": int(len(surv)),
        "t_first": float(tt.min()) if len(tt) else None,
        "t_last": float(tt.max()) if len(tt) else None,
        "n_det_late_raw": int((det & (t >= V.LATE_MIN_YEAR)).sum()),
        "n_det_good_late": int((tt >= V.LATE_MIN_YEAR).sum()),
        "late_good_years": sorted(float(x) for x in tt[tt >= V.LATE_MIN_YEAR]),
    }


def main():
    census = json.load(open(os.path.join(
        PROJECT, "runs", "2026-12-22-dimming-batch3", "dra", "census.json")))
    srcs = census["sources"]
    cand = srcs[CAND]
    # nearest neighbor by position
    c0 = SkyCoord(RA, DEC, unit=u.deg)
    best = None
    for rt, s in srcs.items():
        if rt == CAND:
            continue
        sep = float(c0.separation(
            SkyCoord(s["ra_deg"], s["dec_deg"], unit=u.deg)).arcsec)
        if best is None or sep < best[1]:
            best = (rt, sep, s)
    out = {"candidate": CAND, "neighbor": {
        "ref_text": best[0], "sep_arcsec": best[1],
        "stdmag": best[2]["stdmag"], "color": best[2]["color"]}}
    client = ApiClient()
    lc = fetch(client, cand["gsc_bin_index"], cand["ref_number"])
    out["candidate_eras"] = era_stats(lc)

    # late-window cut autopsy (the Dec 21 src_251 lesson)
    t = np.asarray(lc["time"].decimalyear, dtype=float)
    mag = R.col_as_float(lc, "magcal_magdep")
    afl = R.col_as_int(lc, "aflags")
    det = np.isfinite(mag)
    late = t >= V.LATE_MIN_YEAR
    d = np.where(det)[0]
    s1 = d[(afl[d] & R.STANDARD_BAD) == 0]
    aut = {"raw_late_det": int((det & late).sum()),
           "late_after_standard": int(late[s1].sum())}
    if len(s1):
        pos = lc["pos"][s1]
        mp = SkyCoord(np.nanmean(pos.ra.deg), np.nanmean(pos.dec.deg),
                      unit=u.deg)
        far = np.asarray(mp.separation(pos).arcsec > 15.0)
        aut["late_removed_by_sep"] = int((far & late[s1]).sum())
        s2 = s1[~far]
    else:
        s2 = s1
    s3 = s2[(afl[s2] & R.DEFECT) == 0]
    aut["late_after_all_cuts"] = int(late[s3].sum())
    lm = mag[det & late]
    aut["raw_late_det_mag_median"] = float(np.median(lm)) if len(lm) else None
    aut["raw_late_det_years"] = sorted(
        float(x) for x in t[det & late])
    out["autopsy"] = aut

    nlc = fetch(client, best[2]["gsc_bin_index"], best[2]["ref_number"])
    out["neighbor_eras"] = era_stats(nlc)

    try:
        out["vsx_raw"] = vsx_cone(RA, DEC)[:2000]
    except Exception as e:  # noqa: BLE001
        out["vsx_error"] = repr(e)
    with open(os.path.join(HERE, "dra_candidate_checks.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2)[:3000])


if __name__ == "__main__":
    main()
