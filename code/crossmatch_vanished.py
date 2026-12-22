#!/usr/bin/env python3
"""Modern-catalog cross-match for vanished/faded screen candidates.

For every candidate in runs/2026-12-21-vanished-screen/stats.jsonl
(status candidate_vanished, candidate_vanished_bright_end, or
candidate_faded):

  - Gaia DR3 cone search (10 arcsec) via the ESAC TAP sync service
    (plain HTTPS; astroquery's Vizier/SIMBAD endpoints 404 from this
    environment, and the ESAC sync endpoint intermittently 503s, so
    queries retry with backoff). Records source_id, separation,
    phot_g_mean_mag, proper motions, and BP/RP where available.
  - VSX check via the AAVSO VSX query endpoint (best effort; the
    outcome, success or failure, is recorded verbatim).
  - Kill rules (applied mechanically, recorded per candidate):
      * APASS stdmag (modern, ~2010s, from the refcat itself) within
        1.0 mag of the early DASCH brightness -> the star is at its
        early brightness today: KILLED (plate-era absence is an
        artifact of the plate data, not of the star).
      * Gaia counterpart within 5 arcsec with G <= M_early + 1.0
        (G runs brighter than B for most stars, so this threshold is
        conservative against killing) -> KILLED.
      * Gaia counterpart with G >= M_early + 1.5 and APASS stdmag
        >= M_early + 1.0 -> consistent with a star that faded before
        the modern era: SURVIVES cross-match.
      * No Gaia counterpart within 10 arcsec -> SURVIVES cross-match
        (strongest class), pending cutouts.
      * Anything else -> UNRESOLVED, adjudicated in the dossier.

Output: runs/2026-12-21-vanished-screen/crossmatch.json
"""

import json
import os
import time
import urllib.parse
import urllib.request

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.environ.get(
    "DASCH_VANISHED_RUN_DIR",
    os.path.join(PROJECT, "runs", "2026-12-21-vanished-screen"))
STATS = os.path.join(RUN_DIR, "stats.jsonl")
OUT = os.path.join(RUN_DIR, "crossmatch.json")
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
CAND_STATUSES = {"candidate_vanished", "candidate_vanished_bright_end",
                 "candidate_faded"}


def tap_query(adql, tries=4):
    url = TAP + "?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
         "QUERY": adql})
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "dasch-pilot/1.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read().decode()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(10 * (i + 1))
    raise RuntimeError(f"TAP failed after {tries} tries: {last!r}")


def gaia_cone(ra, dec, radius_arcsec=10.0):
    r_deg = radius_arcsec / 3600.0
    adql = (
        "SELECT source_id, ra, dec, phot_g_mean_mag, phot_bp_mean_mag, "
        "phot_rp_mean_mag, pmra, pmdec, "
        f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra}, {dec})) "
        "AS sep_deg FROM gaiadr3.gaia_source "
        f"WHERE CONTAINS(POINT('ICRS', ra, dec), "
        f"CIRCLE('ICRS', {ra}, {dec}, {r_deg})) = 1 "
        "ORDER BY sep_deg ASC"
    )
    csv_text = tap_query(adql)
    rows = []
    lines = [ln for ln in csv_text.strip().splitlines() if ln]
    if len(lines) > 1:
        hdr = lines[0].split(",")
        for ln in lines[1:]:
            vals = ln.split(",")
            d = dict(zip(hdr, vals))
            for k in ("ra", "dec", "phot_g_mean_mag", "phot_bp_mean_mag",
                      "phot_rp_mean_mag", "pmra", "pmdec"):
                try:
                    d[k] = float(d[k])
                except Exception:
                    d[k] = None
            d["sep_arcsec"] = float(d["sep_deg"]) * 3600.0
            rows.append(d)
    return rows


def vsx_check(ra, dec):
    """Best-effort VSX cone query; returns a status string."""
    url = ("https://www.aavso.org/vsx/index.php?view=query.votable"
           f"&coords={ra}+{dec}&radius=0.01&format=d")
    try:
        req = urllib.request.Request(
            url, headers={"User-Agent": "dasch-pilot/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            text = r.read().decode(errors="replace")
        n = text.count("<TR>") + text.count("<tr")
        return {"ok": True, "bytes": len(text),
                "table_rows_approx": n,
                "snippet": text[:300]}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "error": repr(e)}


def adjudicate(rec, gaia_rows):
    m_early = rec["m_early"]
    stdmag = rec["stdmag"]
    out = {"m_early": m_early, "apass_stdmag": stdmag,
           "apass_minus_early": round(stdmag - m_early, 3)}
    near = [g for g in gaia_rows if g["sep_arcsec"] <= 5.0]
    out["gaia_within_5arcsec"] = len(near)
    out["gaia_within_10arcsec"] = len(gaia_rows)
    nearest = gaia_rows[0] if gaia_rows else None
    out["gaia_nearest"] = nearest
    if stdmag <= m_early + 1.0:
        out["crossmatch_verdict"] = "KILLED"
        out["reason"] = ("APASS stdmag is within 1.0 mag of the early "
                         "DASCH brightness: the star is at its early "
                         "brightness in a modern catalog, so the "
                         "plate-era absence is a plate-data artifact.")
        return out
    if near and near[0]["phot_g_mean_mag"] is not None \
            and near[0]["phot_g_mean_mag"] <= m_early + 1.0:
        out["crossmatch_verdict"] = "KILLED"
        out["reason"] = ("Gaia DR3 counterpart within 5 arcsec at "
                         "G <= M_early + 1.0: present today at "
                         "constant brightness.")
        return out
    if near and near[0]["phot_g_mean_mag"] is not None \
            and near[0]["phot_g_mean_mag"] >= m_early + 1.5:
        out["crossmatch_verdict"] = "SURVIVES"
        out["reason"] = ("Gaia counterpart is >= 1.5 mag fainter than "
                         "the early DASCH brightness and APASS agrees "
                         "the modern star is faint: consistent with "
                         "real fading before the modern era.")
        return out
    if not gaia_rows:
        out["crossmatch_verdict"] = "SURVIVES"
        out["reason"] = ("No Gaia DR3 counterpart within 10 arcsec "
                         "despite an APASS refcat entry: strongest "
                         "survivor class, pending cutouts.")
        return out
    out["crossmatch_verdict"] = "UNRESOLVED"
    out["reason"] = ("Gaia/APASS evidence does not meet any mechanical "
                     "rule; adjudicate in the dossier.")
    return out


def main():
    recs = []
    with open(STATS) as f:
        for line in f:
            line = line.strip()
            if line:
                d = json.loads(line)
                if d.get("status") in CAND_STATUSES:
                    recs.append(d)
    print(f"candidates to cross-match: {len(recs)}")
    results = []
    for rec in recs:
        entry = {"local_id": rec["local_id"], "ref_text": rec["ref_text"],
                 "status": rec["status"]}
        try:
            rows = gaia_cone(rec["ra_deg"], rec["dec_deg"])
            entry["gaia_rows"] = rows
            entry.update(adjudicate(rec, rows))
        except Exception as e:  # noqa: BLE001
            entry["gaia_error"] = repr(e)
            entry["crossmatch_verdict"] = "ERROR"
        entry["vsx"] = vsx_check(rec["ra_deg"], rec["dec_deg"])
        results.append(entry)
        print(f"  id {rec['local_id']}: {entry.get('crossmatch_verdict')}"
              f" - {entry.get('reason', entry.get('gaia_error', ''))[:110]}")
    with open(OUT, "w") as f:
        json.dump(results, f, indent=2)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
