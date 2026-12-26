"""DASCH v5 Channel 1: faint-night-fraction screen (shallow/intermittent).

Per series: rolling windows W in {2,5,10} yr, step 0.25 yr over
1900-1950. A window is testable iff it holds >= 5 nights (W=2) or
>= 8 nights (W=5,10). The null faint rate p0 is the out-of-window faint
fraction, Jeffreys-smoothed ((k+0.5)/(n+1)) and clipped to [0.005, 0.20].
Score S1 = -ln P(X >= k; Binomial(n, p0)). Star score S1* is the max over
series and windows; candidacy additionally requires the faint fraction
in the best window f1* >= 0.20.
"""

import numpy as np
from scipy.stats import binom

ERA_LO, ERA_HI = 1900.0, 1951.0
WIDTHS = (2.0, 5.0, 10.0)
MIN_OCC = {2.0: 5, 5.0: 8, 10.0: 8}
STEP = 0.25
P0_CLIP = (0.005, 0.20)
STARTS = np.arange(ERA_LO, ERA_HI - 1e-9, STEP)


def _window_counts(night_t, flag):
    """For every (W, start): (n_in, k_in). Uses cumulative sums."""
    out = {}
    ct = np.concatenate(([0.0], np.cumsum(np.ones(len(night_t)))))
    cf = np.concatenate(([0.0], np.cumsum(flag.astype(float))))
    for W in WIDTHS:
        lo = np.searchsorted(night_t, STARTS)
        hi = np.searchsorted(night_t, STARTS + W)
        out[W] = (hi - lo, (cf[hi] - cf[lo]).astype(int))
    return out


def score_series(night_t, faint, drop_keys=None):
    """Best-window score for one series. drop_keys: optional set of night
    keys (int day indices) to exclude (gate-dropped nights).
    Returns dict or None if no testable window."""
    if drop_keys:
        keep = np.array([int(k) not in drop_keys
                         for k in np.round(night_t * 365.25).astype(np.int64)])
        night_t, faint = night_t[keep], faint[keep]
    if night_t.size == 0:
        return None
    total_n = len(night_t)
    total_k = int(faint.sum())
    best = None
    for W, (n_in, k_in) in _window_counts(night_t, faint).items():
        ok = n_in >= MIN_OCC[W]
        if not ok.any():
            continue
        n_out = total_n - n_in
        k_out = total_k - k_in
        p0 = np.clip((k_out + 0.5) / (n_out + 1.0), *P0_CLIP)
        with np.errstate(divide="ignore"):
            s = -np.log(binom.sf(k_in - 1, n_in, p0))
        s = np.where(ok & (k_in > 0), s, -np.inf)
        i = int(np.argmax(s))
        if np.isfinite(s[i]) and (best is None or s[i] > best["score"]):
            best = {"score": float(s[i]), "W": W,
                    "t0": float(STARTS[i]), "t1": float(STARTS[i] + W),
                    "n": int(n_in[i]), "k": int(k_in[i]),
                    "f": float(k_in[i] / n_in[i]) if n_in[i] else 0.0,
                    "p0": float(p0[i])}
    if best is None:
        return None
    m = (night_t >= best["t0"]) & (night_t < best["t1"]) & faint
    best["anom_t"] = night_t[m]
    best["anom_resid"] = None  # filled by caller if needed
    return best


def score_source(sd, drop_keys=None):
    """Star-level Channel 1 result: max over series. Returns dict with
    S1, series, window, f1, anom_t (faint nights in the best window),
    anom_resid (their residuals in the best series)."""
    best = None
    for name, S in sd.series.items():
        r = score_series(S.night_t, S.faint, drop_keys)
        if r is None:
            continue
        if best is None or r["score"] > best["score"]:
            r["series"] = name
            m = (S.night_t >= r["t0"]) & (S.night_t < r["t1"]) & S.faint
            if drop_keys:
                keys = np.round(S.night_t * 365.25).astype(np.int64)
                m &= np.array([int(k) not in drop_keys for k in keys])
            r["anom_resid"] = S.night_resid[m]
            best = r
    if best is None:
        return {"S1": 0.0, "candidate": False}
    best["S1"] = best["score"]
    best["candidate"] = bool(best["f"] >= 0.20)
    return best
