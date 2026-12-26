"""DASCH v5.1 Channel 2: Bernoulli p-hat null + Poisson-binomial statistic.

Design: docs/PREREGISTRATION_v5.md Amendment 2 (committed before any
v5.1 data work). Replaces the v5 Channel 2 shuffled null wholesale:

  - shared-plate veto: mask (field, series, night) plate keys whose
    catalog-wide dropout fraction over informative epochs exceeds
    max(0.15, 5 * p-bar), for keys with >= 10 catalog stars observed;
  - eligibility: a star is Ch2-eligible iff some window
    W in {2, 5, 10} yr holds n_W >= 4 informative epochs
    (Delta m_i = m_lim,i - m_base >= 2.5) in one scored series group;
    otherwise INELIGIBLE_CH2_LOW_DEPTH;
  - p-hat surface: per stratum (dedicated per-series arrays vs pooled
    pseudo-series), per (decade x Delta m bin) cell, the 5% trimmed
    mean of per-star dropout rates, Laplace-smoothed, clipped to
    [0.005, 0.50]; Channel 1-flagged stars (S1 >= T1) excluded from
    the fit;
  - null: y_i ~ Bernoulli(p-hat_i) independently, epochs frozen;
  - statistic: S2 = max over windows (n_W >= 4) of
    max(0, -ln P(PB({p-hat_i}) >= k_W)); Poisson approximation for
    scanning, exact Poisson-binomial tail on the star's top window.
"""

import numpy as np
from scipy.stats import poisson, trim_mean

ERA_LO, ERA_HI = 1900.0, 1951.0
WIDTHS = (2.0, 5.0, 10.0)
STEP = 0.25
STARTS = np.arange(ERA_LO, ERA_HI - 1e-9, STEP)
DEEP_MARGIN = 2.5
MIN_NW = 4
PHAT_CLIP = (0.005, 0.50)
DMAG_EDGES = (2.5, 3.0, 3.5, 4.5)   # bins [2.5,3) [3,3.5) [3.5,4.5) [4.5,inf)
N_DECADES = 5                        # 1900s .. 1940s(+1950)
POOL = "__pool__"


def decade_of(t):
    d = ((np.asarray(t, dtype=float) - ERA_LO) // 10).astype(int)
    return np.clip(d, 0, N_DECADES - 1)


def dmag_bin(dm):
    dm = np.asarray(dm, dtype=float)
    b = np.digitize(dm, DMAG_EDGES) - 1   # 2.5->0, 3.0->1, 3.5->2, 4.5->3
    return np.clip(b, 0, 3)


def night_key(t):
    return np.round(np.asarray(t, dtype=float) * 365.25).astype(np.int64)


# ------------------------------------------------------------ epoch data
def extract_groups(sd):
    """Scored series groups for one loaded SourceData.

    Dedicated stars (has_ndet): their named series. Pooled stars: the
    pooled pseudo-series only (declared interpretation, Amendment 2).
    Returns list of dicts {series, t, lim, det, m0} (era epochs only,
    sorted by t)."""
    groups = []
    if sd.has_ndet:
        items = list(sd.series.items())
    elif sd.pool_series is not None:
        items = [(POOL, sd.pool_series)]
    else:
        items = []
    for name, S in items:
        if S.ep_t.size == 0 or not np.isfinite(S.m0):
            continue
        o = np.argsort(S.ep_t, kind="stable")
        groups.append({"series": name,
                       "t": np.asarray(S.ep_t[o], dtype=float),
                       "lim": np.asarray(S.ep_lim[o], dtype=float),
                       "det": np.asarray(S.ep_det[o], dtype=bool),
                       "m0": float(S.m0)})
    return groups


def informative_mask(g):
    return np.isfinite(g["lim"]) & (g["lim"] - g["m0"] >= DEEP_MARGIN)


def group_windows(t):
    """Precomputed (lo, hi) index pairs into a sorted time array for
    every (W, start). Returns list per width of (lo, hi) arrays."""
    out = []
    for W in WIDTHS:
        lo = np.searchsorted(t, STARTS)
        hi = np.searchsorted(t, STARTS + W)
        out.append((lo, hi))
    return out


def eligible_from_groups(groups):
    """True iff some window holds >= MIN_NW informative epochs in one
    group."""
    for g in groups:
        inf = informative_mask(g)
        if inf.sum() < MIN_NW:
            continue
        ti = g["t"][inf]
        for lo, hi in group_windows(ti):
            if np.any(hi - lo >= MIN_NW):
                return True
    return False


# ------------------------------------------------------- shared-plate veto
def veto_stats(records):
    """records: list of star dicts with field + groups (unmasked).
    Returns (p_bar, mask_keys:set of (field, series, night_key),
    n_keys_masked_epochs, per-key table size)."""
    from collections import defaultdict
    obs = defaultdict(int)    # stars observed at key
    ninf = defaultdict(int)
    ndrop = defaultdict(int)
    for rec in records:
        seen = set()
        for g in rec["groups"]:
            inf = informative_mask(g)
            drop = inf & ~g["det"]
            for k, i_, d_ in zip(night_key(g["t"]), inf, drop):
                key = (rec["field"], g["series"], int(k))
                if key not in seen:
                    obs[key] += 1
                    seen.add(key)
                if i_:
                    ninf[key] += 1
                    if d_:
                        ndrop[key] += 1
    tot_inf = sum(ninf.values())
    tot_drop = sum(ndrop.values())
    p_bar = (tot_drop / tot_inf) if tot_inf else 0.0
    thr = max(0.15, 5.0 * p_bar)
    mask = set()
    masked_epochs = 0
    for key, n_o in obs.items():
        ni = ninf.get(key, 0)
        if n_o >= 10 and ni > 0 and (ndrop.get(key, 0) / ni) > thr:
            mask.add(key)
            masked_epochs += ni
    return p_bar, mask, masked_epochs, len(obs)


def apply_mask(rec, mask):
    """Remove masked epochs from a star record's groups (in place on a
    shallow-copied structure: returns new groups list)."""
    out = []
    for g in rec["groups"]:
        keys = night_key(g["t"])
        keep = np.array([(rec["field"], g["series"], int(k)) not in mask
                         for k in keys])
        if keep.all():
            out.append(g)
        elif keep.any():
            out.append({"series": g["series"], "t": g["t"][keep],
                        "lim": g["lim"][keep], "det": g["det"][keep],
                        "m0": g["m0"]})
    return out


# ------------------------------------------------------------------ p-hat
def _smooth(rate, m):
    """Laplace smoothing of a rate estimated from m contributing stars."""
    return float(np.clip((rate * m + 1.0) / (m + 2.0), *PHAT_CLIP))


def fit_phat(records, fit_ids):
    """Fit the p-hat surface on the given star ids (set of star_id).
    records: star dicts with stratum + masked groups.
    Returns surface dict: {stratum: {"cell": {(dec,db): p},
    "by_dbin": {db: p}, "by_dec": {dec: p}, "global": p,
    "cell_n": {(dec,db): n_stars}}}."""
    from collections import defaultdict
    # per (stratum, cell-key) -> list of per-star rates
    cell_rates = defaultdict(list)
    dbin_rates = defaultdict(list)
    dec_rates = defaultdict(list)
    glob_rates = defaultdict(list)
    for rec in records:
        if rec["star_id"] not in fit_ids:
            continue
        st = rec["stratum"]
        per_cell = defaultdict(lambda: [0, 0])
        per_db = defaultdict(lambda: [0, 0])
        per_dec = defaultdict(lambda: [0, 0])
        tot = [0, 0]
        for g in rec["groups"]:
            inf = informative_mask(g)
            if not inf.any():
                continue
            dm = g["lim"][inf] - g["m0"]
            dec = decade_of(g["t"][inf])
            db = dmag_bin(dm)
            dr = (~g["det"][inf]).astype(int)
            for d_, b_, y_ in zip(dec, db, dr):
                per_cell[(int(d_), int(b_))][0] += int(y_)
                per_cell[(int(d_), int(b_))][1] += 1
                per_db[int(b_)][0] += int(y_)
                per_db[int(b_)][1] += 1
                per_dec[int(d_)][0] += int(y_)
                per_dec[int(d_)][1] += 1
                tot[0] += int(y_)
                tot[1] += 1
        for cell, (k, n) in per_cell.items():
            if n >= 1:
                cell_rates[(st, cell)].append(k / n)
        for b_, (k, n) in per_db.items():
            if n >= 1:
                dbin_rates[(st, b_)].append(k / n)
        for d_, (k, n) in per_dec.items():
            if n >= 1:
                dec_rates[(st, d_)].append(k / n)
        if tot[1] >= 1:
            glob_rates[st].append(tot[0] / tot[1])

    surface = {}
    strata = {r["stratum"] for r in records}
    for st in strata:
        cell = {}
        cell_n = {}
        for d in range(N_DECADES):
            for b in range(4):
                rates = cell_rates.get((st, (d, b)), [])
                if rates:
                    cell[(d, b)] = _smooth(trim_mean(rates, 0.05),
                                           len(rates))
                    cell_n[(d, b)] = len(rates)
        by_dbin = {}
        for b in range(4):
            rates = dbin_rates.get((st, b), [])
            if rates:
                by_dbin[b] = _smooth(trim_mean(rates, 0.05), len(rates))
        by_dec = {}
        for d in range(N_DECADES):
            rates = dec_rates.get((st, d), [])
            if rates:
                by_dec[d] = _smooth(trim_mean(rates, 0.05), len(rates))
        grates = glob_rates.get(st, [])
        glob = (_smooth(trim_mean(grates, 0.05), len(grates))
                if grates else 0.02)
        surface[st] = {"cell": cell, "cell_n": cell_n,
                       "by_dbin": by_dbin, "by_dec": by_dec,
                       "global": glob}
    return surface


def phat_for_epochs(surface, stratum, t, dm):
    """p-hat for arrays of epochs (t, delta-mag) under a stratum."""
    S = surface[stratum]
    dec = decade_of(t)
    db = dmag_bin(dm)
    out = np.empty(len(t), dtype=float)
    for i in range(len(t)):
        c = S["cell"].get((int(dec[i]), int(db[i])))
        if c is None:
            c = S["by_dbin"].get(int(db[i]))
        if c is None:
            c = S["by_dec"].get(int(dec[i]))
        if c is None:
            c = S["global"]
        out[i] = c
    return out


# --------------------------------------------------------------- statistic
def pb_tail(p, k):
    """Exact P(X >= k) for X ~ Poisson-binomial(p), via FFT."""
    p = np.asarray(p, dtype=float)
    n = len(p)
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    N = 1
    while N < n + 1:
        N *= 2
    j = np.arange(N)
    w = np.exp(2j * np.pi * j / N)
    # characteristic function prod_i (1 - p_i + p_i w) at roots of unity
    cf = np.ones(N, dtype=complex)
    for pi in p:
        cf *= (1.0 - pi) + pi * w
    # pmf_k = (1/N) sum_j cf_j exp(-2 pi i j k / N)  ->  np.fft.fft / N
    pmf = np.real(np.fft.fft(cf)) / N
    tail = float(np.clip(pmf[k:].sum(), 0.0, 1.0))
    return tail


def _scan(t_inf, p_inf, y_inf, want_all=False):
    """Scan all windows over one group's informative epochs.
    Returns (best_scan_score, best_dict, all_windows_or_None).
    best_dict: {score_scan, W, t0, n, k, mu, i0, i1}."""
    wins = group_windows(t_inf)
    cy = np.concatenate(([0.0], np.cumsum(y_inf.astype(float))))
    cp = np.concatenate(([0.0], np.cumsum(p_inf)))
    best = None
    allw = []
    for wi, W in enumerate(WIDTHS):
        lo, hi = wins[wi]
        n_in = hi - lo
        k_in = (cy[hi] - cy[lo]).astype(int)
        mu_in = cp[hi] - cp[lo]
        ok = (n_in >= MIN_NW) & (k_in >= 1) & (mu_in > 0)
        if want_all:
            for j in np.where(n_in >= MIN_NW)[0]:
                allw.append((float(STARTS[j]), W, int(n_in[j]),
                             int(k_in[j]), float(mu_in[j])))
        if not ok.any():
            continue
        with np.errstate(divide="ignore", invalid="ignore"):
            s = -np.log(poisson.sf(k_in - 1, mu_in))
        s = np.where(ok, s, -np.inf)
        j = int(np.argmax(s))
        if np.isfinite(s[j]) and (best is None or s[j] > best["score_scan"]):
            best = {"score_scan": float(s[j]), "W": W,
                    "t0": float(STARTS[j]), "n": int(n_in[j]),
                    "k": int(k_in[j]), "mu": float(mu_in[j]),
                    "i0": int(lo[j]), "i1": int(hi[j])}
    return best, allw


def prepare_star(rec, surface):
    """Per-group informative-epoch arrays with p-hat attached.
    Returns list of {series, t, p, y} (y = observed dropout 0/1)."""
    out = []
    for g in rec["groups"]:
        inf = informative_mask(g)
        if inf.sum() == 0:
            continue
        t = g["t"][inf]
        dm = g["lim"][inf] - g["m0"]
        p = phat_for_epochs(surface, rec["stratum"], t, dm)
        y = (~g["det"][inf]).astype(int)
        out.append({"series": g["series"], "t": t, "p": p, "y": y})
    return out


def s2_from_prepared(prep, y_override=None):
    """Star S2 from prepared groups. y_override: list of y arrays aligned
    with prep (null draws). Exact PB on the global top window."""
    best = None
    best_prep = None
    for gi, pg in enumerate(prep):
        y = pg["y"] if y_override is None else y_override[gi]
        b, _ = _scan(pg["t"], pg["p"], y)
        if b is not None and (best is None or
                              b["score_scan"] > best["score_scan"]):
            best = b
            best_prep = pg
            best_y = y
    if best is None:
        return {"S2": 0.0, "series": None, "W": None, "t0": None,
                "n": 0, "k": 0, "mu": 0.0}
    p_win = best_prep["p"][best["i0"]:best["i1"]]
    tail = pb_tail(p_win, best["k"])
    s2 = max(0.0, -np.log(tail)) if tail > 0 else float("inf")
    return {"S2": float(s2), "series": best_prep["series"],
            "W": best["W"], "t0": best["t0"], "n": best["n"],
            "k": best["k"], "mu": best["mu"],
            "scan": best["score_scan"]}


def draw_null_y(prep, rng):
    return [(rng.random(len(pg["p"])) < pg["p"]).astype(int)
            for pg in prep]
