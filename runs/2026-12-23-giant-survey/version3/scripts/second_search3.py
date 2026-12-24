"""Second, independent fade search, VERSION 3: a missing star counts as "at least this faint".
Written only from stage2/README.md (version 2) and v3/design.md (version 3), starting from second_search.py (version 2).
It exists to be compared with the first program, so it was written without reading it.

  python3 -I second_search3.py search   --samples samples.csv --tables tables --key samples_key.csv --out events3.csv
                                        [--stars-out stars3.csv] [--cameras-out cameras3.csv] [--bright-out bright3.csv]
  python3 -I second_search3.py plant    --samples samples.csv --tables tables --key samples_key.csv --out planted3.csv [--reps 1] [--seed 1]
  python3 -I second_search3.py compare  events3.csv other_events.csv [--stars stars3.csv] [--out diff.csv]
  python3 -I second_search3.py standin  'folder/*.json.gz' --out scratch_folder [--n 2000]   (raw rows -> tables + samples.csv)
  python3 -I second_search3.py selftest [--standins scratch_folder]      (with it: also equality with version 2)

UNCHANGED FROM VERSION 2 (R numbers as there)
 R1  Camera = the series column. A camera with under 20 ok plates takes no part in anything, its missing rows included.
 R2  The camera with most plates (ties: alphabetical) never moves; the others are moved in turn by the median difference to
     their neighbors within 200 days (at least 5), 5 passes, at least 20 such plates. Detections only.
 R4  Run = consecutive nights, 180 days (amp >= 0.08: 2 years) to 25 years between the first and the last, ends included.
 R5  Base = median of every night outside the run.          R6  Scatter = 1.4826 x median |night - base| over those.
 R7  Depth = median of the nights inside - base; >= --min-depth (now 0.7) and >= 3 x scatter.
 R8  The ceil(n/4) brightest nights inside have a median >= 0.25 fainter than base.
 R9  Median of the 5 nights before, and of the 5 after, within 0.25 of base in either direction.
 R10 Deepest first; ties go to more nights, then to the earlier start.     R12 Periodic: 3 or more fades, spacings within 10%.
 R13 Planted fade: a flat drop on every ok plate in a window placed at random inside the record; everything is remade after.
 R14 Caught = a reported fade shares time with the window (loose), or at least half of the longer of the two (strict).

NEW IN VERSION 3, AND HOW THE DESIGN WAS READ
 R17 Missing row: mag empty; no other row of the same series and plate number has a mag, whether that mag is ok or not; c14
     and c15 true, meteor and wrong_date false; camera kept by R1; limit given; limit - camera shift >= normal + 0.7 (--margin;
     0.7 itself allowed). Normal = plain median of all ok plates of kept cameras after the shifts: plates, not nights. The
     margin is its own number and doesn't follow --min-depth.
 R18 Night with a detection: as version 2, value and time from its detections alone; its missing rows still count in R20 and
     R22. Night with only missing rows: median of their shifted limits, at their mean jd. Both kinds count alike everywhere: in
     the 5-night minimum, flanks, base, scatter, depth and brightest quarter.
 R19 A run needs its missing nights unless more than half of its nights are detections >= base + --min-depth. "Normal" here is
     the run's own base (R5), not R17's normal; "the depth asked for" is the threshold, not the run's own depth. A run
     holding no missing night can't need any, so it's never asked for R20. (Read to the letter, the half rule would turn
     away version 2 fades whose even number of nights splits exactly at the threshold.)
 R20 Chance rule, for runs that need them. One trial = one camera on one night with at least one deep enough plate
     (R17's limit test, for detected plates too; a detection without a limit isn't deep enough). Seen if that camera has any ok
     detection that night, else missed. A camera's rate = missed / trials over all nights outside the run, flanks and
     other fades included, at least 0.02; also 0.02 if it has no trial outside. E = sum of rate x trials inside, K = missed
     inside, all cameras together. K ln(K/E) - K + E >= G (--level, 10); K <= E fails.
 R21 The two rules below are part of the search: a run that fails is passed over and nothing else is lost. Up to 8 fades:
     the deepest passing run, then the deepest passing run that shares no night with those taken, and so on.
 R22 Second camera, for every run: plates = ok rows and missing rows on its nights, a detected night's missing rows included.
     Leave out the camera with most plates (ties: must hold leaving out each). Median of the rest - base >= depth / 2, a
     missing plate counting as endlessly faint; so if exactly half of the rest are missing, that median passes.
 R23 If the run needs its missing nights, at least 2 different plates (series + number) among that rest must agree:
     missing, or detected >= base + depth / 2.
 R24 "At least 2 cameras in a run" counts cameras with only missing rows too. R22 implies it anyway.
 R25 Brightenings: the version 2 search on detection nights with the sign turned round, its give-up rule included (a run that
     fails the second camera closes its nights). The two texts never say what version 2 did for brightenings.
 R26 Planting: every row with a mag inside the window fades, rejected ones too (not wrong_date rows, whose time is unknown);
     otherwise R29 would let plates that never faded cancel the planted fade. One pushed past its own limit loses its mag and
     must then pass R17 like any other missing row.
 R27 Not here, because the texts don't define them: the color-term rerun's cut (item 10) and the made-up curves (item 8).
 R28 (item 12) A run that needs its missing nights is refused if, on all nights outside it, missed / trials is over 0.10 (0.10
     itself allowed), or there are under 20 trials. Trials as in R20, all cameras pooled, after R29.
 R29 (item 13) Rejected row = has a mag, isn't ok, isn't on the wrong-date list; any camera, meteor cameras too. Its mag is moved
     by its camera's shift, or left alone if the camera has none. If mag - normal (R17's) < --margin, however bright, all
     missing rows of that night number are dropped before R18. An ok row of a camera dropped by R1 isn't "rejected".
 R30 (item 14) is R19 as it stood. "Judged as in version 2" is read as: no R20, R23 or R28. R22 still counts missing plates.
 R31 --groups A B C: least depth for amp < 0.08, 0.08 to 0.15 (both included), > 0.15; it takes the place of --min-depth
     everywhere, R19 included. A star without amp uses A, as it uses 180 days.
 "lower_bound" in the output = the run needs its missing nights, so its depth is a least depth.

Magnitudes are whole numbers of 2^-20 thousandths; every median, scatter and limit is exact. Only R20 uses decimals."""
import argparse, glob, gzip, io, json, os, sys, time
import numpy as np, pandas as pd
from numba import njit
sys.path.append(os.path.dirname(os.path.abspath(__file__)))     # numba's saved code looks this module up by name

U, FINE = 1000 << 20, 16      # integer units per magnitude; shifts are rounded to multiples of FINE
YEAR, DAYS_MIN, DAYS_MAX = 365.25, 180.0, 25 * 365.25
DEPTHS, LENGTHS = (.7, 1., 2., 3.), (.5, 1., 3., 8., 15.)
KEEP = 8
MARGIN, LEVEL, LEAST_RATE = .7, 10., .02
LEAST_TRIALS = 20             # item 12; the 10% is written out in _often as whole numbers
FAINT = 1 << 50              # stands for a missing plate in the second-camera median


def to_year(jd): return 2000 + (np.asarray(jd, float) - 2451545) / YEAR


# ---------------------------------------------------------------- (a) nights and zero points
def imedian(v):
    v = np.sort(v); n = len(v); s = int(v[(n - 1) // 2]) + int(v[n // 2])
    assert s % 2 == 0, 'integer unit too coarse'
    return s // 2


@njit(cache=True)
def _align(jd, m, cam, turn):
    """Moves cameras in place; plates sorted by time, turn = cameras in order, reference first. Returns counting plates."""
    n = len(m); lo = np.zeros(n, np.int64); hi = np.zeros(n, np.int64); a = b = 0; count = np.zeros(len(turn), np.int64); d = np.empty(n, np.int64); v = np.empty(n, np.int64)
    for p in range(n):
        while jd[p] - jd[a] > 200.0: a += 1
        while b < n and jd[b] - jd[p] <= 200.0: b += 1
        lo[p] = a; hi[p] = b
    for sweep in range(5):
        for t in range(1, len(turn)):
            c = turn[t]; g = 0
            for p in range(n):
                if cam[p] != c: continue
                k = 0
                for q in range(lo[p], hi[p]):
                    if cam[q] != c: v[k] = m[q]; k += 1
                if k < 5: continue
                w = np.sort(v[:k]); d[g] = m[p] - (w[(k - 1) // 2] + w[k // 2]) // 2; g += 1
            count[t] = g
            if g < 20: continue
            w = np.sort(d[:g]); shift = ((w[(g - 1) // 2] + w[g // 2]) // 2 + FINE // 2) // FINE * FINE
            for p in range(n):
                if cam[p] == c: m[p] -= shift
    return count


def split(t):
    """ok detections, and rows that could count as missing (R17 without the limit test)"""
    ok = t.ok.values & t.mag.notna().values; k = t.series.astype(str) + '_' + t.plate.astype(str)
    gone = t.mag.isna().values & t.c14.values & t.c15.values & ~t.meteor.values & ~t.wrong_date.values & t.limit.notna().values
    if gone.any(): gone &= ~k.isin(set(k[t.mag.notna()])).values
    return t[ok], t[gone]


def whole(v): return np.rint(np.asarray(v, float) * 1000).astype(np.int64) * (U // 1000)


def build_nights(t, cameras=None, margin=MARGIN, missing=True):
    """t: all rows of a star. Returns a dict: per night T time, X integer magnitude, B camera bits, D detected; per plate (F first
    plate of each night) M magnitude, C camera, P plate number code; S and L = running counts of trials seen and missed,
    one row per night boundary, one column per camera."""
    g, w = split(t); g = g.sort_values('jd', kind='stable'); g = g[g.groupby('series').series.transform('size') >= 20]
    if not len(g): z = np.zeros(0, np.int64); return dict(T=np.empty(0), X=z, B=z.astype(np.uint64), D=np.empty(0, bool), F=np.zeros(1, np.int64), M=z, C=z, P=z, S=np.zeros((1, 1), np.int64), L=np.zeros((1, 1), np.int64), normal=0, names=[])
    cam, names = pd.factorize(g.series.astype(str), sort=True); cam = cam.astype(np.int64); n = np.bincount(cam); turn = np.argsort(-n, kind='stable')
    if len(names) > 64: raise ValueError('more than 64 cameras')
    raw = whole(g.mag); m = raw.copy(); jd, night = g.jd.values.astype(float), g.night.values.astype(np.int64); count = _align(jd, m, cam, turn)
    shift = np.array([(m - raw)[cam == c][0] for c in range(len(names))])
    if cameras is not None:
        for q, c in enumerate(turn): cameras.append(dict(series=names[c], plates=int(n[c]), counting=int(count[q]), reference=q == 0, shift=shift[c] / U if q == 0 or count[q] >= 20 else np.nan))
    normal = imedian(m); deep = normal + int(round(margin * 1000)) * (U // 1000)
    lim = g.limit.values.astype(float); has = np.isfinite(lim); lim = np.where(has, whole(np.where(has, lim, 0)) + shift[cam], -FAINT); can = lim >= deep; plate = g.plate.values.astype(np.int64)
    # detections, one night after another (same order of sums as version 2, so times agree to the last bit)
    o = np.lexsort((m, night)); first = np.flatnonzero(np.r_[True, np.diff(night[o]) != 0]); size = np.diff(np.r_[first, len(m)]); v = m[o]
    s = v[first + (size - 1) // 2] + v[first + size // 2]; assert (s % 2 == 0).all(); dn, dT, dX = night[o][first], np.add.reduceat(jd[o], first) / size, s // 2
    # missing rows that pass; first drop those of nights on which a rejected plate shows the star near normal
    if missing and len(w):
        no = t[t.mag.notna().values & ~t.ok.values & ~t.wrong_date.values]; nc = pd.Index(names).get_indexer(no.series.astype(str)); seen = whole(no.mag) + np.where(nc >= 0, shift[nc], 0); w = w[~np.isin(w.night.values.astype(np.int64), no.night.values.astype(np.int64)[seen < deep])]
    w = w[w.series.astype(str).isin(set(names))] if missing else w[:0]; wc = pd.Index(names).get_indexer(w.series.astype(str)).astype(np.int64); wl = whole(w.limit) + shift[wc]; k = wl >= deep
    wc, wl, wj, wn, wp = wc[k], wl[k], w.jd.values.astype(float)[k], w.night.values.astype(np.int64)[k], w.plate.values.astype(np.int64)[k]
    q = np.flatnonzero(~np.isin(wn, dn)); T, X, N, D = dT, dX, dn, np.ones(len(dn), bool)
    if len(q):
        q = q[np.lexsort((wl[q], wn[q]))]; first = np.flatnonzero(np.r_[True, np.diff(wn[q]) != 0]); size = np.diff(np.r_[first, len(q)]); v = wl[q]; s = v[first + (size - 1) // 2] + v[first + size // 2]; assert (s % 2 == 0).all()
        N = np.r_[dn, wn[q][first]]; T = np.r_[dT, np.add.reduceat(wj[q], first) / size]; X = np.r_[dX, s // 2]; D = np.r_[D, np.zeros(len(first), bool)]; o = np.argsort(N); N, T, X, D = N[o], T[o], X[o], D[o]
    # all plates in night order, and the trials
    M = np.r_[m, np.full(len(wl), FAINT)]; C = np.r_[cam, wc]; at = np.searchsorted(N, np.r_[night, wn]); P = np.r_[plate, wp]; can = np.r_[can, np.ones(len(wl), bool)]; det = M < FAINT
    see = np.zeros((len(N), len(names)), bool); try_ = see.copy(); see[at[det], C[det]] = True; try_[at[can], C[can]] = True
    run = lambda z: np.vstack((np.zeros((1, len(names)), np.int64), np.cumsum(z, axis=0, dtype=np.int64)))
    o = np.argsort(at, kind='stable'); F = np.searchsorted(at[o], np.arange(len(N) + 1)); bits = np.bitwise_or.reduceat(np.left_shift(np.uint64(1), C[o].astype(np.uint64)), F[:-1])
    return dict(T=T, X=X, B=bits, D=D, F=F.astype(np.int64), M=M[o], C=C[o], P=P[o], S=run(see & try_), L=run(try_ & ~see), normal=normal, names=list(names))


# ---------------------------------------------------------------- (b) search
@njit(cache=True)
def _kth_in(tree, top, k):            # k-th smallest (from 1) among nights inside the run; returns its rank
    p = 0; b = top
    while b:
        q = p + b
        if tree[q] < k: k -= tree[q]; p = q
        b >>= 1
    return p


@njit(cache=True)
def _kth_out(tree, top, k):           # same for nights outside; ranks past the end look like very faint nights
    p = 0; b = top
    while b:
        q = p + b; c = b - tree[q]
        if c < k: k -= c; p = q
        b >>= 1
    return p


@njit(cache=True)
def _search(T, X, B, S, order, rank, min_depth, qmode, one_sided, min_days):
    """Every allowed run (i, j, depth). S = X sorted, order/rank = positions."""
    n = len(X); q25 = U // 4; out = []
    if n < 15: return out
    size = 1
    while size <= n: size *= 2
    top = size // 2 if size // 2 >= 1 else 1
    five = np.zeros(n - 4, np.int64)
    for i in range(n - 4): five[i] = np.sort(X[i:i + 5])[2]
    tree = np.zeros(size + 1, np.int64); inside = np.zeros(n, np.bool_); dev = np.empty(n, np.int64)
    for i in range(5, n - 9):
        tree[:] = 0; mask = np.uint64(0); before = five[i - 5]
        for j in range(i, n - 5):
            if T[j] - T[i] > 9131.25: break
            r = rank[j] + 1
            while r <= size: tree[r] += 1; r += r & -r
            mask |= B[j]; k = j - i + 1
            if k < 5 or T[j] - T[i] < min_days or (mask & (mask - np.uint64(1))) == 0: continue
            after = five[j + 1]
            if not one_sided and abs(before - after) > 2 * q25: continue
            o = n - k; a = _kth_out(tree, top, (o + 1) // 2); b = a if o % 2 else _kth_out(tree, top, o // 2 + 1)
            base = (S[a] + S[b]) // 2
            if one_sided:
                if before - base > q25 or after - base > q25: continue
            elif abs(before - base) > q25 or abs(after - base) > q25: continue
            a = _kth_in(tree, top, (k + 1) // 2); b = a if k % 2 else _kth_in(tree, top, k // 2 + 1)
            depth = (S[a] + S[b]) // 2 - base
            if depth < min_depth: continue
            q = (k + 3) // 4 if qmode == 0 else (k // 4 if qmode == 1 else (k + 2) // 4)
            a = _kth_in(tree, top, (q + 1) // 2); b = a if q % 2 else _kth_in(tree, top, q // 2 + 1)
            if (S[a] + S[b]) // 2 - base < q25: continue
            # spread of the other nights: walk outward from base in sorted order until the middle is reached
            hi = np.searchsorted(S, base); lo = hi - 1; need = o // 2 + 1; got = 0; last = 0; prev = 0
            while got < need:
                while lo >= 0 and i <= order[lo] <= j: lo -= 1
                while hi < n and i <= order[hi] <= j: hi += 1
                if hi >= n or (lo >= 0 and base - S[lo] <= S[hi] - base): prev = last; last = base - S[lo]; lo -= 1
                else: prev = last; last = S[hi] - base; hi += 1
                got += 1
            mad = last if o % 2 else (last + prev) // 2
            if depth * 10000 < 44478 * mad: continue     # 3 x 1.4826
            out.append((i, j, depth, base))
    return out


QM = dict(ceil=0, floor=1, round=2)


def describe(T, X, B, i, j, qmode=0):
    """Plain recomputation of one run's numbers, used for the report."""
    ins = np.sort(X[i:j + 1]); oth = np.r_[X[:i], X[j + 1:]]; base = np.median(oth); k = len(ins); q = [-(-k // 4), k // 4, (k + 2) // 4][qmode]
    return dict(start=round(float(to_year(T[i])), 4), end=round(float(to_year(T[j])), 4), depth=round((np.median(ins) - base) / U, 5), nights=k, base=round(base / U, 5), scatter=round(1.4826 * np.median(abs(oth - base)) / U, 5),
                cameras=bin(int(np.bitwise_or.reduce(B[i:j + 1]))).count('1'), quarter=round((np.median(ins[:q]) - base) / U, 5), before=round((np.median(X[i - 5:i]) - base) / U, 5), after=round((np.median(X[j + 1:j + 6]) - base) / U, 5), start_jd=round(T[i], 5), end_jd=round(T[j], 5), years=round((T[j] - T[i]) / YEAR, 4))


def allowed(N, min_depth=MARGIN, qmode=0, one_sided=False, min_days=DAYS_MIN):
    """Every run that passes R4 to R9: first night, last night, depth, base."""
    T, X, B = N['T'], N['X'], N['B']
    if len(X) < 15: return np.empty((0, 4), np.int64)
    order = np.argsort(X, kind='stable'); rank = np.empty(len(X), np.int64); rank[order] = np.arange(len(X))
    r = _search(T, X, B, X[order], order.astype(np.int64), rank, units(min_depth), qmode, one_sided, min_days)
    return np.array(r, np.int64).reshape(-1, 4)


def units(d): return int(np.ceil(round(d * U, 6)))


@njit(cache=True)
def _needs(X, D, i, j, base, ask):
    """R19: does the run need its missing nights?"""
    k = j - i + 1; faint = 0; gone = 0
    for a in range(i, j + 1):
        if not D[a]: gone += 1
        elif X[a] - base >= ask: faint += 1
    return gone > 0 and 2 * faint <= k


@njit(cache=True)
def _chance(S, L, i, j):
    """R20: misses inside K, expected E, and the exponent"""
    K = 0; E = 0.0; n = len(S) - 1
    for c in range(S.shape[1]):
        lost = L[j + 1, c] - L[i, c]; tries = lost + S[j + 1, c] - S[i, c]
        if tries == 0: continue
        out_l = L[n, c] - lost; out_t = out_l + S[n, c] - (tries - lost); rate = max(out_l / out_t, LEAST_RATE) if out_t > 0 else LEAST_RATE
        K += lost; E += rate * tries
    return K, E, (K * np.log(K / E) - K + E if K > E else 0.0)


@njit(cache=True)
def _outside(S, L, i, j):
    """missed and tried camera-nights outside the run, all cameras together"""
    n = len(S) - 1; lost = 0; seen = 0
    for c in range(S.shape[1]): lost += L[n, c] - L[j + 1, c] + L[i, c]; seen += S[n, c] - S[j + 1, c] + S[i, c]
    return lost, lost + seen


@njit(cache=True)
def _often(S, L, i, j):
    """R28: missed too often, or too few chances to tell"""
    lost, tries = _outside(S, L, i, j); return tries < LEAST_TRIALS or 10 * lost > tries


@njit(cache=True)
def _second_camera(F, M, C, P, i, j, depth, base, needs):
    """R22 and R23"""
    c = C[F[i]:F[j + 1]]; m = M[F[i]:F[j + 1]]; p = P[F[i]:F[j + 1]]; n = np.bincount(c)
    for a in np.flatnonzero(n == n.max()):
        rest = c != a; r = np.sort(m[rest]); k = len(r)
        if k == 0 or 2 * ((r[(k - 1) // 2] + r[k // 2]) // 2 - base) < depth: return False
        if needs:
            q = np.flatnonzero(rest & (2 * (m - base) >= depth)); two = False
            for x in q[1:]:
                if c[x] != c[q[0]] or p[x] != p[q[0]]: two = True
            if not two: return False
    return True


@njit(cache=True)
def _take(r, X, D, F, M, C, P, S, L, ask, level, give_up, keep):
    """r: runs, best first. Returns places in r of the fades taken, and how many runs failed chance, R28 and second camera."""
    shut = np.zeros(len(X) + 1, np.bool_); got = []; bad_chance = 0; bad_often = 0; bad_camera = 0
    for q in range(len(r)):
        i, j, depth, base = r[q]
        if len(got) == keep: break
        if shut[i] or shut[j]: continue
        if shut[i:j + 1].any(): continue
        needs = _needs(X, D, i, j, base, ask); good = True
        if needs and _chance(S, L, i, j)[2] < level: bad_chance += 1; good = False
        elif needs and _often(S, L, i, j): bad_often += 1; good = False
        elif not _second_camera(F, M, C, P, i, j, depth, base, needs): bad_camera += 1; good = False
        if good: got.append(q)
        if good or give_up: shut[i:j + 1] = True
    return np.array([q for q in got], np.int64) if len(got) else np.empty(0, np.int64), bad_chance, bad_often, bad_camera


def pick(N, runs, min_depth=MARGIN, level=LEVEL, give_up=False, keep=KEEP):
    """The fades of a star, deepest first, and the counts of runs passed over. give_up=True is version 2's R16."""
    if not len(runs): return [], 0, 0, 0
    r = runs[np.lexsort((runs[:, 0], -(runs[:, 1] - runs[:, 0]), -runs[:, 2]))]
    q, a, o, b = _take(r, *(N[k] for k in 'XDFMCPSL'), units(min_depth), float(level), give_up, keep)
    return [(int(i), int(j)) for i, j in r[q, :2]], int(a), int(o), int(b)


def more(N, i, j, min_depth=MARGIN):
    """The version 3 numbers of one run, for the report"""
    X = N['X']; base = int(imedian(np.r_[X[:i], X[j + 1:]])); K, E, g = _chance(N['S'], N['L'], i, j); lost, tries = _outside(N['S'], N['L'], i, j)
    return dict(missing_nights=int((~N['D'][i:j + 1]).sum()), lower_bound=bool(_needs(X, N['D'], i, j, base, units(min_depth))), missed=int(K), expected=round(float(E), 3), level=round(float(g), 3), missed_outside=int(lost), tried_outside=int(tries))


def flip(N):
    """Brightenings: detection nights only (build_nights(..., missing=False)), sign turned round"""
    return N | dict(X=-N['X'], M=-N['M'])


def periodic(T, runs):
    d = np.diff(np.sort([(T[i] + T[j]) / 2 for i, j in runs]))
    return len(d) >= 2 and bool((abs(d - d.mean()) <= .1 * d.mean()).all())


# ---------------------------------------------------------------- input
def star_list(path): return pd.read_csv(path, dtype={'code': str}).drop_duplicates('code').reset_index(drop=True)


FLAGS = ['c14', 'c15', 'meteor', 'wrong_date', 'ok']
def closed(code): return str(code).startswith(('CHK_', 'NEW_'))


def load(folder, code):
    """all rows of a star, detected or not"""
    if closed(code): raise ValueError('check stars stay closed')
    t = pd.read_csv(f'{folder}/{code}.csv.gz', usecols=['jd', 'night', 'series', 'plate', 'mag', 'limit', *FLAGS], dtype={'series': str} | {c: str for c in FLAGS})
    for c in FLAGS: t[c] = t[c].eq('True')
    return t


def codes_with_tables(a):
    S = star_list(a.samples)
    if a.groups and not a.key: raise SystemExit('--groups needs --key')
    if a.n: S = S.head(a.n)
    k = S.code.map(lambda c: not closed(c) and os.path.exists(f'{a.tables}/{c}.csv.gz'))
    amp = pd.read_csv(a.key, dtype={'code': str}).drop_duplicates('code').set_index('code').amp if a.key else pd.Series(dtype=float); S['amp_'] = S.code.map(amp).astype(float)
    print('no --key given: least length is 180 days for every star' if not a.key else f'amp >= 0.08 (2-year minimum): {(S.amp_[k] >= .08).sum()} stars; amp missing (180 days used): {S.amp_[k].isna().sum()}')
    if (~k).any(): print(f'{(~k).sum()} listed stars have no table or are check stars: skipped')
    return S[k]


def least_days(amp): return 2 * YEAR if amp >= .08 else DAYS_MIN


def least_depth(a, amp): return a.min_depth if not a.groups else a.groups[2] if amp > .15 else a.groups[1] if amp >= .08 else a.groups[0]


def find(N, a, amp):
    d = least_depth(a, amp); r = allowed(N, d, QM[a.quarter], a.one_sided_flanks, least_days(amp)); return (len(r), *pick(N, r, d, a.level))


COLS = ['code', 'order', 'start', 'end', 'depth', 'nights', 'base', 'scatter', 'cameras', 'quarter', 'before', 'after', 'start_jd', 'end_jd', 'years', 'missing_nights', 'lower_bound', 'missed', 'expected', 'level', 'missed_outside', 'tried_outside', 'periodic']


def run_search(a):
    t0 = time.time(); E, Q, Z, H = [], [], [], []; qm = QM[a.quarter]
    for code, amp in codes_with_tables(a)[['code', 'amp_']].itertuples(index=False):
        t = load(a.tables, code); cams = []; N = build_nights(t, cams, a.margin); runs, p, bc, bo, bs = find(N, a, amp); d = least_depth(a, amp); per = periodic(N['T'], p); Z += [dict(code=code, **c) for c in cams]
        Q.append(dict(code=code, amp=amp, min_depth=d, plates=int(t.ok.sum()), missing_plates=int((N['M'] == FAINT).sum()), nights=len(N['X']), missing_nights=int((~N['D']).sum()), normal=round(N['normal'] / U, 5), allowed_runs=runs, failed_chance=bc, failed_often=bo, failed_camera=bs, fades=len(p), periodic=per))
        for k, (i, j) in enumerate(p): E.append(dict(code=code, order=k + 1, **describe(N['T'], N['X'], N['B'], i, j, qm), **more(N, i, j, d), periodic=per))
        if a.bright_out:
            V = flip(build_nights(t, None, a.margin, missing=False)); p = pick(V, allowed(V, d, qm, a.one_sided_flanks, least_days(amp)), d, give_up=True)[0]
            H += [dict(code=code, order=k + 1, **(describe(V['T'], V['X'], V['B'], i, j, qm) | dict(base=round(-float(imedian(np.r_[V['X'][:i], V['X'][j + 1:]])) / U, 5)))) for k, (i, j) in enumerate(p)]
    E = pd.DataFrame(E, columns=COLS); Q = pd.DataFrame(Q); E.to_csv(a.out, index=False)
    if a.stars_out: Q.to_csv(a.stars_out, index=False)
    if a.cameras_out: pd.DataFrame(Z).to_csv(a.cameras_out, index=False)
    if a.bright_out: H = pd.DataFrame(H, columns=COLS[:15]); H.to_csv(a.bright_out, index=False); print(f'{H.code.nunique()} stars with a brightening, {len(H)} brightenings')
    print(f'{len(Q)} stars, median {Q.nights.median():.0f} and most {Q.nights.max()} nights ({Q.missing_nights.sum() / max(1, Q.nights.sum()):.1%} missing), {time.time() - t0:.0f} s; {(Q.fades > 0).sum()} stars with a fade ({Q.periodic.sum()} flagged periodic), {len(E)} fades, {int(E.lower_bound.sum())} of them needing missing nights')


# ---------------------------------------------------------------- (c) planted fades
def plant(t, t0, days, depth):
    """R26; t: all rows"""
    w = t.mag.notna() & ~t.wrong_date & t.jd.between(t0, t0 + days); m = t.mag + depth * w; gone = w & (m > t.limit); return t.assign(mag=m.mask(gone), ok=t.ok & ~gone)


def shares(T, p, t0, t1):
    loose = strict = False
    for i, j in p:
        s = min(T[j], t1) - max(T[i], t0)
        if s > 0: loose = True; strict |= s >= .5 * max(T[j] - T[i], t1 - t0)
    return loose, strict


def run_plant(a):
    c0 = time.time(); S = codes_with_tables(a); out = []
    for code, amp in S[['code', 'amp_']].itertuples(index=False):
        g = load(a.tables, code); rng = np.random.default_rng([a.seed, *code.encode()])
        N = build_nights(g, None, a.margin); T0 = N['T']; p0 = find(N, a, amp)[1]; J = g.jd[g.ok]
        for depth in a.depths:
            for yrs in a.lengths:
                for rep in range(a.reps):
                    u = rng.random(); room = np.ptp(J.values) - yrs * YEAR if len(J) else -1; q = dict(code=code, depth=depth, years=yrs, rep=rep, caught=False, strict=False, already=False, start=np.nan)
                    if room >= 0:
                        t0 = J.min() + u * room; t1 = t0 + yrs * YEAR; N = build_nights(plant(g, t0, yrs * YEAR, depth), None, a.margin)
                        q['caught'], q['strict'] = shares(N['T'], find(N, a, amp)[1], t0, t1); q['already'] = shares(T0, p0, t0, t1)[0]; q['start'] = round(float(to_year(t0)), 4)
                    out.append(q)
    D = pd.DataFrame(out)
    if a.by: D = D.merge(S[['code', *a.by]], on='code')
    D.to_csv(a.out, index=False); print(f'{len(S)} stars, {len(D)} planted fades, {time.time() - c0:.0f} s')
    print((100 * D.groupby([*(a.by or []), 'depth', 'years'])[['caught', 'strict', 'already']].mean()).round(1).unstack('years').to_string())


# ---------------------------------------------------------------- (d) comparison
def read_events(path):
    e = pd.read_csv(path, dtype={'code': str})[['code', 'start', 'end', 'depth', 'nights']].dropna()
    for c in ('start', 'end'): e[c] = e[c].astype(float).where(e[c].astype(float) < 1e4, to_year(e[c].astype(float)))
    return e.reset_index(drop=True)


def compare_events(A, B, days=2.0, dmag=.005):
    """Pairs events of the same star by greatest shared time; every event ends up in exactly one line."""
    L = []; tol = days / YEAR
    for code in sorted(set(A.code) | set(B.code)):
        a, b = A[A.code == code], B[B.code == code]; ua, ub = set(), set()
        top = lambda e: e.sort_values('depth', ascending=False, kind='stable').index[0] if len(e) else None
        P = sorted(((min(x.end, y.end) - max(x.start, y.start), -abs(x.depth - y.depth), x.Index, y.Index) for x in a.itertuples() for y in b.itertuples()), reverse=True); ta, tb = top(a), top(b)
        def line(i, j, v):
            q = dict(code=code, verdict=v, deepest_here=i is not None and i == ta, deepest_there=j is not None and j == tb)
            for s, e, k in (('', a, i), ('_other', b, j)): q |= {c + s: (e.at[k, c] if k is not None else np.nan) for c in ('start', 'end', 'depth', 'nights')}
            L.append(q)
        for s, _, i, j in P:
            if s < 0 or i in ua or j in ub: continue
            ua.add(i); ub.add(j); x, y = a.loc[i], b.loc[j]; edge = abs(x.start - y.start) <= tol and abs(x.end - y.end) <= tol; same = abs(x.depth - y.depth) <= dmag and x.nights == y.nights
            line(i, j, 'same' if edge and same else 'same dates, other depth or nights' if edge else 'overlap, other dates')
        for i in a.index: i in ua or line(i, None, 'only here')
        for j in b.index: j in ub or line(None, j, 'only there')
    return pd.DataFrame(L, columns=['code', 'verdict', 'deepest_here', 'deepest_there', *[c + s for s in ('', '_other') for c in ('start', 'end', 'depth', 'nights')]])


def run_compare(a):
    A, B = read_events(a.here), read_events(a.there); D = compare_events(A, B, a.days, a.dmag); ca, cb = set(A.code), set(B.code)
    print(f'stars with a fade: here {len(ca)}, there {len(cb)}, both {len(ca & cb)}, only here {len(ca - cb)}, only there {len(cb - ca)}')
    if a.stars: n = pd.read_csv(a.stars, dtype={'code': str}).code; print(f'stars with none in either: {len(set(n) - ca - cb)} of {n.nunique()}; there but never searched here: {len(cb - set(n))}')
    k = D[D.deepest_here & D.deepest_there]; print(f'deepest fade is the same one: {(k.verdict == "same").sum()} of {len(ca | cb)} stars')
    print('all fades:', D.verdict.value_counts().to_dict() or 'none'); X = D[D.verdict != 'same']
    if len(X): print(X.head(a.show).to_string(index=False)); len(X) > a.show and print(f'... {len(X) - a.show} more')
    if a.out: D.to_csv(a.out, index=False)


# ---------------------------------------------------------------- stand-in stars
def run_standin(a):
    """Same cuts as the survey's tables, plate colors included; every row kept. Leaves out survey and check stars by position."""
    sys.dont_write_bytecode = True; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import measure
    home = os.path.dirname(here); R = measure.rules(); c = pd.read_csv(home + '/plate_colors.csv.gz', dtype={'series': str}); color = c.set_index([c.series, c.platenum.astype(int)]).medianColortermApass.to_dict()
    K = pd.concat([pd.read_csv(f)[['ra', 'dec']] for f in (home + '/samples.csv', home + '/check_ids.csv', home + '/v3/new_ids.csv')]).astype(float).dropna().values
    os.makedirs(a.out + '/tables', exist_ok=True); S = []; skipped = 0; F = sorted(glob.glob(a.files)); F = F[::max(1, len(F) // a.n)][:a.n] if a.n else F
    for f in F:
        code = os.path.basename(f).split('.json')[0]
        if closed(code): continue
        x = pd.read_csv(io.StringIO('\n'.join(json.load(gzip.open(f)))), dtype={'series': str}, low_memory=False); ra, dec = float(x.ra_deg.median()), float(x.dec_deg.median())
        if not np.isfinite(ra) or (np.hypot(((K[:, 0] - ra + 180) % 360 - 180) * np.cos(np.radians(dec)), K[:, 1] - dec) < 15 / 3600).any(): skipped += 1; continue
        measure.table(x, ra, dec, color, R).to_csv(f'{a.out}/tables/{code}.csv.gz', index=False, compression=dict(method='gzip', compresslevel=1)); S.append(dict(code=code, ra=ra, dec=dec))
    pd.DataFrame(S).to_csv(a.out + '/samples.csv', index=False); print('stand-in tables', len(S), '| left out as survey or check stars, or without a position:', skipped)


# ---------------------------------------------------------------- tests on made-up curves
def slow(rows, min_depth, margin, level, qmode=0, one_sided=False, min_days=180, give_up=False):
    """The definition written out with exact fractions, from raw rows (jd, night, camera, plate, mag or None, limit or None, ok, may
    count as missing, on the wrong-date list) to final fades. Shares nothing with the fast code."""
    from fractions import Fraction as Fr
    from math import log
    def med(v): v = sorted(v); n = len(v); return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
    fr = lambda v: None if v is None else Fr(round(v * 1000), 1000); listed = {(r[2], r[3]) for r in rows if r[4] is not None}
    gone = [[r[0], r[1], r[2], r[3], fr(r[5])] for r in rows if r[4] is None and r[7] and r[5] is not None and (r[2], r[3]) not in listed]; det = [[r[0], r[1], r[2], r[3], fr(r[4]), fr(r[5])] for r in rows if r[6]]
    size = {r[2]: sum(q[2] == r[2] for q in det) for r in det}; det = [r for r in det if size[r[2]] >= 20]; turn = sorted({r[2] for r in det}, key=lambda c: (-size[c], c)); moved = dict.fromkeys(turn, Fr(0))
    for c in turn[1:] * 5:
        dif = []
        for r in det:
            near = [q[4] for q in det if q[2] != c and abs(q[0] - r[0]) <= 200]
            if r[2] == c and len(near) >= 5: dif.append(r[4] - med(near))
        if len(dif) >= 20:
            move = Fr((med(dif) * 1000 * 2**16 + Fr(1, 2)).__floor__(), 1000 * 2**16); moved[c] += move
            for r in det: r[4] -= move * (r[2] == c)
    if not det: return [], [], 0, 0, 0
    normal = med([r[4] for r in det]); deep = normal + Fr(str(margin)); shown = {r[1] for r in rows if r[4] is not None and not r[6] and not r[8] and fr(r[4]) - moved.get(r[2], 0) - normal < Fr(str(margin))}; gone = [r for r in gone if r[1] not in shown]; gone = [r[:4] + [r[4] - moved[r[2]]] for r in gone if r[2] in moved and r[4] - moved[r[2]] >= deep]; N = []
    for nt in sorted({r[1] for r in det + gone}):
        d, w = [r for r in det if r[1] == nt], [r for r in gone if r[1] == nt]; use = d or w; trial = {}
        for r in d:
            if r[5] is not None and r[5] - moved[r[2]] >= deep: trial[r[2]] = 'seen'
        for r in w: trial.setdefault(r[2], 'seen' if any(q[2] == r[2] for q in d) else 'missed')
        N.append(dict(t=sum(r[0] for r in use) / len(use), x=med([r[4] for r in use]), seen=bool(d), trial=trial, plates=[(r[2], r[3], r[4]) for r in d] + [(r[2], r[3], None) for r in w]))
    out = []; lim, half = Fr(1, 4), Fr(str(min_depth)); normal = {}; verdict = {}
    def judge(i, j, depth, base):
        run, rest = N[i:j + 1], N[:i] + N[j + 1:]; needs = any(not r['seen'] for r in run) and sum(r['seen'] and r['x'] - base >= half for r in run) * 2 <= len(run)
        if needs:
            K, E = 0, 0.
            for c in turn:
                o, k = [r['trial'][c] for r in rest if c in r['trial']], [r['trial'][c] for r in run if c in r['trial']]; E += max(.02, o.count('missed') / len(o) if o else 0) * len(k); K += k.count('missed')
            if K <= E or K * log(K / E) - K + E < level: return 'chance'
            every = [v for r in rest for v in r['trial'].values()]
            if len(every) < 20 or Fr(every.count('missed'), len(every)) > Fr(1, 10): return 'often'
        pl = [p for r in run for p in r['plates']]; names = [p[0] for p in pl]; most = max(names.count(c) for c in set(names))
        for c in set(names):
            if names.count(c) < most: continue
            others = [p for p in pl if p[0] != c]
            if not others or med([p[2] if p[2] is not None else Fr(10**6) for p in others]) - base < depth / 2: return 'camera'
            if needs and len({p[:2] for p in others if p[2] is None or p[2] - base >= depth / 2}) < 2: return 'camera'
        return 'good'
    for i in range(5, len(N) - 9):
        for j in range(i + 4, len(N) - 5):
            run, rest = N[i:j + 1], N[:i] + N[j + 1:]; days = run[-1]['t'] - run[0]['t']
            if not min_days <= days <= 9131.25 or len({p[0] for r in run for p in r['plates']}) < 2: continue
            base = med([r['x'] for r in rest]); inn = sorted(r['x'] for r in run); depth = med(inn) - base; k = len(run)
            if depth < half: continue
            q = med(inn[:[-(-k // 4), k // 4, int(k / 4 + .5)][qmode]]) - base; fl = [med([r['x'] for r in N[i - 5:i]]) - base, med([r['x'] for r in N[j + 1:j + 6]]) - base]
            if q >= lim and all((v if one_sided else abs(v)) <= lim for v in fl) and depth >= 3 * Fr('1.4826') * med([abs(r['x'] - base) for r in rest]): out.append((i, j, depth, base))
    left = sorted(out, key=lambda r: (-r[2], -(r[1] - r[0]), r[0])); got = []; bad = dict(chance=0, often=0, camera=0); shut = []
    for i, j, depth, base in left:
        if len(got) == 8: break
        if any(i <= y and x <= j for x, y in shut): continue
        v = judge(i, j, depth, base)
        if v == 'good': got.append((i, j))
        else: bad[v] += 1
        if v == 'good' or give_up: shut.append((i, j))
    return out, got, bad['chance'], bad['often'], bad['camera']


def curve(rng, n=600, years=40, noise=.1, limit=2., cams=(('a', .4), ('b', .35), ('c', .25)), miss=0.):
    """made-up steady star of mag 11 with every column of a table; limit = how much fainter the plates reach"""
    jd = np.sort(rng.uniform(2.42e6, 2.42e6 + years * YEAR, n)); t = pd.DataFrame(dict(jd=jd, night=np.floor(jd).astype(int), series=rng.choice([c for c, _ in cams], n, p=[p for _, p in cams]), plate=np.arange(n), mag=np.round(11 + noise * rng.standard_normal(n), 3), limit=np.round(11 + limit + .3 * rng.standard_normal(n), 2), c14=True, c15=True, meteor=False, wrong_date=False, ok=True))
    return lose(t, rng.random(n) < miss)


def lose(t, w): return t.assign(mag=t.mag.mask(w), ok=t.ok & ~np.asarray(w))


def fades(t, **k):
    N = build_nights(t, missing=k.pop('missing', True)); p = pick(N, allowed(N), **k)[0]; return [describe(N['T'], N['X'], N['B'], i, j) | more(N, i, j) for i, j in p]


def scenarios(seed, reps=100):
    """The behaviors asked for, each on many made-up stars"""
    R = lambda k: [np.random.default_rng([seed, k, q]) for q in range(reps)]; year = lambda v: float(to_year(v)); report = lambda *v: print('  ', *v)
    n = sum(bool(fades(curve(r))) for r in R(1)); report(f'(1) steady bright star: {n} of {reps} with a fade'); assert n == 0
    ok = 0; E = []
    for r in R(2):
        t = curve(r); t0 = t.jd.min() + r.uniform(.15, .8) * np.ptp(t.jd); f = fades(plant(t, t0, 2 * YEAR, 4.)); q = t.jd[t.jd.between(t0, t0 + 2 * YEAR)]
        if len(f) == 1: ok += 1; E.append((abs(f[0]['start_jd'] - q.min()), abs(f[0]['end_jd'] - q.max()), f[0]['depth'], f[0]['lower_bound'], f[0]['level']))
    E = np.array(E, float); report(f'(2) 4 mag, 2 years, plates reach 2 mag deeper: found in {ok} of {reps}; start off by median {np.median(E[:, 0]):.0f} days, worst {E[:, 0].max():.0f}; end {np.median(E[:, 1]):.0f}, {E[:, 1].max():.0f}; depth given {E[:, 2].min():.2f} to {E[:, 2].max():.2f}, all marked lower bound: {bool(E[:, 3].all())}; level {E[:, 4].min():.0f} to {E[:, 4].max():.0f}')
    assert ok >= .95 * reps and (E[:, 2] < 4).all() and (E[:, 2] >= .7).all() and E[:, 3].all() and np.median(E[:, :2]) < 40
    n = 0
    for r in R(3):
        t = curve(r); t0 = t.jd.min() + r.uniform(.15, .8) * np.ptp(t.jd); w = t.jd.between(t0, t0 + 2 * YEAR); t = t.assign(limit=t.limit.mask(w, 11.45)); n += bool(fades(plant(t, t0, 2 * YEAR, 4.)))
    report(f'(3) same, plates in the window reach only 0.45 mag deeper: {n} of {reps} reported'); assert n == 0
    n = 0; shut = []
    for r in R(4): N = build_nights(curve(r, miss=.2)); p, b1, bo, b2 = pick(N, allowed(N)); n += bool(p); shut.append((b1 > 0, b2 > 0))
    report(f'(4) 20% missing at random everywhere: {n} of {reps} with a fade; the chance rule turned runs away in {sum(a for a, b in shut)}, the second camera in {sum(b for a, b in shut)}'); assert n == 0
    for share in (.25, .5, .75):
        n = shut = 0
        for r in R(5):
            t = curve(r, cams=(('bad', share), ('b', (1 - share) * .6), ('c', (1 - share) * .4))); t0 = t.jd.min() + r.uniform(.15, .8) * np.ptp(t.jd); N = build_nights(lose(t, t.jd.between(t0, t0 + 2 * YEAR) & (t.series == 'bad'))); p, _, _, b2 = pick(N, allowed(N)); n += bool(p); shut += b2 > 0
        report(f'(5) a camera with {share:.0%} of plates misses the star for 2 years: {n} of {reps} with a fade; the second camera turned runs away in {shut}'); assert n == 0
    same = some = 0
    for r in R(6):
        t = curve(r); t0 = t.jd.min() + r.uniform(.15, .8) * np.ptp(t.jd); t = plant(t, t0, 3 * YEAR, -1.5); w = r.random(len(t)) < .2; t = lose(t, w)
        def bright(x): V = flip(build_nights(x, missing=False)); return pick(V, allowed(V), give_up=True)[0], V['T'].tolist()
        a, b = bright(t), bright(t[~w]); same += a == b; some += bool(a[0]); assert not fades(t)
    report(f'(6) a 1.5 mag brightening with 20% missing rows: found in {some} of {reps}, unchanged by dropping the missing rows in {same}'); assert same == reps and some > .9 * reps

    n = {}
    for rate in (.05, .2):
        n[rate] = 0
        for r in R(8): t = curve(r, miss=rate); t0 = t.jd.min() + r.uniform(.15, .8) * np.ptp(t.jd); n[rate] += bool(fades(plant(t, t0, 2 * YEAR, 4.)))
    report(f'(8) item 12, fade of (2) in a star otherwise missed 5% of the time: found in {n[.05]} of {reps}; 20%: {n[.2]}'); assert n[.05] > .8 * reps and n[.2] == 0
    n = dict(normal=0, faded=0, wrong=0)
    for r in R(9):
        t = curve(r); t0 = t.jd.min() + r.uniform(.15, .8) * np.ptp(t.jd); q = t.assign(series='z', plate=t.plate + 5000, ok=False, c15=False, limit=14.); f = lambda x: bool(fades(x.sort_values('jd', kind='stable').reset_index(drop=True))); dim = plant(t, t0, 2 * YEAR, 4.)
        n['normal'] += f(pd.concat([dim, q])); n['wrong'] += f(pd.concat([dim, q.assign(wrong_date=True)])); n['faded'] += f(plant(pd.concat([t, q]), t0, 2 * YEAR, 4.))
    report(f'(9) item 13, fade of (2) with a rejected plate on every night: star normal there, found in {n["normal"]} of {reps}; the same plates on the wrong-date list, {n["wrong"]}; star faded there too, {n["faded"]}'); assert n['normal'] == 0 and n['wrong'] > .9 * reps and n['faded'] > .9 * reps


def against_v2(folder, seed, n=0):
    """Missing rows taken out: the same runs and the same fades as second_search.py, to the last digit"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import second_search as old
    t0 = time.time(); q = dict(stars=0, runs=0, with_fade=0, fades=0, discards=0, same_give_up=0, same_plain=0, differ_only_after_discard=0); S = star_list(folder + '/samples.csv')
    for x, code in enumerate(S.code[:n or None]):
        t = load(folder + '/tables', code); t = t[t.mag.notna()]; rng = np.random.default_rng([seed, x])
        if x % 2 and t.ok.any(): u = t[t.ok].jd; y = rng.choice([1, 3, 8]) * YEAR; t = plant(t, u.min() + rng.random() * max(0, np.ptp(u) - y), y, rng.choice([.7, 1., 1.5])); t = t[t.mag.notna()]
        opt = (float(rng.choice([.5, .7])), 0, False, least_days(rng.choice([0, .1]))); o = old.build_nights(t[t.ok]); N = build_nights(t); assert np.array_equal(o[0], N['T']) and np.array_equal(o[1], N['X']) and np.array_equal(o[2], N['B']), code
        ro, r = old.allowed(o, *opt), allowed(N, *opt); assert np.array_equal(ro, r[:, :3]), code
        po, bad = old.pick(o, ro); p, _, _, b = pick(N, r, opt[0], give_up=True); assert (po, bad) == (p, b), code
        p3 = pick(N, r, opt[0])[0]; same = p3 == po; assert same or bad, code; assert all(old.describe(*o[:3], i, j) == describe(N['T'], N['X'], N['B'], i, j) for i, j in po)
        q['stars'] += 1; q['runs'] += len(r); q['with_fade'] += bool(po); q['fades'] += len(po); q['discards'] += bad > 0; q['same_give_up'] += 1; q['same_plain'] += same; q['differ_only_after_discard'] += not same
    print(f'   (7) against version 2, no missing rows, {time.time() - t0:.0f} s:', q)


def run_selftest(a):
    from fractions import Fraction as Fr
    rng = np.random.default_rng(a.seed); t0 = time.time(); hit = runs = fails = moved = 0
    needed = lost = often = cancel = 0
    for c in range(a.n or 300):
        n = int(rng.integers(60, 110)); span = rng.choice([1500, 3000, 9000]); jd = np.sort(rng.uniform(2.42e6, 2.42e6 + span, n)); k = rng.random(n) < .25; jd[1:][k[1:]] = np.floor(jd[:-1][k[1:]]) + .3; jd = np.sort(jd); w = lambda p: rng.random(n) < p
        step = rng.choice([.001, .05, .25]); m = np.round((11 + rng.choice([.05, .1, .1, .2]) * rng.standard_normal(n)) / step) * step; s = rng.choice(['a', 'b', 'c', 'mc'], n, p=[.35, .35, .28, .02]); off = dict(zip(['a', 'b', 'c', 'mc'], rng.choice([0, 0, 0, .3], 4))); shift = np.array([off[q] for q in s]); m += shift
        for _ in range(int(rng.integers(1, 3))): u = jd[0] + rng.uniform(.05, .8) * span; one = rng.random() < .35; m[(jd > u) & (jd < u + rng.uniform(.08, .3) * span) & ((s == 'a') | (not one))] += rng.choice([.75, 1, 1.5, 2, 4, 4, -1])
        lim = np.round((11 + rng.choice([1., 1.4, 2.]) + .3 * rng.standard_normal(n)) / .05) * .05 + shift; d = pd.DataFrame(dict(jd=jd, night=np.floor(jd).astype(int), series=s, plate=rng.integers(1, rng.choice([25, 5000]), n), mag=np.round(m, 3), limit=np.round(lim, 2), c14=~w(.03), c15=~w(.03), meteor=w(.02), wrong_date=w(.02)))
        d['mag'] = d.mag.mask((d.mag > d.limit) | w(rng.choice([0, .05, .15]))); d['limit'] = d.limit.mask(w(.03)); d['ok'] = d.mag.notna() & d.c14 & d.c15 & ~d.meteor & ~d.wrong_date & ~w(.03); hide = w(.5) & ~d.ok & d.mag.notna(); d['mag'] = d.mag.mask(hide, d.mag + rng.choice([0, 3]))
        o = dict(min_depth=float(rng.choice([.5, .7])), qmode=int(rng.integers(3)), one_sided=bool(rng.random() < .25), min_days=float(rng.choice([180, 180, 730.5]))); margin, level, up = float(rng.choice([.3, .7])), float(rng.choice([2, 10, 25, 50])), bool(rng.random() < .3)
        no = lambda v: None if v != v else v; rows = [(q.jd, q.night, q.series, q.plate, no(q.mag), no(q.limit), q.ok, q.c14 and q.c15 and not q.meteor and not q.wrong_date, q.wrong_date) for q in d.itertuples()]
        want, chosen, b1, bo, b2 = slow(rows, margin=margin, level=level, give_up=up, **o); Z = []; N = build_nights(d, Z, margin); got = allowed(N, **o)
        assert sorted((int(i), int(j), Fr(int(x), U), Fr(int(y), U)) for i, j, x, y in got) == sorted(want), f'case {c}: fast and slow differ'
        p = pick(N, got, o['min_depth'], level, up); assert p == (chosen, b1, bo, b2), f'case {c}: chosen fades differ'; hit += bool(chosen); runs += len(want); fails += b2 > 0; lost += b1 > 0; often += bo > 0; cancel += len(build_nights(d.assign(wrong_date=d.wrong_date | (~d.ok & d.mag.notna())), None, margin)['X']) > len(N['X']); moved += sum(z['shift'] == z['shift'] for z in Z) > 1; needed += any(more(N, i, j, o['min_depth'])['lower_bound'] for i, j in chosen)
    print(f'brute force: {a.n or 300} made-up stars, all identical; {moved} had shifted cameras, {hit} had fades ({needed} needing missing nights; {runs} allowed runs), {lost} had a run turned away by the chance rule, {often} by the 10% rule, {fails} by the second camera; {cancel} lost missing nights to a rejected plate; {time.time() - t0:.0f} s')
    print('behaviors:'); scenarios(a.seed)
    if a.standins: against_v2(a.standins, a.seed, a.n_standins)
    A = pd.DataFrame(dict(code=['p', 'p', 'q', 'r', 's'], start=[1900., 1920, 1930, 1940, 1950], end=[1905., 1922, 1931, 1945, 1951], depth=[1., .6, .7, .8, .9], nights=[9, 8, 7, 6, 5]))
    C = A.copy(); C.loc[2, 'depth'] = .9; C.loc[3, 'end'] = 1943; C.loc[4, 'code'] = 't'; jd = C.assign(start=(C.start - 2000) * YEAR + 2451545, end=(C.end - 2000) * YEAR + 2451545); jd.to_csv('/dev/shm/_second_search3_test.csv', index=False)
    C = read_events('/dev/shm/_second_search3_test.csv'); os.remove('/dev/shm/_second_search3_test.csv')
    assert compare_events(A, C).verdict.tolist() == ['same', 'same', 'same dates, other depth or nights', 'overlap, other dates', 'only here', 'only there'] and (compare_events(A, A).verdict == 'same').all(); print('comparison mode: ok')
    y = np.arange(12.) * 100; assert periodic(y, [(0, 1), (3, 4), (6, 7)]) and not periodic(y, [(0, 1), (2, 3), (6, 7)]) and not periodic(y, [(0, 1), (3, 4)]) and not periodic(y, [(0, 1), (3, 4), (6, 7), (8, 9)]); print('periodic flag: ok')
    assert [least_days(v) for v in (.0799, .08, np.nan)] == [180, 730.5, 180]
    g = argparse.Namespace(groups=[.7, .77, 2.22], min_depth=.5); assert [least_depth(g, v) for v in (.0799, .08, .15, .1501, np.nan)] == [.7, .77, .77, 2.22, .7]; print('scatter groups: ok')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0]); sub = p.add_subparsers(dest='mode', required=True)
    for name in ('search', 'plant'):
        q = sub.add_parser(name); q.add_argument('--samples', required=True); q.add_argument('--tables', required=True); q.add_argument('--out', required=True); q.add_argument('--n', type=int, default=0, help='only the first n stars')
        q.add_argument('--min-depth', type=float, default=MARGIN); q.add_argument('--margin', type=float, default=MARGIN); q.add_argument('--groups', type=float, nargs=3, metavar=('UNDER_0.08', 'TO_0.15', 'OVER_0.15'), help='least depth by scatter group; needs --key'); q.add_argument('--level', type=float, default=LEVEL, help='G'); q.add_argument('--quarter', choices=list(QM), default='ceil'); q.add_argument('--key', help='file with columns code, amp'); q.add_argument('--one-sided-flanks', action='store_true')
        if name == 'search': q.add_argument('--stars-out'); q.add_argument('--cameras-out'); q.add_argument('--bright-out')
        else: q.add_argument('--reps', type=int, default=1); q.add_argument('--seed', type=int, default=1); q.add_argument('--depths', type=float, nargs='+', default=DEPTHS); q.add_argument('--lengths', type=float, nargs='+', default=LENGTHS); q.add_argument('--by', nargs='+', help='columns of samples.csv to split the catch rate by')
    q = sub.add_parser('compare'); q.add_argument('here'); q.add_argument('there'); q.add_argument('--stars'); q.add_argument('--out'); q.add_argument('--days', type=float, default=2); q.add_argument('--dmag', type=float, default=.005); q.add_argument('--show', type=int, default=40)
    q = sub.add_parser('standin'); q.add_argument('files'); q.add_argument('--out', required=True); q.add_argument('--n', type=int, default=0)
    q = sub.add_parser('selftest'); q.add_argument('--n', type=int, default=0); q.add_argument('--seed', type=int, default=1); q.add_argument('--standins'); q.add_argument('--n-standins', type=int, default=0)
    a = p.parse_args(); dict(search=run_search, plant=run_plant, compare=run_compare, standin=run_standin, selftest=run_selftest)[a.mode](a)
