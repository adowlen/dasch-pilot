"""DASCH v5 Channel 2 (Branch A): censored upper-limit / dropout screen.

Per series, a plate night is informative iff the deepest plate limit
that night beats the series baseline by >= 2.5 mag (lim - m0,s >= 2.5).
An informative night with no detection is a dropout (U=1). Rolling
windows as Channel 1, testable iff they hold >= 3 informative nights.
Null dropout rate q0 is the out-of-window dropout fraction among
informative nights, Jeffreys-smoothed, clipped to [0.002, 0.15].
Score S2 = -ln P(X >= k; Binomial(M, q0)). u* is the dropout count k in
the best window; L_run* is the longest run of consecutive dropout nights
in the informative-night sequence. Candidacy: u* >= 2 or L_run* >= 2.
"""

import numpy as np
from scipy.stats import binom

from v5_ch1 import STARTS, WIDTHS

MIN_OCC = 3
Q0_CLIP = (0.002, 0.15)
DEEP_MARGIN = 2.5


def informative(S):
    """(t, is_dropout) over informative nights of one series."""
    if S.ep_t.size == 0 or not np.isfinite(S.m0):
        return np.empty(0), np.empty(0, dtype=bool)
    deep = np.isfinite(S.ep_lim) & (S.ep_lim - S.m0 >= DEEP_MARGIN)
    return S.ep_t[deep], ~S.ep_det[deep]


def longest_run(drop):
    best = cur = 0
    for d in drop:
        cur = cur + 1 if d else 0
        best = max(best, cur)
    return best


def score_series_ep(S, drop_keys=None):
    t, drop = informative(S)
    if drop_keys and t.size:
        keys = np.round(t * 365.25).astype(np.int64)
        keep = np.array([int(k) not in drop_keys for k in keys])
        t, drop = t[keep], drop[keep]
    if t.size < MIN_OCC:
        return None
    total_n = len(t)
    total_k = int(drop.sum())
    ct = np.concatenate(([0.0], np.cumsum(np.ones(len(t)))))
    cf = np.concatenate(([0.0], np.cumsum(drop.astype(float))))
    best = None
    for W in WIDTHS:
        lo = np.searchsorted(t, STARTS)
        hi = np.searchsorted(t, STARTS + W)
        n_in = (hi - lo).astype(int)
        k_in = (cf[hi] - cf[lo]).astype(int)
        ok = n_in >= MIN_OCC
        if not ok.any():
            continue
        n_out = total_n - n_in
        k_out = total_k - k_in
        q0 = np.clip((k_out + 0.5) / (n_out + 1.0), *Q0_CLIP)
        with np.errstate(divide="ignore"):
            s = -np.log(binom.sf(k_in - 1, n_in, q0))
        s = np.where(ok & (k_in > 0), s, -np.inf)
        i = int(np.argmax(s))
        if np.isfinite(s[i]) and (best is None or s[i] > best["score"]):
            best = {"score": float(s[i]), "W": W,
                    "t0": float(STARTS[i]), "t1": float(STARTS[i] + W),
                    "n": int(n_in[i]), "k": int(k_in[i]),
                    "u": int(k_in[i]), "q0": float(q0[i])}
    if best is None:
        return None
    m = (t >= best["t0"]) & (t < best["t1"]) & drop
    best["anom_t"] = t[m]
    best["l_run"] = longest_run(drop)
    return best


def score_source(sd, drop_keys=None):
    """Star-level Channel 2 result over detection series plus the pooled
    pseudo-series (when present)."""
    best = None
    cands = list(sd.series.items())
    if sd.pool_series is not None:
        cands.append((sd.pool_series.name, sd.pool_series))
    for name, S in cands:
        r = score_series_ep(S, drop_keys)
        if r is None:
            continue
        if best is None or r["score"] > best["score"]:
            r["series"] = name
            best = r
    if best is None:
        return {"S2": 0.0, "candidate": False, "u": 0, "l_run": 0}
    best["S2"] = best["score"]
    best["candidate"] = bool(best["u"] >= 2 or best["l_run"] >= 2)
    return best
