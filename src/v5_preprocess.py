"""DASCH v5 preprocessing: load cached per-source arrays, build night tables.

Design: docs/PREREGISTRATION_v5.md (locked before unblinding).
Data: per-source .npz arrays written by code/run_dimming_screen.py.
Times in the arrays are decimal years. Era window: 1900 <= t < 1951.

Per series s (detections only, meteor-patrol series excluded, matching the
Program A screen's `keep = ~is_meteor` rule):
  - usable iff N_s >= 15 detection rows in era
  - baseline m0,s = median(mag); sigma0,s = 1.4826 * MAD(mag)
  - same-night plates collapse to one night: median residual, night sigma
    sigma_j = max(median rms of the night's plates, sigma0,s)
  - faint night iff night residual >= max(0.35 mag, 2.5 * sigma_j)

Channel 2 additionally builds, per series, the night table of plate epochs
(detections + non-detections with limits). Where the dedicated n_* arrays
are absent (pre-2026-12-23 batches), non-detection epochs come from the
pooled lim_t/lim_v curve and carry no series label; they form a single
pooled pseudo-series keyed POOL with the star's global baseline
(deviation D2 in the pre-registration).
"""

import glob
import os

import numpy as np

ERA_LO, ERA_HI = 1900.0, 1951.0
MIN_SERIES_PLATES = 15
FAINT_FLOOR_MAG = 0.35
FAINT_SIGMA_MULT = 2.5
DEEP_MARGIN_MAG = 2.5
POOL = "__pool__"

PROJECTS_ROOT = os.path.expanduser("~/workspace/projects/dasch-pilot")


def night_key(t):
    """Integer day index for a decimal-year time (plates on one night share
    a key up to the midnight-boundary rounding, which is immaterial here)."""
    return np.round(np.asarray(t, dtype=float) * 365.25).astype(np.int64)


def iter_array_paths(root=PROJECTS_ROOT):
    """The v5 catalog: cached arrays of the 57 Program A dimming fields
    (runs/<dimming batch>/<field>/arrays/). The symbiotic-screen arrays
    are a different program with a different schema and are excluded."""
    paths = sorted(glob.glob(os.path.join(root, "runs", "*", "*", "arrays",
                                          "*.npz")))
    return [p for p in paths if "symbiotic" not in p]


def parse_path(path):
    parts = path.split(os.sep)
    i = parts.index("arrays")
    return parts[i - 2], parts[i - 1], os.path.splitext(parts[i + 1])[0]


def _collapse_nights(t, resid, rms):
    """Group rows by night; return (night_t, night_resid, night_sigma_extra)
    where night values are medians and sigma_extra is the median rms."""
    key = night_key(t)
    order = np.argsort(key, kind="stable")
    key, t, resid, rms = key[order], t[order], resid[order], rms[order]
    uniq, starts = np.unique(key, return_index=True)
    ends = np.append(starts[1:], len(key))
    nt = np.empty(len(uniq))
    nr = np.empty(len(uniq))
    ns = np.empty(len(uniq))
    for i, (a, b) in enumerate(zip(starts, ends)):
        nt[i] = np.median(t[a:b])
        nr[i] = np.median(resid[a:b])
        r = rms[a:b]
        r = r[np.isfinite(r)]
        ns[i] = np.median(r) if r.size else np.nan
    return nt, nr, ns


class SeriesData:
    __slots__ = ("name", "n_plates", "m0", "sigma0", "night_t", "night_resid",
                 "night_sigma", "faint", "ep_t", "ep_lim", "ep_det")

    def __init__(self, name):
        self.name = name
        self.n_plates = 0
        self.m0 = np.nan
        self.sigma0 = np.nan
        self.ep_t = np.empty(0)
        self.ep_lim = np.empty(0)
        self.ep_det = np.empty(0, dtype=bool)


class SourceData:
    __slots__ = ("batch", "field", "src", "path", "series", "pool_series",
                 "baseline", "sigma0_all", "n_det_era", "has_ndet")

    def __init__(self, batch, field, src, path):
        self.batch, self.field, self.src, self.path = batch, field, src, path
        self.series = {}          # name -> SeriesData (detections, Ch1 + Ch2)
        self.pool_series = None   # SeriesData for pooled non-detections
        self.baseline = np.nan    # median of per-series m0 (eligible series)
        self.sigma0_all = np.nan  # pooled-residual robust sigma
        self.n_det_era = 0
        self.has_ndet = False


def read_raw(path):
    """Read one .npz into a raw arrays dict. Returns (dict, error_or_None)."""
    try:
        z = np.load(path)
        files = set(z.files)
        A = {"t": np.asarray(z["t"], dtype=float),
             "mag": np.asarray(z["mag"], dtype=float),
             "rms": np.asarray(z["rms"], dtype=float),
             "series": np.asarray(z["series"]).astype(str),
             "is_meteor": np.asarray(z["is_meteor"], dtype=bool),
             "lim_t": np.asarray(z["lim_t"], dtype=float)
             if "lim_t" in files else np.empty(0),
             "lim_v": np.asarray(z["lim_v"], dtype=float)
             if "lim_v" in files else np.empty(0),
             "has_ndet": "n_t" in files}
        if A["has_ndet"]:
            A["n_t"] = np.asarray(z["n_t"], dtype=float)
            A["n_lim"] = np.asarray(z["n_lim"], dtype=float)
            A["n_series"] = np.asarray(z["n_series"]).astype(str)
        else:
            A["n_t"] = A["n_lim"] = np.empty(0)
            A["n_series"] = np.empty(0, dtype=str)
        return A, None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"


def load_source(path):
    """Load one .npz array file and build its night tables.

    Returns (SourceData, error_string_or_None)."""
    batch, field, src = parse_path(path)
    A, err = read_raw(path)
    if err is not None:
        return SourceData(batch, field, src, path), err
    return build_source(batch, field, src, path, A), None


def build_source(batch, field, src, path, A):
    """Build night tables from a raw arrays dict (as read from an .npz, or
    a modified copy for date-shuffles and injections). Returns SourceData."""
    sd = SourceData(batch, field, src, path)
    sd.has_ndet = bool(A["has_ndet"])
    t, mag, rms, series = A["t"], A["mag"], A["rms"], A["series"]
    is_met = A["is_meteor"]
    lim_t, lim_v = A["lim_t"], A["lim_v"]
    n_t, n_lim, n_ser = A["n_t"], A["n_lim"], A["n_series"]
    has_nd = sd.has_ndet

    era = (t >= ERA_LO) & (t < ERA_HI) & (~is_met)
    t, mag, rms, series = t[era], mag[era], rms[era], series[era]
    sd.n_det_era = int(len(t))

    # ---- detection series (Channel 1 + Channel 2 detection nights) ----
    det_by_series = {}
    for s in np.unique(series):
        m = series == s
        if m.sum() < MIN_SERIES_PLATES:
            continue
        ms = mag[m]
        m0 = float(np.median(ms))
        sig0 = float(1.4826 * np.median(np.abs(ms - m0)))
        S = SeriesData(str(s))
        S.n_plates = int(m.sum())
        S.m0, S.sigma0 = m0, sig0
        nt, nr, ns = _collapse_nights(t[m], ms - m0, rms[m])
        S.night_t, S.night_resid = nt, nr
        S.night_sigma = np.maximum(
            np.where(np.isfinite(ns), ns, sig0), sig0)
        S.faint = nr >= np.maximum(FAINT_FLOOR_MAG,
                                   FAINT_SIGMA_MULT * S.night_sigma)
        det_by_series[str(s)] = S
    sd.series = det_by_series

    if det_by_series:
        sd.baseline = float(np.median([S.m0 for S in det_by_series.values()]))
        allres = np.concatenate([S.night_resid for S in
                                 det_by_series.values()])
        sd.sigma0_all = float(1.4826 * np.median(np.abs(allres)))

    # ---- plate-epoch tables for Channel 2 ----
    # Detection epochs per series (time, limit-or-nan). The pooled lim curve
    # gives the limit at detection epochs too (lim_t includes detections).
    lim_at = {}
    if lim_t.size:
        lk = night_key(lim_t)
        for k, v in zip(lk, lim_v):
            if k not in lim_at or v > lim_at[k]:
                lim_at[k] = v

    def build_epochs(S, det_t, nd_t, nd_lim):
        """Assemble per-night epoch table for one series: for every night
        with a plate, (t, deepest_lim, detected?)."""
        rows = {}
        dk = night_key(det_t)
        for tt, k in zip(det_t, dk):
            lim = lim_at.get(int(k), np.nan)
            cur = rows.get(int(k))
            if cur is None or (np.isfinite(lim) and
                               (not np.isfinite(cur[1]) or lim > cur[1])):
                rows[int(k)] = [tt, lim, True]
            else:
                cur[2] = True
        for tt, lv in zip(nd_t, nd_lim):
            k = int(night_key([tt])[0])
            cur = rows.get(k)
            if cur is None:
                rows[k] = [tt, lv, False]
            else:
                if np.isfinite(lv) and (not np.isfinite(cur[1]) or
                                        lv > cur[1]):
                    cur[1] = lv
        if not rows:
            S.ep_t = np.empty(0)
            S.ep_lim = np.empty(0)
            S.ep_det = np.empty(0, dtype=bool)
            return
        ks = sorted(rows)
        S.ep_t = np.array([rows[k][0] for k in ks])
        S.ep_lim = np.array([rows[k][1] for k in ks], dtype=float)
        S.ep_det = np.array([rows[k][2] for k in ks], dtype=bool)

    if has_nd:
        nd_era = (n_t >= ERA_LO) & (n_t < ERA_HI)
        n_t, n_lim, n_ser = n_t[nd_era], n_lim[nd_era], n_ser[nd_era]
        for name, S in det_by_series.items():
            m = n_ser == name
            build_epochs(S, t[series == name], n_t[m], n_lim[m])
    else:
        for name, S in det_by_series.items():
            build_epochs(S, t[series == name], np.empty(0), np.empty(0))
    if not has_nd and lim_t.size:
        # Pooled fallback: non-detection epochs are lim-curve nights with no
        # detection that night (any series). One pooled pseudo-series.
        era_lim = (lim_t >= ERA_LO) & (lim_t < ERA_HI)
        lt, lv = lim_t[era_lim], lim_v[era_lim]
        det_keys = set(night_key(t).tolist())
        nd_mask = np.array([int(k) not in det_keys for k in night_key(lt)])
        S = SeriesData(POOL)
        S.n_plates = int(nd_mask.sum())
        S.m0 = sd.baseline
        S.sigma0 = sd.sigma0_all
        build_epochs(S, t, lt[nd_mask], lv[nd_mask])
        sd.pool_series = S
    return sd


def series_window_occupancy(night_t, widths=(2.0, 5.0, 10.0),
                            min_occ=(5, 8, 8)):
    """True if any rolling window (step 0.25 yr over the era) of any width
    holds at least min_occ nights."""
    if night_t.size == 0:
        return False
    starts = np.arange(ERA_LO, ERA_HI - 1e-9, 0.25)
    for W, mo in zip(widths, min_occ):
        lo = np.searchsorted(night_t, starts)
        hi = np.searchsorted(night_t, starts + W)
        if np.any(hi - lo >= mo):
            return True
    return False


def ch1_eligible(sd):
    return any(series_window_occupancy(S.night_t)
               for S in sd.series.values())


def ch2_series_eligible(S):
    """A series is Ch2-testable if some window holds >= 3 informative
    (deep-plate) nights."""
    if S is None or S.ep_t.size == 0 or not np.isfinite(S.m0):
        return False
    deep = np.isfinite(S.ep_lim) & (S.ep_lim - S.m0 >= DEEP_MARGIN_MAG)
    if deep.sum() < 3:
        return False
    return series_window_occupancy(S.ep_t[deep], min_occ=(3, 3, 3))


def ch2_eligible(sd):
    if any(ch2_series_eligible(S) for S in sd.series.values()):
        return True
    return ch2_series_eligible(sd.pool_series)
