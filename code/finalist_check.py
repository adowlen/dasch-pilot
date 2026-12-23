#!/usr/bin/env python3
"""Screen-time LPV finalist rule for a newly screened field.

Applies the 2026-12-22 finalist rule AT SCREEN TIME, before any
dossier is built, to every periodic candidate (classification
candidate_new_lpv or period_changer) in one field of the LPV slice:

1. Finalist cut (all candidates): cut AFLAGS bits 8/24
   (BAD_PLATE_QUALITY + LARGE_DRAD) from the survivors and rerun the
   identical Lomb-Scargle. The period must persist: FAP < 0.01,
   period within 5% of the claimed (baseline) period, folded
   amplitude >= 0.5 mag.
2. Red/threshold sources (APASS color >= 2.0 or stdmag >= 13.5, i.e.
   near the plate limit where depth censoring bites) additionally
   require the period to reproduce on deep plates only
   (limiting_mag_local >= 15.5) at FAP < 0.01 within 5%, AND on the
   jointly clean subset (deep plates AND bits 8/24 removed) when that
   subset has >= 30 points - the cyg 167 lesson: a deep-only
   reproduction computed on plates still carrying BAD_PLATE_QUALITY
   concentrates the bad-plate outliers instead of excluding them.
3. Gaia DR3 neighbor check (ESAC TAP, 30 arcsec): a Gaia source
   (other than the target's own match, < 1 arcsec) within 6 arcsec
   that is brighter in G than the target's match fails the gate
   (the cyg 30 lesson: a 4.1 arcsec brighter neighbor invisible to
   the APASS refcat). All neighbors are recorded either way.
4. bflags blend read: BLEND / CORRECTED_FOR_BLEND / DEBLEND_OVERFLOW /
   NEIGHBORS counts among survivors and among the 10 extreme points,
   recorded for the record (not a gate by itself).

Survivors are recomputed from the cached session light curve with
the screen's exact cut order and validated against the screen's
recorded n_det_post.

Outputs (runs/2026-12-21-lpv-slice/):
    finalist_<field>.json   machine-readable gate results
    finalist_<field>.md     per-candidate section text

Usage: finalist_check.py FIELD
Run with the project venv.
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
LPV_DIR = os.path.join(PROJECT, "runs", "2026-12-21-lpv-slice")

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
from astropy import units as u  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
from scipy import stats as sstats  # noqa: E402

import run_field_screen as R  # noqa: E402
import analyze_lpv as AL  # noqa: E402
from campaign_lpv_upgrades import gaia_cone_full  # noqa: E402
from daschlab import open_session  # noqa: E402

BIT8 = 128            # BAD_PLATE_QUALITY (1-based bit 8)
BIT24 = 1 << 23       # LARGE_DRAD (1-based bit 24)
EXTRA_CUT = BIT8 | BIT24
BLEND_BITS = {"BLEND": 2, "CORRECTED_FOR_BLEND": 256,
              "DEBLEND_OVERFLOW": 64, "NEIGHBORS": 1}
DEEP_LIM = 15.5
RED_COLOR = 2.0
THRESH_STDMAG = 13.5


def ls_on(t_yr, m, r, fallback_sigma):
    t_d, dy = AL.prepare(t_yr, m, r, fallback_sigma)
    fit = AL.ls_fit(t_d, m, dy)
    fit["folded_amplitude_mag"] = AL.folded_amplitude(t_d, m,
                                                      fit["period_d"])
    fit["n"] = int(len(m))
    return fit


def persists(fit, base_period):
    if fit is None or fit.get("fap") is None:
        return False
    dp = abs(fit["period_d"] - base_period) / base_period
    fit["period_frac_shift"] = float(dp)
    return bool(fit["fap"] < 0.01 and dp < 0.05
                and (fit["folded_amplitude_mag"] or 0) >= 0.5)


def fmt(x, nd=3):
    if x is None:
        return "n/a"
    try:
        return f"{float(x):.{nd}f}"
    except Exception:
        return str(x)


def main():
    field = sys.argv[1]
    summary = json.load(open(os.path.join(LPV_DIR, "lpv_summary.json")))
    cands = [c for c in summary["periodic_candidates"]
             if c["field"] == field
             and (c["classification"] == "candidate_new_lpv"
                  or c.get("period_changer"))]
    stats = {}
    with open(os.path.join(LPV_DIR, f"stats_{field}.jsonl")) as f:
        for line in f:
            if line.strip():
                d = json.loads(line)
                stats[d["local_id"]] = d

    sess_dir = os.path.join(LPV_DIR, "sessions", field)
    try:
        sess = open_session(sess_dir, interactive=False)
    except TypeError:
        sess = open_session(sess_dir)
    meta = json.load(open(os.path.join(LPV_DIR, f"meta_{field}.json")))
    sess.select_target(ra_deg=meta["ra_deg"], dec_deg=meta["dec_deg"])
    sess.select_refcat("apass")
    rc = sess.refcat()
    rc_by_id = {int(r["local_id"]): r for r in rc}
    rc_pos = rc["pos"]
    rc_std = np.asarray([float(x) if np.isfinite(x) else np.nan
                         for x in rc["stdmag"]])

    results = {}
    for cand in sorted(cands, key=lambda c: c["local_id"]):
        lid = cand["local_id"]
        rec = stats[lid]
        row = rc_by_id[lid]
        print(f"=== {field} {lid} {rec['ref_text']} "
              f"claimed P={cand['ls']['period_d']:.1f} d ===", flush=True)
        out = {"field": field, "local_id": lid,
               "ref_text": rec["ref_text"],
               "ra_deg": rec["ra_deg"], "dec_deg": rec["dec_deg"],
               "stdmag": rec["stdmag"], "color": rec["color"],
               "classification": cand["classification"],
               "period_changer": cand.get("period_changer", False),
               "claimed_period_d": cand["ls"]["period_d"],
               "claimed_fap": cand["ls"]["fap"],
               "claimed_amplitude": cand["folded_amplitude_mag"]}
        red = (rec["color"] is not None and np.isfinite(rec["color"])
               and rec["color"] >= RED_COLOR) \
            or (rec["stdmag"] is not None and rec["stdmag"] >= THRESH_STDMAG)
        out["red_or_threshold"] = bool(red)

        lc = sess.lightcurve(lid)
        t_all = np.asarray(lc["time"].decimalyear, dtype=float)
        mag_all = R.col_as_float(lc, "magcal_magdep")
        rms_all = R.col_as_float(lc, "magcal_magdep_rms")
        afl_all = R.col_as_int(lc, "aflags")
        bfl_all = R.col_as_int(lc, "bflags")
        lim_all = R.col_as_float(lc, "limiting_mag_local")

        det = np.isfinite(mag_all)
        d_idx = np.where(det)[0]
        surv = d_idx[(afl_all[d_idx] & R.STANDARD_BAD) == 0]
        if len(surv):
            pos = lc["pos"][surv]
            mean_pos = SkyCoord(np.nanmean(pos.ra.deg),
                                np.nanmean(pos.dec.deg), unit=u.deg)
            far = np.asarray(mean_pos.separation(pos).arcsec > 15.0)
            surv = surv[~far]
        surv = surv[(afl_all[surv] & R.DEFECT) == 0]
        out["n_surv_recomputed"] = int(len(surv))
        out["n_surv_recorded"] = int(rec["n_det_post"])
        out["surv_count_match"] = bool(len(surv) == rec["n_det_post"])

        t = t_all[surv]
        m = mag_all[surv]
        r = rms_all[surv]
        afl = afl_all[surv]
        bfl = bfl_all[surv]
        lim = lim_all[surv]
        med = float(np.median(m))
        mad = float(np.median(np.abs(m - med)))
        rsig = 1.4826 * mad if mad > 0 else rec["robust_sigma"]

        base = ls_on(t, m, r, rsig)
        out["baseline_ls"] = base
        base_p = base["period_d"]

        # bflags blend read
        blend = {}
        any_blend = np.zeros(len(m), dtype=bool)
        for name, bit in BLEND_BITS.items():
            sel = (bfl & bit) != 0
            blend[name] = int(sel.sum())
            if name in ("BLEND", "CORRECTED_FOR_BLEND", "DEBLEND_OVERFLOW"):
                any_blend |= sel
        out["bflags_survivors"] = blend
        out["n_blend_flagged"] = int(any_blend.sum())
        by_mag = np.argsort(m)
        extreme_idx = list(by_mag[:5]) + list(by_mag[-5:])
        out["extremes_blend_flagged"] = int(any_blend[extreme_idx].sum())
        out["extremes_n"] = len(extreme_idx)

        # Gate 1: bits 8/24 finalist cut
        clean = (afl & EXTRA_CUT) == 0
        out["n_after_bit8_24"] = int(clean.sum())
        if clean.sum() >= 40:
            sens = ls_on(t[clean], m[clean], r[clean], rsig)
            sens["persists"] = persists(sens, base_p)
            out["bit8_24_ls"] = sens
        else:
            out["bit8_24_ls"] = {"n": int(clean.sum()), "persists": False,
                                 "note": "too few points survive the extra "
                                         "cut for an LS rerun"}
        gate1 = bool(out["bit8_24_ls"].get("persists"))

        # Gate 2: depth (red/threshold sources)
        deep = np.isfinite(lim) & (lim >= DEEP_LIM)
        shallow = np.isfinite(lim) & (lim < DEEP_LIM)
        ds = {"n_deep": int(deep.sum()), "n_shallow": int(shallow.sum())}
        if deep.sum():
            ds["median_deep"] = float(np.median(m[deep]))
        if shallow.sum():
            ds["median_shallow"] = float(np.median(m[shallow]))
        both = np.isfinite(lim)
        if both.sum() > 10:
            sp = sstats.spearmanr(m[both], lim[both])
            ds["spearman_mag_lim"] = float(sp.statistic)
            ds["spearman_p"] = float(sp.pvalue)
        if deep.sum() >= 30:
            dls = ls_on(t[deep], m[deep], r[deep], rsig)
            dls["reproduces"] = persists(dls, base_p)
            ds["deep_ls"] = dls
        joint = deep & clean
        ds["n_deep_clean"] = int(joint.sum())
        if joint.sum() >= 30:
            jls = ls_on(t[joint], m[joint], r[joint], rsig)
            jls["reproduces"] = persists(jls, base_p)
            ds["deep_clean_ls"] = jls
        out["depth_split"] = ds
        if red:
            gate2 = bool(ds.get("deep_ls", {}).get("reproduces"))
            if "deep_clean_ls" in ds:
                gate2 = gate2 and bool(ds["deep_clean_ls"]["reproduces"])
        else:
            gate2 = True
        out["gate2_required"] = bool(red)
        out["gate2_pass"] = bool(gate2)

        # refcat neighbors (record)
        seps = np.asarray(row["pos"].separation(rc_pos).arcsec, dtype=float)
        nbrs = []
        for j in np.where(seps <= 30.0)[0]:
            if int(rc[j]["local_id"]) == lid:
                continue
            nbrs.append({"ref_text": str(rc[j]["ref_text"]),
                         "local_id": int(rc[j]["local_id"]),
                         "sep_arcsec": round(float(seps[j]), 1),
                         "stdmag": (None if not np.isfinite(rc_std[j])
                                    else round(float(rc_std[j]), 2)),
                         "brighter": bool(np.isfinite(rc_std[j])
                                          and rc_std[j] < rec["stdmag"])})
        nbrs.sort(key=lambda d: d["sep_arcsec"])
        out["neighbors_30arcsec"] = nbrs

        # Gate 3: Gaia DR3 neighbors
        try:
            grows = gaia_cone_full(rec["ra_deg"], rec["dec_deg"], 30.0)
            out["gaia"] = {"ok": True, "n_within_30": len(grows),
                           "rows": grows[:8]}
            target_g = None
            for g in grows:
                if g["sep_arcsec"] < 1.0:
                    target_g = g["phot_g_mean_mag"]
                    break
            gate3 = True
            gate3_note = ""
            if target_g is not None:
                for g in grows:
                    if 1.0 <= g["sep_arcsec"] <= 6.0 \
                            and g["phot_g_mean_mag"] is not None \
                            and g["phot_g_mean_mag"] < target_g:
                        gate3 = False
                        gate3_note = (f"Gaia source {g['source_id']} at "
                                      f"{g['sep_arcsec']:.1f} arcsec is "
                                      f"brighter in G ({g['phot_g_mean_mag']}) "
                                      f"than the target match ({target_g})")
                        break
            out["gate3_note"] = gate3_note
        except Exception as e:  # noqa: BLE001
            out["gaia"] = {"ok": False, "error": repr(e)}
            gate3 = False
            out["gate3_note"] = "Gaia check failed; gate cannot pass " \
                                 "unverified"
        out["gate1_pass"] = gate1
        out["gate3_pass"] = bool(gate3)
        out["finalist"] = bool(gate1 and gate2 and gate3)
        reasons = []
        if not gate1:
            reasons.append("period does not survive the bits 8/24 cut")
        if red and not gate2:
            reasons.append("period does not reproduce on deep plates "
                           "(jointly clean subset where computable)")
        if not gate3:
            reasons.append(out.get("gate3_note") or "Gaia neighbor gate")
        out["kill_reasons"] = reasons
        results[str(lid)] = out
        with open(os.path.join(LPV_DIR, f"finalist_{field}.json"), "w") as f:
            json.dump(results, f, indent=2, default=str)
        print(f"  surv {out['n_surv_recomputed']} (match="
              f"{out['surv_count_match']}); gate1={gate1} "
              f"gate2(req={red})={gate2} gate3={gate3} -> "
              f"{'FINALIST' if out['finalist'] else 'SCREEN-KILLED: ' + '; '.join(reasons)}",
              flush=True)
    write_md(field, results)
    print("done")
    return 0


def write_md(field, results):
    L = [f"# Screen-time finalist rule: field {field} (2026-12-22)", ""]
    L.append("Finalist rule applied at screen time (AFLAGS bits 8/24 "
             "survival; deep-plate and jointly-clean reproduction for "
             "red/threshold sources; Gaia DR3 neighbor gate). Candidates "
             "that fail die here, before any dossier.")
    L.append("")
    for lid, out in results.items():
        verdict = "FINALIST" if out["finalist"] else "SCREEN-KILLED"
        L.append(f"## {field} {lid} ({out['ref_text']}) - {verdict}")
        L.append("")
        L.append(f"- Claimed: period {out['claimed_period_d']:.1f} d, "
                 f"FAP {out['claimed_fap']:.2e}, amplitude "
                 f"{fmt(out['claimed_amplitude'], 2)} mag; "
                 f"classification {out['classification']}"
                 f"{', period changer' if out['period_changer'] else ''}; "
                 f"stdmag {out['stdmag']}, color {fmt(out['color'], 2)}; "
                 f"red/threshold: {out['red_or_threshold']}.")
        L.append(f"- Survivors recomputed {out['n_surv_recomputed']} vs "
                 f"recorded {out['n_surv_recorded']} "
                 f"(match: {out['surv_count_match']}).")
        s = out["bit8_24_ls"]
        if "period_d" in s:
            L.append(f"- Bits 8/24 cut: {s['n']} points; period "
                     f"{s['period_d']:.1f} d (shift "
                     f"{s.get('period_frac_shift', 0)*100:.1f}%), FAP "
                     f"{s['fap']:.2e}, amplitude "
                     f"{fmt(s['folded_amplitude_mag'], 2)} mag. "
                     f"Persists: {s['persists']}.")
        else:
            L.append(f"- Bits 8/24 cut: only {s['n']} points; no LS "
                     f"rerun. Persists: False.")
        d = out["depth_split"]
        line = (f"- Depth split: deep n={d['n_deep']}, shallow "
                f"n={d['n_shallow']}")
        if "median_deep" in d:
            line += f"; medians deep {d['median_deep']:.2f}"
        if "median_shallow" in d:
            line += f" / shallow {d['median_shallow']:.2f}"
        if "spearman_mag_lim" in d:
            line += (f"; Spearman(mag, lim) = {d['spearman_mag_lim']:.2f} "
                     f"(p = {d['spearman_p']:.1e})")
        line += "."
        L.append(line)
        if "deep_ls" in d:
            dl = d["deep_ls"]
            L.append(f"- Deep-only LS: period {dl['period_d']:.1f} d, "
                     f"FAP {dl['fap']:.2e}, amplitude "
                     f"{fmt(dl['folded_amplitude_mag'], 2)} mag. "
                     f"Reproduces: {dl['reproduces']}.")
        if "deep_clean_ls" in d:
            jl = d["deep_clean_ls"]
            L.append(f"- Deep + bits 8/24 clean LS (n={jl['n']}): period "
                     f"{jl['period_d']:.1f} d, FAP {jl['fap']:.2e}, "
                     f"amplitude {fmt(jl['folded_amplitude_mag'], 2)} mag. "
                     f"Reproduces: {jl['reproduces']}.")
        b = out["bflags_survivors"]
        L.append(f"- bflags: BLEND {b['BLEND']}, CORRECTED_FOR_BLEND "
                 f"{b['CORRECTED_FOR_BLEND']}, DEBLEND_OVERFLOW "
                 f"{b['DEBLEND_OVERFLOW']}, NEIGHBORS {b['NEIGHBORS']}; "
                 f"{out['extremes_blend_flagged']} of {out['extremes_n']} "
                 f"extreme points blend-flagged.")
        g = out["gaia"]
        if g.get("ok"):
            L.append(f"- Gaia DR3: {g['n_within_30']} source(s) within "
                     f"30 arcsec. Gate 3 pass: {out['gate3_pass']}."
                     + (f" {out['gate3_note']}" if out["gate3_note"] else ""))
        else:
            L.append(f"- Gaia DR3: check failed ({g.get('error')}). "
                     f"Gate 3 pass: {out['gate3_pass']}.")
        if out["kill_reasons"]:
            L.append(f"- Kill reasons: {'; '.join(out['kill_reasons'])}.")
        L.append("")
    with open(os.path.join(LPV_DIR, f"finalist_{field}.md"), "w") as f:
        f.write("\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
