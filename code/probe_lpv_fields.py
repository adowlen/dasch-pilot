#!/usr/bin/env python3
"""Probe candidate rich plane fields for the LPV census slice.

Opens a daschlab session at each candidate center (Galactic plane,
away from the M44 commissioning field), pulls the APASS refcat extract,
and reports extract size, exposure count, and the LPV-eligibility
count (stdmag 9.5-15.5 and APASS color >= 0.9, the red-giant band).
Sessions are cached under runs/2026-12-21-lpv-slice/sessions/<name>/
so the screen step reuses them.

Usage: probe_lpv_fields.py [name ...]   (default: all fields)
"""
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-lpv-slice")
SESS_ROOT = os.path.join(RUN_DIR, "sessions")
os.makedirs(SESS_ROOT, exist_ok=True)

import numpy as np  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
import astropy.units as u  # noqa: E402

from daschlab import open_session  # noqa: E402

FIELDS = {
    "cyg": (305.0, 40.0),    # Cygnus, b ~ +2.6
    "cas": (20.0, 59.0),     # Cassiopeia, b ~ -3.6
    "per": (56.0, 49.0),     # Perseus, b ~ -7.9
    "aql": (287.5, 6.0),     # Aquila, b ~ -3.4
    "sct": (281.0, -8.0),    # Scutum, b ~ -2.4
    "vul": (297.5, 24.5),    # Vulpecula, b ~ -3.8
    "cep": (330.0, 58.0),    # Cepheus, b ~ +2.9 (added 2026-12-22, Program B probe)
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
    sm = np.asarray(rc["stdmag"], dtype=float)
    col = np.asarray(rc["color"], dtype=float)
    okc = np.isfinite(col) & (np.abs(col) < 10.0)
    elig = (sm >= 9.5) & (sm <= 15.5) & okc & (col >= 0.9)
    out["n_eligible_red"] = int(elig.sum())
    out["n_magband"] = int(((sm >= 9.5) & (sm <= 15.5)).sum())
    out["n_red_any_mag"] = int((okc & (col >= 0.9)).sum())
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
