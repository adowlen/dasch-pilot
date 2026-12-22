#!/usr/bin/env python3
"""Campaign-phase upgrade checks for the 18 Cygnus candidate new LPVs.

Dec 21 LPV slice upgrades demanded by its own limitations section and
by the Dec 22 adjudications, applied per candidate from the cached
daschlab session (no refetch):

1. bflags blend check: survivors carrying BLEND / CORRECTED_FOR_BLEND /
   DEBLEND_OVERFLOW / NEIGHBORS bflags, and the same for the extreme
   points (the V840 Cen lesson: blend data lives in bflags, invisible
   to the AFLAGS cuts).
2. BAD_PLATE_QUALITY sensitivity (Dec 22 finalist rule): additionally
   cut AFLAGS bit 8 (BAD_PLATE_QUALITY) and bit 24 (LARGE_DRAD) and
   rerun the identical Lomb-Scargle; the signal must persist (FAP <
   0.01, period within 5%, folded amplitude >= 0.5 mag).
3. Red-source depth split (OY Cyg adjudication upgrade): survivors
   split at limiting_mag_local 15.5; per-subset medians, Spearman
   (mag, lim), and an LS on the deep subset alone when n >= 30.
4. All-neighbors check (src_033 adjudication upgrade): EVERY refcat
   entry within 15 arcsec listed, plus every brighter entry within
   30 arcsec, not only the nearest.
5. Gaia DR3 cross-match via the ESAC TAP route (the route that worked
   for the vanished screen): cone 10 arcsec with phot_variable_flag,
   plus the nearest source at any distance inside 30 arcsec.
6. VSX re-check via analyze_lpv.vsx_cone (cached cone XML).

Survivors are recomputed from the session light curve with the
screen's exact cut order (standard AFLAGS mask, separation 15 arcsec,
SUSPECTED_DEFECT) and the count is validated against the screen's
recorded n_det_post.

Outputs (under runs/2026-12-22-campaign-phase/):
    lpv_upgrades.json          machine-readable results, all candidates
    lpv_upgrade_<lid>.md       per-candidate dossier section text
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
LPV_DIR = os.path.join(PROJECT, "runs", "2026-12-21-lpv-slice")
OUT_DIR = os.path.join(PROJECT, "runs", "2026-12-22-campaign-phase")
os.makedirs(OUT_DIR, exist_ok=True)

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
from astropy import units as u  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
from scipy import stats as sstats  # noqa: E402

import run_field_screen as R  # noqa: E402
import analyze_lpv as AL  # noqa: E402
from crossmatch_vanished import tap_query  # noqa: E402
from daschlab import open_session  # noqa: E402

FIELD = "cyg"
# Work order: cyg 181 first (slice report's top survivor), then the
# remaining candidate_new_lpv sources by folded amplitude descending.
WORK_ORDER = [181, 1714, 172, 492, 1068, 2137, 1981, 2101, 30, 1420,
              167, 439, 80, 985, 1479, 1499, 185, 242]

BIT8 = 128            # BAD_PLATE_QUALITY (1-based bit 8)
BIT24 = 1 << 23       # LARGE_DRAD (1-based bit 24)
EXTRA_CUT = BIT8 | BIT24
BLEND_BITS = {"BLEND": 2, "CORRECTED_FOR_BLEND": 256,
              "DEBLEND_OVERFLOW": 64, "NEIGHBORS": 1}
DEEP_LIM = 15.5


def gaia_cone_full(ra, dec, radius_arcsec=30.0):
    r_deg = radius_arcsec / 3600.0
    adql = (
        "SELECT source_id, ra, dec, phot_g_mean_mag, phot_bp_mean_mag, "
        "phot_rp_mean_mag, pmra, pmdec, phot_variable_flag, "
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


def ls_on(t_yr, m, r, fallback_sigma):
    t_d, dy = AL.prepare(t_yr, m, r, fallback_sigma)
    fit = AL.ls_fit(t_d, m, dy)
    fit["folded_amplitude_mag"] = AL.folded_amplitude(t_d, m,
                                                      fit["period_d"])
    fit["n"] = int(len(m))
    return fit


def fmt(x, nd=3):
    if x is None:
        return "n/a"
    try:
        return f"{float(x):.{nd}f}"
    except Exception:
        return str(x)


def main():
    summary = json.load(open(os.path.join(LPV_DIR, "lpv_summary.json")))
    cands = {(c["field"], c["local_id"]): c
             for c in summary["periodic_candidates"]
             if c["classification"] == "candidate_new_lpv"}
    stats = {}
    with open(os.path.join(LPV_DIR, "stats_cyg.jsonl")) as f:
        for line in f:
            if line.strip():
                d = json.loads(line)
                stats[d["local_id"]] = d

    sess_dir = os.path.join(LPV_DIR, "sessions", FIELD)
    try:
        sess = open_session(sess_dir, interactive=False)
    except TypeError:
        sess = open_session(sess_dir)
    meta = json.load(open(os.path.join(LPV_DIR, "meta_cyg.json")))
    sess.select_target(ra_deg=meta["ra_deg"], dec_deg=meta["dec_deg"])
    sess.select_refcat("apass")
    rc = sess.refcat()
    rc_by_id = {int(r["local_id"]): r for r in rc}
    rc_pos = rc["pos"]
    rc_std = np.asarray([float(x) if np.isfinite(x) else np.nan
                         for x in rc["stdmag"]])

    results = {}
    for lid in WORK_ORDER:
        cand = cands[(FIELD, lid)]
        rec = stats[lid]
        row = rc_by_id[lid]
        print(f"=== cyg {lid} {rec['ref_text']} ===", flush=True)
        out = {"field": FIELD, "local_id": lid,
               "ref_text": rec["ref_text"],
               "ra_deg": rec["ra_deg"], "dec_deg": rec["dec_deg"],
               "stdmag": rec["stdmag"], "color": rec["color"],
               "orig_ls": cand["ls"],
               "orig_amplitude": cand["folded_amplitude_mag"]}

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

        # --- baseline LS reproduction
        base = ls_on(t, m, r, rsig)
        out["baseline_ls"] = base

        # --- 1. bflags blend check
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

        # --- 2. BAD_PLATE_QUALITY + LARGE_DRAD sensitivity
        keep = (afl & EXTRA_CUT) == 0
        out["n_after_bit8_24"] = int(keep.sum())
        if keep.sum() >= 40:
            sens = ls_on(t[keep], m[keep], r[keep], rsig)
            dp = abs(sens["period_d"] - base["period_d"]) / base["period_d"]
            sens["period_frac_shift"] = float(dp)
            sens["persists"] = bool(
                sens["fap"] is not None and sens["fap"] < 0.01
                and dp < 0.05
                and (sens["folded_amplitude_mag"] or 0) >= 0.5)
            out["bit8_24_ls"] = sens
        else:
            out["bit8_24_ls"] = {"n": int(keep.sum()), "persists": False,
                                 "note": "too few points survive the extra cut for an LS rerun"}

        # --- 3. depth split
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
            ds["deep_ls"] = ls_on(t[deep], m[deep], r[deep], rsig)
        out["depth_split"] = ds

        # --- 4. all-neighbors check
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

        # --- 5. Gaia cross-match
        try:
            grows = gaia_cone_full(rec["ra_deg"], rec["dec_deg"], 30.0)
            out["gaia"] = {"ok": True, "n_within_30": len(grows),
                           "rows": grows[:6]}
        except Exception as e:  # noqa: BLE001
            out["gaia"] = {"ok": False, "error": repr(e)}

        # --- 6. VSX re-check
        try:
            vs, ve = AL.vsx_cone(rec["ra_deg"], rec["dec_deg"])
            out["vsx_status"] = vs
            out["vsx_entries_20arcsec"] = ve
        except Exception as e:  # noqa: BLE001
            out["vsx_status"] = f"VSX re-check failed: {e!r}"
            out["vsx_entries_20arcsec"] = []

        results[str(lid)] = out
        with open(os.path.join(OUT_DIR, "lpv_upgrades.json"), "w") as f:
            json.dump(results, f, indent=2, default=str)
        write_section(out, cand)
        print(f"  surv {out['n_surv_recomputed']} (recorded "
              f"{out['n_surv_recorded']}, match={out['surv_count_match']}); "
              f"bit8/24 persists="
              f"{out['bit8_24_ls'].get('persists')}; gaia ok="
              f"{out['gaia'].get('ok')}", flush=True)
    print("done")
    return 0


def write_section(out, cand):
    lid = out["local_id"]
    L = []
    L.append("")
    L.append("## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)")
    L.append("")
    L.append("Checks added after the Dec 21 slice, per its limitations "
             "section and the Dec 22 adjudications (OY Cyg depth rule, "
             "src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY "
             "rule, bflags blend read). Computed from the cached session "
             "light curve; survivor count recomputed with the screen's "
             f"exact cut order: {out['n_surv_recomputed']} vs the "
             f"screen's recorded {out['n_surv_recorded']} "
             f"(match: {out['surv_count_match']}).")
    L.append("")
    b = out["bflags_survivors"]
    L.append(f"- **bflags blend check**: of {out['n_surv_recomputed']} "
             f"survivors, BLEND {b['BLEND']}, CORRECTED_FOR_BLEND "
             f"{b['CORRECTED_FOR_BLEND']}, DEBLEND_OVERFLOW "
             f"{b['DEBLEND_OVERFLOW']}, NEIGHBORS {b['NEIGHBORS']}; "
             f"{out['n_blend_flagged']} survivors carry a blend-family "
             f"bflag, including {out['extremes_blend_flagged']} of the "
             f"{out['extremes_n']} extreme points in section 5.")
    s = out["bit8_24_ls"]
    if "period_d" in s:
        L.append(f"- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: "
                 f"cutting AFLAGS bits 8/24 leaves {s['n']} points; LS "
                 f"rerun: period {s['period_d']:.1f} d (shift "
                 f"{s['period_frac_shift']*100:.1f}% vs baseline "
                 f"{out['baseline_ls']['period_d']:.1f} d), power "
                 f"{s['power']:.3f}, FAP {s['fap']:.2e}, folded amplitude "
                 f"{fmt(s['folded_amplitude_mag'], 2)} mag. Signal "
                 f"persists under the finalist rule: {s['persists']}.")
    else:
        L.append(f"- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: "
                 f"only {s['n']} points survive the extra cut; no LS "
                 f"rerun possible. Signal persists under the finalist "
                 f"rule: False.")
    d = out["depth_split"]
    line = (f"- **Depth split (red-source rule)**: deep plates "
            f"(limiting_mag_local >= {DEEP_LIM}): n={d['n_deep']}"
            + (f", median {d['median_deep']:.2f}" if "median_deep" in d else "")
            + f"; shallow: n={d['n_shallow']}"
            + (f", median {d['median_shallow']:.2f}" if "median_shallow" in d else ""))
    if "spearman_mag_lim" in d:
        line += (f"; Spearman(mag, lim) = {d['spearman_mag_lim']:.2f} "
                 f"(p = {d['spearman_p']:.1e})")
    if "deep_ls" in d:
        dl = d["deep_ls"]
        line += (f"; deep-only LS: period {dl['period_d']:.1f} d, FAP "
                 f"{dl['fap']:.2e}, amplitude "
                 f"{fmt(dl['folded_amplitude_mag'], 2)} mag on "
                 f"{dl['n']} points")
    line += "."
    L.append(line)
    nb = out["neighbors_30arcsec"]
    if nb:
        desc = "; ".join(
            f"{n['ref_text']} at {n['sep_arcsec']} arcsec "
            f"(stdmag {n['stdmag']}{', BRIGHTER than target' if n['brighter'] else ''})"
            for n in nb)
        L.append(f"- **All-neighbors check (30 arcsec)**: {desc}.")
    else:
        L.append("- **All-neighbors check (30 arcsec)**: no other refcat "
                 "entry within 30 arcsec.")
    g = out["gaia"]
    if g.get("ok"):
        rows = g["rows"]
        if rows:
            desc = "; ".join(
                f"Gaia DR3 {r['source_id']} at {r['sep_arcsec']:.1f} "
                f"arcsec, G {fmt(r['phot_g_mean_mag'], 2)}, BP-RP "
                f"{(fmt((r['phot_bp_mean_mag'] or 0) - (r['phot_rp_mean_mag'] or 0), 2)) if r['phot_bp_mean_mag'] is not None and r['phot_rp_mean_mag'] is not None else 'n/a'}, "
                f"phot_variable_flag={r.get('phot_variable_flag')}"
                for r in rows[:4])
            L.append(f"- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: "
                     f"{g['n_within_30']} source(s) within 30 arcsec. "
                     f"{desc}.")
        else:
            L.append("- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: "
                     "no Gaia source within 30 arcsec.")
    else:
        L.append(f"- **Gaia DR3 cross-match (ESAC TAP)**: FAILED "
                 f"({g.get('error')}); novelty rests on VSX alone for "
                 f"this candidate.")
    L.append(f"- **VSX re-check**: {out['vsx_status']}")
    L.append("")
    with open(os.path.join(OUT_DIR, f"lpv_upgrade_{lid:03d}.md"),
              "w") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    sys.exit(main())
