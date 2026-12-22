#!/usr/bin/env python3
"""Window-function / shuffle test for the LPV slice's clustered periods.

The Cygnus periodic candidates cluster at shared periods (~131 d in
six sources, ~1230-1310 d in six, 138.6 d and ~177 d in pairs), and
per-series median subtraction did NOT remove the signals, so they are
not plate-series zero-point offsets. The remaining field-wide suspect
is the sampling window: semi-regular LPVs have strong low-frequency
power, and Lomb-Scargle can park that power on window-function peaks
that are identical for every source in a field.

Decisive test: for each clustered-period candidate, keep the exact
observation times and errors, shuffle the magnitudes (destroying any
real periodicity while preserving the sampling and the magnitude
distribution), and rerun the identical Lomb-Scargle, 20 shuffles.
If shuffled curves still peak near the candidate's period with
comparable power, the period is a window artifact. Also fold all
cluster members at the shared period and compare the phase of
maximum light: aligned phases across unrelated sources indicate a
common (sampling) origin.

Output: printed table + runs/2026-12-21-lpv-slice/window_check.json
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-lpv-slice")
CAND_DIR = os.path.join(RUN_DIR, "candidates")

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import analyze_lpv as AL  # noqa: E402

rng = np.random.default_rng(20261221)


def peak_near(t_d, m, dy, p0, frac=0.03):
    """Max LS power within +-frac of period p0, and the best period overall."""
    from astropy.timeseries import LombScargle

    ls = LombScargle(t_d, m, dy=dy, normalization="standard")
    freq, power = ls.autopower(minimum_frequency=1.0 / AL.P_MAX_D,
                               maximum_frequency=1.0 / AL.P_MIN_D,
                               samples_per_peak=10)
    periods = 1.0 / freq
    near = np.abs(periods - p0) / p0 < frac
    return {
        "best_period_d": float(periods[int(np.argmax(power))]),
        "best_power": float(power.max()),
        "power_near_p0": float(power[near].max()) if near.any() else None,
        "period_at_near_peak": float(periods[near][int(np.argmax(power[near]))])
        if near.any() else None,
    }


def main():
    with open(os.path.join(RUN_DIR, "lpv_summary.json")) as f:
        summary = json.load(f)
    pc = summary["periodic_candidates"]
    # cluster members: group by rounded full-baseline period
    targets = []
    for e in pc:
        p = e["ls"]["period_d"]
        if e["field"] == "cyg" and (
            abs(p - 131.2) / 131.2 < 0.01 or abs(p - 1235) / 1235 < 0.06
            or abs(p - 138.6) / 138.6 < 0.01 or abs(p - 176.8) / 176.8 < 0.01
        ):
            targets.append(e)
    print(f"cluster targets: {len(targets)}")
    results = []
    phases = {}
    for e in targets:
        field, lid = e["field"], e["local_id"]
        z = np.load(os.path.join(CAND_DIR, f"{field}_src_{lid:03d}.npz"),
                    allow_pickle=True)
        t, m, rr = z["t"], z["mag"], z["rms"]
        t_d, dy = AL.prepare(t, m, rr, e["robust_sigma"])
        p0 = e["ls"]["period_d"]
        real = peak_near(t_d, m, dy, p0)
        shuf_powers = []
        shuf_near = 0
        for _ in range(20):
            ms = rng.permutation(m)
            sp = peak_near(t_d, ms, dy, p0)
            shuf_powers.append(sp["best_power"])
            if sp["power_near_p0"] is not None and sp["power_near_p0"] >= 0.8 * real["power_near_p0"]:
                shuf_near += 1
        # phase of maximum at the shared cluster period (use p0)
        phase = (t_d / p0) % 1.0
        bins = np.linspace(0, 1, 13)
        meds = np.full(12, np.nan)
        for j in range(12):
            sel = (phase >= bins[j]) & (phase < bins[j + 1])
            if sel.sum() >= 3:
                meds[j] = np.median(m[sel])
        phase_max = float(bins[int(np.nanargmin(meds))]) if np.isfinite(meds).sum() >= 6 else None
        phases.setdefault(round(p0), []).append(phase_max)
        rec = {
            "field": field, "local_id": lid, "period_d": p0,
            "real_power": real["best_power"],
            "real_power_near_p0": real["power_near_p0"],
            "shuffle_best_power_mean": float(np.mean(shuf_powers)),
            "shuffle_best_power_max": float(np.max(shuf_powers)),
            "shuffles_with_near_peak_ge_80pct": shuf_near,
            "phase_of_max_at_p0": phase_max,
        }
        results.append(rec)
        print(f"{field} {lid}: P={p0:.1f} real power {real['best_power']:.3f} "
              f"(near {real['power_near_p0']:.3f}); shuffle best power "
              f"mean {rec['shuffle_best_power_mean']:.3f} max "
              f"{rec['shuffle_best_power_max']:.3f}; shuffles peaking near P0 "
              f"at >=80%: {shuf_near}/20; phase of max {phase_max}", flush=True)
    print("\nphase-of-max by cluster period:")
    for p0, ph in phases.items():
        print(f"  P~{p0}: {ph}")
    with open(os.path.join(RUN_DIR, "window_check.json"), "w") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    main()
