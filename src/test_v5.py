"""Unit tests for the DASCH v5 pipeline (plain asserts; run with
venv/bin/python src/test_v5.py). Covers: night collapse, faint
floor/sigma guards, binomial score vs scipy (< 1e-10), same-night
detection overriding a non-detection, and the gate's synthetic
VETO / PASS / UNDERPOPULATED cases."""

import os
import sys

import numpy as np
from scipy.stats import binom

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5_ch1
import v5_ch2
import v5_gate
import v5_preprocess as pp

RNG = np.random.default_rng(7)


def make_arrays(det_t, det_mag, det_series, lim_t=None, lim_v=None,
                n_t=None, n_lim=None, n_series=None, rms=None):
    n = len(det_t)
    A = {"t": np.asarray(det_t, float), "mag": np.asarray(det_mag, float),
         "rms": np.full(n, 0.05) if rms is None else np.asarray(rms, float),
         "series": np.asarray(det_series),
         "is_meteor": np.zeros(n, bool),
         "lim_t": np.empty(0) if lim_t is None else np.asarray(lim_t, float),
         "lim_v": np.empty(0) if lim_v is None else np.asarray(lim_v, float),
         "has_ndet": n_t is not None}
    if n_t is not None:
        A["n_t"] = np.asarray(n_t, float)
        A["n_lim"] = np.asarray(n_lim, float)
        A["n_series"] = np.asarray(n_series)
    else:
        A["n_t"] = A["n_lim"] = np.empty(0)
        A["n_series"] = np.empty(0, dtype=str)
    return A


def test_night_collapse():
    # 20 plates: two on the same night with residuals +0.1/+0.5 -> median 0.3
    t = list(np.linspace(1901, 1905, 19)) + [1903.0]
    mag = [12.0] * 19 + [12.0]
    mag[5] = 12.1
    t[5] = 1903.0
    mag[19] = 12.5
    A = make_arrays(t, mag, ["a"] * 20)
    sd = pp.build_source("b", "f", "src_x", "x", A)
    S = sd.series["a"]
    k = int(np.round(1903.0 * 365.25))
    keys = np.round(S.night_t * 365.25).astype(int)
    i = list(keys).index(k)
    # three plates share the night (residuals 0.0, +0.1, +0.5): median +0.1
    assert abs(S.night_resid[i] - 0.1) < 1e-9, S.night_resid[i]
    assert len(S.night_t) == 18
    print("ok night_collapse")


def test_faint_floor_and_sigma_guard():
    # sigma0 ~ 0.01 (tight series): floor 0.35 governs, so +0.30 is not
    # faint but +0.40 is. With rms huge, 2.5*sigma_j governs instead.
    t = np.linspace(1901, 1910, 40)
    mag = np.full(40, 12.0)
    mag[10] = 12.30
    mag[11] = 12.40
    A = make_arrays(t, mag, ["a"] * 40)
    sd = pp.build_source("b", "f", "src_x", "x", A)
    S = sd.series["a"]
    assert not S.faint[10] and S.faint[11]
    rms = np.full(40, 0.30)
    A2 = make_arrays(t, mag, ["a"] * 40, rms=rms)
    sd2 = pp.build_source("b", "f", "src_x", "x", A2)
    assert not sd2.series["a"].faint[11]  # 2.5*0.30=0.75 > 0.40 residual
    print("ok faint_floor_and_sigma_guard")


def test_binom_crosscheck():
    night_t = np.sort(RNG.uniform(1900, 1950, 300))
    faint = RNG.random(300) < 0.05
    r = v5_ch1.score_series(night_t, faint)
    assert r is not None
    n, k, p0 = r["n"], r["k"], r["p0"]
    direct = -np.log(binom.sf(k - 1, n, p0))
    assert abs(direct - r["score"]) < 1e-10, (direct, r["score"])
    print("ok binom_crosscheck")


def test_detection_overrides_nondetection():
    t = np.linspace(1901, 1910, 30)
    mag = np.full(30, 12.0)
    A = make_arrays(t, mag, ["a"] * 30,
                    n_t=[1905.5, t[7]], n_lim=[15.0, 15.0],
                    n_series=["a", "a"])
    sd = pp.build_source("b", "f", "src_x", "x", A)
    S = sd.series["a"]
    keys = np.round(S.ep_t * 365.25).astype(int)
    det = dict(zip(keys, S.ep_det))
    assert det[int(np.round(1905.5 * 365.25))] is False or \
        not det[int(np.round(1905.5 * 365.25))]
    assert det[int(np.round(t[7] * 365.25))]
    print("ok detection_overrides_nondetection")


def _gate_star(ra, dec, color, baseline, faint_nights=(), sigma=0.10,
               base_t=None):
    """Synthetic star: 60 nights 1901-1910 in series 'a'; faint_nights are
    indices given a +0.8 mag residual."""
    t = np.linspace(1901, 1910, 60) if base_t is None else base_t
    mag = np.full(len(t), baseline)
    for i in faint_nights:
        mag[i] += 0.8
    A = make_arrays(t, mag, ["a"] * len(t))
    sd = pp.build_source("b", "f", f"src_{ra}", "x", A)
    return v5_gate.StarGateData(sd, ra, dec, color)


def test_gate():
    base_t = np.linspace(1901, 1910, 60)
    # target with a 10-night fade block (indices 20..29)
    tgt = _gate_star(100.0, 20.0, 1.0, 12.0, faint_nights=range(20, 30),
                     base_t=base_t)
    res = v5_ch1.score_source(tgt.sd)
    assert res["candidate"], res
    # neighbors sharing the same block -> plate-wide -> VETO
    nbs = [_gate_star(100.0 + 0.05 * i, 20.0, 1.05, 12.1,
                      faint_nights=range(20, 30), base_t=base_t)
           for i in range(1, 7)]
    g = v5_gate.apply_gate(tgt, [tgt] + nbs, res, 1)
    assert g["status"] == "VETO", g
    # quiet neighbors -> PASS
    nbs2 = [_gate_star(100.0 + 0.05 * i, 20.0, 1.05, 12.1, base_t=base_t)
            for i in range(1, 7)]
    g2 = v5_gate.apply_gate(tgt, [tgt] + nbs2, res, 1)
    assert g2["status"] == "PASS", g2
    # only 3 neighbors in every tier -> UNDERPOPULATED
    g3 = v5_gate.apply_gate(tgt, [tgt] + nbs2[:3], res, 1)
    assert g3["status"] == "UNDERPOPULATED", g3
    print("ok gate (VETO/PASS/UNDERPOPULATED)")


def test_ch2_dropout():
    # star detected on 30 shallow-ish nights; 6 deep non-detections in a
    # row inside 1904-1906 -> dropout candidate
    t = np.linspace(1901, 1910, 30)
    mag = np.full(30, 12.0)
    n_t = np.linspace(1904, 1906, 6)
    A = make_arrays(t, mag, ["a"] * 30, n_t=n_t, n_lim=[15.5] * 6,
                    n_series=["a"] * 6)
    sd = pp.build_source("b", "f", "src_x", "x", A)
    r = v5_ch2.score_source(sd)
    assert r["candidate"] and r["u"] >= 2, r
    print("ok ch2_dropout")


if __name__ == "__main__":
    test_night_collapse()
    test_faint_floor_and_sigma_guard()
    test_binom_crosscheck()
    test_detection_overrides_nondetection()
    test_gate()
    test_ch2_dropout()
    print("ALL TESTS PASSED")
