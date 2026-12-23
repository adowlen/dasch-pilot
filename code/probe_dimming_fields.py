#!/usr/bin/env python3
"""Probe candidate off-plane fields for the dimming-search slice.

Opens a daschlab session at each candidate center (|b| > 20 deg by
construction), pulls the APASS refcat extract, and reports extract size
and the count of sources in the B ~10-14 eligibility band. Sessions are
cached under runs/2026-12-21-dimming-slice/sessions/<name>/ so the full
fetch step reuses them.

Usage: probe_dimming_fields.py [name ...]   (default: all new fields)
"""
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-dimming-slice")
SESS_ROOT = os.path.join(RUN_DIR, "sessions")
os.makedirs(SESS_ROOT, exist_ok=True)

import numpy as np  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
import astropy.units as u  # noqa: E402

from daschlab import open_session  # noqa: E402

FIELDS = {
    "virgo": (187.0, 12.3),
    "coma": (194.9, 28.0),
    "leo": (152.5, 11.9),
    "sgp": (13.4, -27.6),
    "uma": (165.0, 55.5),
    # batch 5 candidates (2026-12-22 high-gear): b = -29.8, -69.1,
    # +26.2, +42.4, -32.5, -27.0 deg; all >= 6.8 deg from any screened
    # field center (fields span ~1.4 deg)
    "tri": (25.0, 32.0),
    "phe": (15.0, -48.0),
    "cnc": (125.0, 15.0),
    "crt": (170.0, -15.0),
    "cap": (310.0, -20.0),
    "lep": (82.0, -20.0),
}


def probe(name, ra, dec):
    c = SkyCoord(ra, dec, unit=u.deg)
    gal = c.galactic
    out = {"field": name, "ra_deg": ra, "dec_deg": dec,
           "gal_lat_deg": round(float(gal.b.deg), 1),
           "gal_lon_deg": round(float(gal.l.deg), 1)}
    sess_dir = os.path.join(SESS_ROOT, name)
    os.makedirs(sess_dir, exist_ok=True)
    try:
        sess = open_session(sess_dir, interactive=False)
    except TypeError:
        sess = open_session(sess_dir)
    sess.select_target(ra_deg=ra, dec_deg=dec)
    sess.select_refcat("apass")
    rc = sess.refcat()
    out["refcat_sources"] = int(len(rc))
    try:
        sm = np.asarray(rc["stdmag"], dtype=float)
        ok = np.isfinite(sm)
        out["stdmag_min"] = float(sm[ok].min()) if ok.any() else None
        out["stdmag_max"] = float(sm[ok].max()) if ok.any() else None
        out["n_b10_14"] = int(((sm >= 10.0) & (sm <= 14.0)).sum())
        out["n_b10_15"] = int(((sm >= 10.0) & (sm <= 15.0)).sum())
    except Exception as e:  # noqa: BLE001
        out["stdmag_error"] = repr(e)
    try:
        exp = sess.exposures()
        out["n_exposures"] = int(len(exp))
    except Exception as e:  # noqa: BLE001
        out["exposures_error"] = repr(e)
    return out


def main():
    names = sys.argv[1:] or list(FIELDS)
    results = []
    for name in names:
        ra, dec = FIELDS[name]
        try:
            r = probe(name, ra, dec)
        except Exception as e:  # noqa: BLE001
            r = {"field": name, "error": repr(e)}
        print(json.dumps(r), flush=True)
        results.append(r)
    with open(os.path.join(RUN_DIR, "field_probe.json"), "w") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    main()
