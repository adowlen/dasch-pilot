"""DASCH v5 neighbor gate: plate-systematics veto + cross-series label.

Neighbors: same-field stars within 0.5 deg (1.0 deg fallback),
|baseline difference| <= 1.0 mag, neighbor pooled sigma0 <= 0.30, and
catalog color within a tier of the target (+-0.25, then +-0.50, then
+-1.00; first tier with >= 5 neighbors wins, else UNDERPOPULATED and no
auto-veto). NOTE: the cached per-source color is the reference-catalog
color carried in census.json/stats.jsonl; it stands in for Gaia BP-RP
(deviation D1 in the pre-registration).

Channel 1 night veto: >= 3 tested neighbors (neighbors with a residual
that night) show residual >= max(0.30, 0.5 * target residual).
Channel 2 night veto: >= 50% of tested neighbors (neighbors with a plate
epoch that night) are non-detections that night.
A night counts as tested only if >= 3 neighbors have data for it.
Candidate veto: >= 30% of tested anomalous nights are plate-affected.
Surviving candidates get plate-affected nights dropped and are
re-scored by the caller.
"""

import numpy as np

import v5_ch2
import v5_preprocess as pp

TIERS = (0.25, 0.50, 1.00)
MIN_NEIGHBORS = 5
MAX_BASELINE_DIFF = 1.0
MAX_NEIGHBOR_SIGMA = 0.30
VETO_FRACTION = 0.30


def pooled_nights(sd):
    """(night_keys, residuals) pooled across the star's series: median
    residual per night (gate view)."""
    acc = {}
    for S in sd.series.values():
        keys = np.round(S.night_t * 365.25).astype(np.int64)
        for k, r in zip(keys, S.night_resid):
            acc.setdefault(int(k), []).append(float(r))
    if not acc:
        return np.empty(0, dtype=np.int64), np.empty(0)
    ks = np.array(sorted(acc))
    return ks, np.array([np.median(acc[int(k)]) for k in ks])


def pooled_epochs(sd):
    """(night_keys, detected?) pooled across series (+ pooled
    pseudo-series). A detection in any series wins."""
    acc = {}
    cands = list(sd.series.values())
    if sd.pool_series is not None:
        cands.append(sd.pool_series)
    for S in cands:
        keys = np.round(S.ep_t * 365.25).astype(np.int64)
        for k, d in zip(keys, S.ep_det):
            k = int(k)
            acc[k] = acc.get(k, False) or bool(d)
    if not acc:
        return np.empty(0, dtype=np.int64), np.empty(0, dtype=bool)
    ks = np.array(sorted(acc))
    return ks, np.array([acc[int(k)] for k in ks])


def _lookup(keys, vals, k):
    i = np.searchsorted(keys, k)
    if i < len(keys) and keys[i] == k:
        return vals[i]
    return None


class StarGateData:
    __slots__ = ("sd", "ra", "dec", "color", "nk", "nres", "ek", "edet")

    def __init__(self, sd, ra, dec, color):
        self.sd = sd
        self.ra, self.dec, self.color = ra, dec, color
        self.nk, self.nres = pooled_nights(sd)
        self.ek, self.edet = pooled_epochs(sd)


def select_neighbors(target, field_stars):
    """field_stars: list of StarGateData in the target's field (including
    the target). Returns (neighbor_list, tier_used) or (None, None) when
    UNDERPOPULATED."""
    if not np.isfinite(target.color) or not np.isfinite(target.sd.baseline):
        return None, None
    pool = []
    for st in field_stars:
        if st is target:
            continue
        if not (np.isfinite(st.color) and np.isfinite(st.sd.baseline)):
            continue
        if abs(st.sd.baseline - target.sd.baseline) > MAX_BASELINE_DIFF:
            continue
        if not np.isfinite(st.sd.sigma0_all) or \
                st.sd.sigma0_all > MAX_NEIGHBOR_SIGMA:
            continue
        dra = (st.ra - target.ra) * np.cos(np.radians(target.dec))
        d = float(np.hypot(dra, st.dec - target.dec))
        pool.append((d, abs(st.color - target.color), st))
    for radius in (0.5, 1.0):
        inrad = [p for p in pool if p[0] <= radius]
        for tier in TIERS:
            nb = [p[2] for p in inrad if p[1] <= tier]
            if len(nb) >= MIN_NEIGHBORS:
                return nb, tier
    return None, None


def cross_series_label(sd, result, channel):
    t0, t1 = result["t0"], result["t1"]
    contributing = set()
    coverage = {}
    items = list(sd.series.items())
    if channel == 2 and sd.pool_series is not None:
        items.append((sd.pool_series.name, sd.pool_series))
    for name, S in items:
        if channel == 1:
            m = (S.night_t >= t0) & (S.night_t < t1)
            coverage[name] = int(m.sum())
            if (S.faint & m).any():
                contributing.add(name)
        else:
            tt, drop = v5_ch2.informative(S)
            m = (tt >= t0) & (tt < t1)
            coverage[name] = int(m.sum())
            if (drop & m).any():
                contributing.add(name)
    if len(contributing) >= 2:
        return "CONFIRMED_MULTI"
    others = [c for n, c in coverage.items()
              if n not in contributing and c >= 3]
    if others:
        return "CONTRADICTED_MULTI"
    return "SINGLE_SERIES_HOLD"


def apply_gate(target, field_stars, result, channel):
    """Evaluate the gate for one candidate window.
    Returns dict: status PASS/VETO/UNDERPOPULATED, frac_affected,
    dropped_keys (night keys of plate-affected nights), n_tested, label."""
    out = {"status": "PASS", "frac_affected": 0.0, "dropped_keys": set(),
           "n_tested": 0, "label": cross_series_label(target.sd, result,
                                                      channel)}
    neighbors, tier = select_neighbors(target, field_stars)
    if neighbors is None:
        out["status"] = "UNDERPOPULATED"
        return out
    out["tier"] = tier
    anom_t = result["anom_t"]
    keys = np.round(anom_t * 365.25).astype(np.int64)
    n_affected = 0
    n_tested = 0
    for i, k in enumerate(keys):
        k = int(k)
        if channel == 1:
            thr = max(0.30, 0.5 * float(result["anom_resid"][i]))
            tested = [v for nb in neighbors
                      if (v := _lookup(nb.nk, nb.nres, k)) is not None]
            if len(tested) < 3:
                continue
            n_tested += 1
            if sum(1 for r in tested if r >= thr) >= 3:
                n_affected += 1
                out["dropped_keys"].add(k)
        else:
            tested = [v for nb in neighbors
                      if (v := _lookup(nb.ek, nb.edet, k)) is not None]
            if len(tested) < 3:
                continue
            n_tested += 1
            if np.mean([not d for d in tested]) >= 0.5:
                n_affected += 1
                out["dropped_keys"].add(k)
    out["n_tested"] = n_tested
    if n_tested:
        out["frac_affected"] = n_affected / n_tested
        if out["frac_affected"] >= VETO_FRACTION:
            out["status"] = "VETO"
    return out
