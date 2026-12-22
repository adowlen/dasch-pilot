#!/usr/bin/env python3
"""LPV periodicity pass over the LPV slice's screened fields.

For every variable candidate (>= 60 surviving detections and any of:
route A excess scatter >= 1.8x the per-field noise model with
chi-square >= 3 on >= 30 error-bearing points; route B Stetson
J >= 1.0 with chi-square >= 3 when available; route C excess >= 1.5x
with Stetson J >= 0.5, chi-square >= 3, >= 30 error-bearing points -
the Stetson routes were added after the per/vul preliminary passes
showed the excess-only gate suppresses genuine LPVs in variable-rich
plane fields, and that sparse rms coverage (vul) breaks a blanket
n_err requirement), run
Lomb-Scargle over periods 80-2000 d on the surviving detections, then
an era-split period comparison (split at the light curve's median
epoch; each era needs >= 40 points over >= 12 yr) to catch secular
period changers.

Period uncertainty per fit: half-width at half-maximum of the
periodogram peak in frequency, converted to days. Changer rule:
|P1 - P2| > 3 * combined sigma AND |P1 - P2| / P_mean > 2%, AND both
eras must independently detect their period (FAP < 0.05 each) - a
comparison against an era with no detected period is meaningless
(first-pass lesson, per field source 350).

Alias guard: best periods within 2% of 365.25 d, or 1% of 182.63 /
121.75 d, are flagged alias-suspect (seasonal sampling), not silently
trusted.

Cross-match: VSX cone search via the verified route
https://vsx.aavso.org/index.php?view=query.votable&coords=RA,DEC
(the route that returned R Leo, type M, P=312.2 d, in testing on
2026-12-21; returned coordinates are post-filtered to <= 20 arcsec
by computed separation). Gaia TAP (ESA and AIP mirror) returned 503
from this environment on 2026-12-21 and CDS/Vizier/SIMBAD 404, so VSX
is the only catalog route; novelty statements rest on VSX alone and
are labeled as such.

Classification:
- known_lpv_recovered: VSX entry whose type is an LPV type
  (M, SRA, SRB, SRC, SRD, SR, L, LB, LC, or contains them) within 20".
- period_changer: era-split rule fires (regardless of catalog status;
  catalog period disagreement > 5% is recorded as supporting evidence).
- candidate_new_lpv: significant period (FAP < 0.01), folded amplitude
  >= 0.5 mag, no VSX entry within 20".
- known_other_variable / unclassified otherwise.

Outputs: runs/2026-12-21-lpv-slice/lpv_summary.json and a printed
funnel per field. Survivor arrays are read from
runs/2026-12-21-lpv-slice/candidates/.
"""

import json
import os
import sys
import time
import urllib.request
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-lpv-slice")
CAND_DIR = os.path.join(RUN_DIR, "candidates")

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
import astropy.units as u  # noqa: E402
from astropy.timeseries import LombScargle  # noqa: E402
import analyze_screen as A  # noqa: E402  (noise model helpers)

MIN_DET = 60
EXCESS_MIN = 1.8
CHI2_MIN = 3.0
P_MIN_D, P_MAX_D = 80.0, 2000.0
FAP_MAX = 0.01
AMP_MIN = 0.5
LPV_TYPES = {"M", "SRA", "SRB", "SRC", "SRD", "SR", "L", "LB", "LC"}
UA = {"User-Agent": "dasch-pilot research (public read)"}
VSX_CACHE = os.path.join(RUN_DIR, "vsx_cache")
os.makedirs(VSX_CACHE, exist_ok=True)


def ls_fit(t_d, m, dy):
    """Lomb-Scargle best period + FAP + HWHM period uncertainty."""
    ls = LombScargle(t_d, m, dy=dy, normalization="standard")
    freq, power = ls.autopower(minimum_frequency=1.0 / P_MAX_D,
                               maximum_frequency=1.0 / P_MIN_D,
                               samples_per_peak=10)
    i = int(np.argmax(power))
    f_best, p_best = freq[i], power[i]
    period = 1.0 / f_best
    try:
        fap = float(ls.false_alarm_probability(p_best))
    except Exception:
        fap = None
    # HWHM of the peak in frequency -> period sigma
    half = p_best / 2.0
    lo = i
    while lo > 0 and power[lo] > half:
        lo -= 1
    hi = i
    while hi < len(power) - 1 and power[hi] > half:
        hi += 1
    df = max(freq[hi] - freq[lo], freq[1] - freq[0] if len(freq) > 1 else 1e-6)
    sig_p = period * period * (df / 2.0)
    return {"period_d": float(period), "power": float(p_best),
            "fap": fap, "sigma_p_d": float(sig_p)}


def folded_amplitude(t_d, m, period):
    phase = (t_d / period) % 1.0
    bins = np.linspace(0, 1, 13)
    meds = []
    for j in range(12):
        sel = (phase >= bins[j]) & (phase < bins[j + 1])
        if sel.sum() >= 3:
            meds.append(float(np.median(m[sel])))
    if len(meds) < 6:
        return None
    return float(max(meds) - min(meds))


def alias_suspect(period):
    # the 1-yr alias gets a wider window: a period within 2% of a year
    # is nearly commensurate with DASCH's seasonal sampling, so phase
    # coverage collapses and the peak is not trustworthy on its own
    if abs(period - 365.25) / 365.25 < 0.02:
        return 365.25
    for a in (182.63, 121.75):
        if abs(period - a) / a < 0.01:
            return a
    return None


def prepare(t_yr, m, r, fallback_sigma):
    t_d = t_yr * 365.25
    dy = np.where(np.isfinite(r) & (r > 0), r, np.nan)
    med_r = np.nanmedian(dy) if np.isfinite(dy).any() else fallback_sigma
    dy = np.where(np.isfinite(dy), dy, max(med_r, 0.03))
    dy = np.clip(dy, 0.03, 1.0)
    return t_d, dy


def era_split(t_yr, m, r, fallback_sigma):
    if len(t_yr) < 80:
        return None
    t_split = float(np.median(t_yr))
    out = {"t_split": t_split}
    periods = []
    for name, sel in (("era1", t_yr <= t_split), ("era2", t_yr > t_split)):
        if sel.sum() < 40 or (t_yr[sel].max() - t_yr[sel].min()) < 12:
            return None
        t_d, dy = prepare(t_yr[sel], m[sel], r[sel], fallback_sigma)
        fit = ls_fit(t_d, m[sel], dy)
        fit["n"] = int(sel.sum())
        fit["span_yr"] = float(t_yr[sel].max() - t_yr[sel].min())
        out[name] = fit
        periods.append(fit)
    p1, p2 = periods
    dp = abs(p1["period_d"] - p2["period_d"])
    sig = float(np.hypot(p1["sigma_p_d"], p2["sigma_p_d"]))
    pmean = 0.5 * (p1["period_d"] + p2["period_d"])
    out["delta_p_d"] = float(dp)
    out["delta_sigma"] = float(dp / sig) if sig > 0 else None
    out["delta_frac"] = float(dp / pmean) if pmean else None
    # a period comparison is only meaningful if BOTH eras actually
    # detect a period; an era with FAP ~ 1 has no period to compare
    both_detected = (
        p1["fap"] is not None and p1["fap"] < 0.05
        and p2["fap"] is not None and p2["fap"] < 0.05
    )
    out["both_eras_detected"] = bool(both_detected)
    out["changer"] = bool(
        both_detected
        and out["delta_sigma"] is not None and out["delta_sigma"] > 3.0
        and out["delta_frac"] is not None and out["delta_frac"] > 0.02
    )
    # period present in exactly one era at FAP < 0.01: an appearance /
    # disappearance of periodicity, recorded separately, not a changer
    det = [p["fap"] is not None and p["fap"] < 0.01 for p in periods]
    absent = [p["fap"] is not None and p["fap"] > 0.1 for p in periods]
    out["one_era_only"] = bool(det[0] != det[1] and (absent[0] or absent[1]))
    return out


def vsx_cone(ra_deg, dec_deg, radius=1.0):
    """VSX cone search via vsx.aavso.org query.votable. Returns
    (status_text, entries) with entries post-filtered to <= 20 arcsec."""
    key = f"{ra_deg:.4f}_{dec_deg:.4f}"
    cache = os.path.join(VSX_CACHE, key + ".xml")
    if os.path.exists(cache) and os.path.getsize(cache) > 100:
        text = open(cache, encoding="utf-8", errors="ignore").read()
    else:
        url = (f"https://vsx.aavso.org/index.php?view=query.votable"
               f"&coords={ra_deg:.5f},{dec_deg:.5f}&radius={radius}")
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as resp:
            text = resp.read().decode("utf-8", errors="ignore")
        with open(cache, "w", encoding="utf-8") as f:
            f.write(text)
        time.sleep(0.2)
    from astropy.io.votable import parse_single_table
    import io
    try:
        tab = parse_single_table(io.BytesIO(text.encode())).to_table()
    except Exception as e:  # noqa: BLE001
        return f"VSX query.votable parse failed: {e!r}", []
    centre = SkyCoord(ra_deg, dec_deg, unit=u.deg)
    entries = []
    for row in tab:
        try:
            cra = float(row["radec2000"].split(",")[0])
            cdec = float(row["radec2000"].split(",")[1])
        except Exception:
            continue
        sep = float(centre.separation(SkyCoord(cra, cdec, unit=u.deg)).arcsec)
        if sep > 20.0:
            continue
        def g(col):
            v = row[col]
            return str(v) if v is not None else ""
        try:
            period = float(row["period"])
        except Exception:
            period = 0.0
        entries.append({"name": g("name"), "type": g("varType"),
                        "period_d": period, "sep_arcsec": round(sep, 1),
                        "max_mag": g("maxMag"), "min_mag": g("minMag"),
                        "spec_type": g("specType")})
    entries.sort(key=lambda e: e["sep_arcsec"])
    if not entries:
        return f"VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.", []
    return f"VSX: {len(entries)} entr(ies) within 20 arcsec.", entries


def is_lpv_type(vtype):
    toks = {t.strip() for t in vtype.replace(":", "").split("+")}
    base = {t.split("/")[0] for t in toks}
    return bool(base & LPV_TYPES) or any(
        t.startswith("SR") or t == "M" for t in base
    )


def analyse_field(field):
    stats_path = os.path.join(RUN_DIR, f"stats_{field}.jsonl")
    recs = []
    with open(stats_path) as f:
        for line in f:
            if line.strip():
                recs.append(json.loads(line))
    screened = [r for r in recs if r.get("status") == "screened"]
    model = A.noise_model(screened)
    for r in screened:
        exp = A.expected_sigma(model, r["mag_median"])
        r["expected_sigma"] = exp
        r["excess_scatter"] = (r["robust_sigma"] / exp) if exp else None

    def is_variable(r):
        # Gate widened twice, both times from preliminary-pass evidence:
        # (1) in plane fields the noise model's reference population is
        # itself variable-rich, which suppresses excess scatter for
        # genuine LPVs, while Stetson J (correlated residuals) stays
        # discriminative; (2) some fields (vul) have sparse rms coverage,
        # so an n_err >= 30 requirement silently drops high-Stetson
        # sources whose chi-square rests on few points. Routes:
        # A scatter: excess >= 1.8, chi2 >= 3, n_err >= 30.
        # B Stetson: J >= 1.0 and (chi2 >= 3 if available, else
        #    excess >= 1.3), any n_err.
        # C combined: excess >= 1.5, J >= 0.5, chi2 >= 3, n_err >= 30.
        if r["n_det_post"] < MIN_DET:
            return False
        exc = r.get("excess_scatter")
        sj = r.get("stetson_j")
        chi2 = r.get("chi2_red")
        n_err = r.get("n_err") or 0
        if (exc is not None and exc >= EXCESS_MIN and chi2 is not None
                and chi2 >= CHI2_MIN and n_err >= 30):
            return True
        if sj is not None and sj >= 1.0:
            if chi2 is not None:
                if chi2 >= CHI2_MIN:
                    return True
            elif exc is not None and exc >= 1.3:
                return True
        if (exc is not None and exc >= 1.5 and sj is not None and sj >= 0.5
                and chi2 is not None and chi2 >= CHI2_MIN and n_err >= 30):
            return True
        return False

    var_cands = [r for r in screened if is_variable(r)]
    var_cands.sort(
        key=lambda r: r["excess_scatter"] * np.log10(r["n_det_post"]),
        reverse=True,
    )
    results = []
    for r in var_cands:
        npz_path = os.path.join(
            CAND_DIR, f"{field}_src_{r['local_id']:03d}.npz")
        if not os.path.exists(npz_path):
            continue
        z = np.load(npz_path, allow_pickle=True)
        t, m, rr = z["t"], z["mag"], z["rms"]
        t_d, dy = prepare(t, m, rr, r["robust_sigma"])
        fit = ls_fit(t_d, m, dy)
        amp = folded_amplitude(t_d, m, fit["period_d"])
        es = era_split(t, m, rr, r["robust_sigma"])
        entry = {
            "field": field, "local_id": r["local_id"],
            "ref_text": r["ref_text"], "ra_deg": r["ra_deg"],
            "dec_deg": r["dec_deg"], "stdmag": r.get("stdmag"),
            "color": r.get("color"), "n_det_post": r["n_det_post"],
            "mag_median": r["mag_median"], "robust_sigma": r["robust_sigma"],
            "excess_scatter": r["excess_scatter"],
            "chi2_red": r["chi2_red"], "stetson_j": r.get("stetson_j"),
            "ls": fit, "folded_amplitude_mag": amp,
            "alias_of_d": alias_suspect(fit["period_d"]),
            "era_split": es,
        }
        results.append(entry)
    return {
        "n_fetched": len(recs),
        "n_screened": len(screened),
        "n_ge_min_det": sum(1 for r in screened if r["n_det_post"] >= MIN_DET),
        "variable_candidates": results,
    }


def main():
    fields = sys.argv[1:]
    if not fields:
        fields = sorted(
            fn[len("stats_"):-len(".jsonl")]
            for fn in os.listdir(RUN_DIR)
            if fn.startswith("stats_") and fn.endswith(".jsonl")
        )
    summary = {"fields": {}, "cross_match_route":
               "VSX via vsx.aavso.org query.votable (verified on R Leo, "
               "2026-12-21); Gaia TAP 503 and CDS/Vizier/SIMBAD 404 from "
               "this environment, so novelty rests on VSX alone."}
    all_periodic = []
    for field in fields:
        res = analyse_field(field)
        summary["fields"][field] = {
            k: v for k, v in res.items() if k != "variable_candidates"
        }
        summary["fields"][field]["n_variable_candidates"] = len(
            res["variable_candidates"])
        for e in res["variable_candidates"]:
            if e["ls"]["fap"] is not None and e["ls"]["fap"] < FAP_MAX:
                all_periodic.append(e)
        print(f"{field}: fetched {res['n_fetched']}, screened "
              f"{res['n_screened']}, variable candidates "
              f"{len(res['variable_candidates'])}", flush=True)

    # cross-match the significant-period subset
    for e in all_periodic:
        try:
            status, entries = vsx_cone(e["ra_deg"], e["dec_deg"])
        except Exception as exc:  # noqa: BLE001
            status, entries = f"VSX query failed: {exc!r}", []
        e["vsx_status"] = status
        e["vsx_entries"] = entries
        top = entries[0] if entries else None
        e["classification"] = "unclassified"
        if top and is_lpv_type(top["type"]):
            e["classification"] = "known_lpv_recovered"
        elif top:
            e["classification"] = "known_other_variable"
        elif (e["folded_amplitude_mag"] is not None
              and e["folded_amplitude_mag"] >= AMP_MIN
              and e["alias_of_d"] is None):
            e["classification"] = "candidate_new_lpv"
        if e["era_split"] and e["era_split"].get("changer"):
            e["period_changer"] = True
        else:
            e["period_changer"] = False
        if top and top["period_d"] > 0:
            dp = abs(e["ls"]["period_d"] - top["period_d"]) / top["period_d"]
            e["vsx_period_frac_diff"] = float(dp)
    summary["periodic_candidates"] = all_periodic
    with open(os.path.join(RUN_DIR, "lpv_summary.json"), "w") as f:
        json.dump(summary, f, indent=2, default=str)
    print(f"periodic (FAP<{FAP_MAX}): {len(all_periodic)}; "
          f"changers: {sum(1 for e in all_periodic if e['period_changer'])}; "
          f"known LPV recovered: "
          f"{sum(1 for e in all_periodic if e['classification'] == 'known_lpv_recovered')}; "
          f"new candidates: "
          f"{sum(1 for e in all_periodic if e['classification'] == 'candidate_new_lpv')}")


if __name__ == "__main__":
    main()
