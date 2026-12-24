"""Second, independent fade search, written only from the plan (version 2) and the stage-2 rules,
including "Fixes after a hostile review of the code" (items 2, 3 and 5)
and "Camera zero points, corrected again".
It exists to be compared with the first program, so it shares no code with it and was written without reading it.

  python3 -I second_search.py search   --samples samples.csv --tables tables --key samples_key.csv --out events2.csv
                                       [--stars-out stars2.csv] [--cameras-out cameras2.csv]
  python3 -I second_search.py plant    --samples samples.csv --tables tables --key samples_key.csv --out planted2.csv [--reps 1] [--seed 1]
  python3 -I second_search.py compare  events2.csv other_events.csv [--stars stars2.csv] [--out diff.csv]
  python3 -I second_search.py standin  'folder/*.json.gz' --out scratch_folder [--n 2000]   (raw rows -> tables + samples.csv)
  python3 -I second_search.py selftest

HOW THE PLAN WAS READ (each can be changed on the command line where a flag is named)
 R1  Camera = the series column. A camera with under 20 ok plates is dropped first and takes no part in anything.
 R2  The camera with most plates (ties: alphabetical) never moves. The others, most plates first (ties: alphabetical), are
     each moved by minus the median of (plate - plain median of its neighbors); neighbors = plates of all other kept
     cameras within 200 days, 200 included, at least 5 of them. A camera with under 20 plates that have neighbors stays
     put, but still serves as a neighbor. Magnitudes are updated after each camera; 5 passes through the list.
 R3  Night = the night column. Its magnitude is the plain median of its shifted plates, all cameras together (mean of the
     middle two when even). Its time is the mean jd of its plates. It counts for every camera that contributed to it.
 R4  Run = consecutive usable nights. Length = last night's time - first night's time, 180 days to 25 x 365.25 days,
     both ends included. For a star with amp >= 0.08 the least length is 2 x 365.25 days, applied while searching, so a
     shorter run is never a candidate. No largest gap is imposed inside a run or between a run and its flanks.
 R5  "All the star's other nights" = every night outside the run, flanks and other fades included. Base = their median.
 R6  Scatter = 1.4826 x median |night - base| over those same other nights.
 R7  Depth = median of the nights inside - base; must be >= 0.5 (--min-depth) and >= 3 x scatter. Raising the threshold
     raises only the 0.5.
 R8  Brightest quarter = the ceil(n/4) brightest nights inside (--quarter floor|round); THEIR MEDIAN must be >= 0.25
     fainter than base.
 R9  Flanks = the 5 nights just before and the 5 just after, however far away in time; both must exist; each median
     within 0.25 of base in either direction, 0.25 itself allowed. (--one-sided-flanks: only faintness is limited.)
 R10 Deepest = largest depth; ties go to more nights, then to the earlier start.
 R11 Up to 8 fades: take the deepest allowed run, then the next deepest that shares no night with those taken, and so on.
     Base and scatter of each are always from all nights outside that one run.
 R12 Periodic: the star has three or more reported fades and every spacing between midpoints of neighbors in time is within
     10% of the mean spacing. A gap of two cycles doesn't fit. The star is flagged in both outputs, not deleted.
 R15 Second camera: of the plates on the run's nights (shifted magnitudes, plates not nights), the camera with most plates
     is left out; median of the rest - base must be >= depth / 2. If cameras tie for most, it must hold leaving out each.
 R16 A fade failing R15 is discarded, and the search goes on among runs that share no night with it. A run may not jump
     over it. It doesn't use up one of the 8.
 R13 Planted fade: a flat drop added to every ok plate inside a window [t, t + length]; t uniform so the window fits
     between the first and last ok plate; plates then fainter than their own limit are lost; zero points and nights are
     then made again. A star whose record is shorter than the window counts as a miss.
 R14 Caught = any reported fade (up to 8) shares time with the window (loose), or shares at least half of the longer of
     the two (strict). Both are given, and also how often the unplanted star already has a fade there.

Magnitudes are whole numbers of 2^-20 thousandths. Each camera shift is rounded to 2^-16 of a thousandth (repeated halving
would otherwise never end); every median, MAD and limit after that is exact, with no rounding slack."""
import argparse, glob, gzip, io, json, os, sys, time
import numpy as np, pandas as pd
from numba import njit

U, FINE = 1000 << 20, 16      # integer units per magnitude; shifts are rounded to multiples of FINE
YEAR, DAYS_MIN, DAYS_MAX = 365.25, 180.0, 25 * 365.25
DEPTHS, LENGTHS = (.5, 1., 2.), (.5, 1., 3., 8., 15.)
KEEP = 8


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


def build_nights(t, cameras=None):
    """t: usable rows with jd, night, series, mag. Returns T night time, X integer magnitude, B camera bit mask, and
    F first plate of each night, M plate magnitude, C plate camera."""
    t = t[t.mag.notna()].sort_values('jd', kind='stable'); z = np.empty(0, np.int64); none = (np.empty(0), z, z.astype(np.uint64), z, z, z); t = t[t.groupby('series').series.transform('size') >= 20]
    if not len(t): return none
    cam, names = pd.factorize(t.series.astype(str), sort=True); cam = cam.astype(np.int64); n = np.bincount(cam); turn = np.argsort(-n, kind='stable')
    if len(names) > 64: raise ValueError('more than 64 cameras')
    raw = np.rint(t.mag.values * 1000).astype(np.int64) * (U // 1000); m = raw.copy(); jd, night = t.jd.values.astype(float), t.night.values.astype(np.int64); count = _align(jd, m, cam, turn)
    if cameras is not None:
        for q, c in enumerate(turn): cameras.append(dict(series=names[c], plates=int(n[c]), counting=int(count[q]), reference=q == 0, shift=(m - raw)[cam == c][0] / U if q == 0 or count[q] >= 20 else np.nan))
    o = np.lexsort((m, night)); m, jd, night, cam = m[o], jd[o], night[o], cam[o]
    first = np.flatnonzero(np.r_[True, night[1:] != night[:-1]]); size = np.diff(np.r_[first, len(m)])
    s = m[first + (size - 1) // 2] + m[first + size // 2]; assert (s % 2 == 0).all()
    bits = np.bitwise_or.reduceat(np.left_shift(np.uint64(1), cam.astype(np.uint64)), first)
    return np.add.reduceat(jd, first) / size, s // 2, bits, np.r_[first, len(m)], m, cam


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
            out.append((i, j, depth))
    return out


QM = dict(ceil=0, floor=1, round=2)


def describe(T, X, B, i, j, qmode=0):
    """Plain recomputation of one run's numbers, used for the report."""
    ins = np.sort(X[i:j + 1]); oth = np.r_[X[:i], X[j + 1:]]; base = np.median(oth); k = len(ins); q = [-(-k // 4), k // 4, (k + 2) // 4][qmode]
    return dict(start=round(float(to_year(T[i])), 4), end=round(float(to_year(T[j])), 4), depth=round((np.median(ins) - base) / U, 5), nights=k, base=round(base / U, 5), scatter=round(1.4826 * np.median(abs(oth - base)) / U, 5),
                cameras=bin(int(np.bitwise_or.reduce(B[i:j + 1]))).count('1'), quarter=round((np.median(ins[:q]) - base) / U, 5), before=round((np.median(X[i - 5:i]) - base) / U, 5), after=round((np.median(X[j + 1:j + 6]) - base) / U, 5), start_jd=round(T[i], 5), end_jd=round(T[j], 5), years=round((T[j] - T[i]) / YEAR, 4))


def allowed(N, min_depth=.5, qmode=0, one_sided=False, min_days=DAYS_MIN):
    T, X, B = N[:3]
    if len(X) < 15: return np.empty((0, 3), np.int64)
    order = np.argsort(X, kind='stable'); rank = np.empty(len(X), np.int64); rank[order] = np.arange(len(X))
    r = _search(T, X, B, X[order], order.astype(np.int64), rank, int(np.ceil(round(min_depth * U, 6))), qmode, one_sided, min_days)
    return np.array(r, np.int64).reshape(-1, 3)


@njit(cache=True)
def _second_camera(X, F, M, C, i, j, depth):
    o = np.sort(np.concatenate((X[:i], X[j + 1:]))); base = (o[(len(o) - 1) // 2] + o[len(o) // 2]) // 2
    c = C[F[i]:F[j + 1]]; m = M[F[i]:F[j + 1]]; n = np.bincount(c)
    for a in np.flatnonzero(n == n.max()):
        r = np.sort(m[c != a])
        if len(r) == 0 or 2 * ((r[(len(r) - 1) // 2] + r[len(r) // 2]) // 2 - base) < depth: return False
    return True


def pick(N, runs, keep=KEEP):
    """deepest first, no shared nights, each confirmed by a second camera; returns the fades and how many were discarded"""
    got = []; bad = 0; r = runs[np.lexsort((runs[:, 0], -(runs[:, 1] - runs[:, 0]), -runs[:, 2]))]
    while len(r) and len(got) < keep:
        i, j, d = r[0]
        if _second_camera(N[1], *N[3:], i, j, d): got.append((int(i), int(j)))
        else: bad += 1
        r = r[(r[:, 1] < i) | (r[:, 0] > j)]
    return got, bad


def periodic(T, runs):
    d = np.diff(np.sort([(T[i] + T[j]) / 2 for i, j in runs]))
    return len(d) >= 2 and bool((abs(d - d.mean()) <= .1 * d.mean()).all())


# ---------------------------------------------------------------- input
def star_list(path): return pd.read_csv(path, dtype={'code': str}).drop_duplicates('code').reset_index(drop=True)


def load(folder, code):
    if str(code).startswith('CHK_'): raise ValueError('check stars stay closed')
    t = pd.read_csv(f'{folder}/{code}.csv.gz', usecols=['jd', 'night', 'series', 'mag', 'limit', 'ok'], dtype={'series': str, 'ok': str}, keep_default_na=True)
    return t[t.ok == 'True']


def codes_with_tables(a):
    S = star_list(a.samples)
    if a.n: S = S.head(a.n)
    k = S.code.map(lambda c: not c.startswith('CHK_') and os.path.exists(f'{a.tables}/{c}.csv.gz'))
    amp = pd.read_csv(a.key, dtype={'code': str}).drop_duplicates('code').set_index('code').amp if a.key else pd.Series(dtype=float); S['amp_'] = S.code.map(amp).astype(float)
    print('no --key given: least length is 180 days for every star' if not a.key else f'amp >= 0.08 (2-year minimum): {(S.amp_[k] >= .08).sum()} stars; amp missing (180 days used): {S.amp_[k].isna().sum()}')
    if (~k).any(): print(f'{(~k).sum()} listed stars have no table or are check stars: skipped')
    return S[k]


def least_days(amp): return 2 * YEAR if amp >= .08 else DAYS_MIN


def run_search(a):
    t0 = time.time(); E, Q = [], []; opt = (a.min_depth, QM[a.quarter], a.one_sided_flanks)
    Z = []
    for code, amp in codes_with_tables(a)[['code', 'amp_']].itertuples(index=False):
        g = load(a.tables, code); cams = []; N = build_nights(g, cams); T, X, B = N[:3]; r = allowed(N, *opt, least_days(amp)); p, bad = pick(N, r); per = periodic(T, p); Z += [dict(code=code, **c) for c in cams]
        Q.append(dict(code=code, amp=amp, plates=len(g), nights=len(X), allowed_runs=len(r), one_camera_discards=bad, fades=len(p), periodic=per))
        for k, (i, j) in enumerate(p): E.append(dict(code=code, order=k + 1, **describe(T, X, B, i, j, opt[1]), periodic=per))
    E = pd.DataFrame(E, columns=['code', 'order', 'start', 'end', 'depth', 'nights', 'base', 'scatter', 'cameras', 'quarter', 'before', 'after', 'start_jd', 'end_jd', 'years', 'periodic']); Q = pd.DataFrame(Q); E.to_csv(a.out, index=False)
    if a.stars_out: Q.to_csv(a.stars_out, index=False)
    if a.cameras_out: pd.DataFrame(Z).to_csv(a.cameras_out, index=False)
    print(f'{len(Q)} stars, median {Q.nights.median():.0f} and most {Q.nights.max()} nights, {time.time() - t0:.0f} s; {(Q.fades > 0).sum()} stars with a fade ({Q.periodic.sum()} flagged periodic), {len(E)} fades')


# ---------------------------------------------------------------- (c) planted fades
def plant(g, t0, days, depth):
    m = g.mag + depth * g.jd.between(t0, t0 + days); return g.assign(mag=m)[~(m > g.limit)]


def shares(T, p, t0, t1):
    loose = strict = False
    for i, j in p:
        s = min(T[j], t1) - max(T[i], t0)
        if s > 0: loose = True; strict |= s >= .5 * max(T[j] - T[i], t1 - t0)
    return loose, strict


def run_plant(a):
    c0 = time.time(); S = codes_with_tables(a); opt = (a.min_depth, QM[a.quarter], a.one_sided_flanks); out = []
    for code, amp in S[['code', 'amp_']].itertuples(index=False):
        g = load(a.tables, code); rng = np.random.default_rng([a.seed, *code.encode()])
        N = build_nights(g); T0 = N[0]; p0 = pick(N, allowed(N, *opt, least_days(amp)))[0]
        for depth in a.depths:
            for yrs in a.lengths:
                for rep in range(a.reps):
                    u = rng.random(); room = np.ptp(g.jd.values) - yrs * YEAR if len(g) else -1; q = dict(code=code, depth=depth, years=yrs, rep=rep, caught=False, strict=False, already=False, start=np.nan)
                    if room >= 0:
                        t0 = g.jd.min() + u * room; t1 = t0 + yrs * YEAR; N = build_nights(plant(g, t0, yrs * YEAR, depth))
                        q['caught'], q['strict'] = shares(N[0], pick(N, allowed(N, *opt, least_days(amp)))[0], t0, t1); q['already'] = shares(T0, p0, t0, t1)[0]; q['start'] = round(float(to_year(t0)), 4)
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
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import measure
    R = measure.rules(); os.makedirs(a.out + '/tables', exist_ok=True); S = []; F = sorted(glob.glob(a.files)); F = F[::max(1, len(F) // a.n)][:a.n] if a.n else F
    for f in F:
        code = os.path.basename(f).split('.json')[0]
        if code.startswith('CHK_'): continue
        x = pd.read_csv(io.StringIO('\n'.join(json.load(gzip.open(f)))), dtype={'series': str}, low_memory=False); ra, dec = float(x.ra_deg.median()), float(x.dec_deg.median())
        t = measure.table(x, ra, dec, {}, R); t['ok'] = t.pass_std & t.c14; t.to_csv(f'{a.out}/tables/{code}.csv.gz', index=False); S.append(dict(code=code, ra=ra, dec=dec))
    pd.DataFrame(S).to_csv(a.out + '/samples.csv', index=False); print('stand-in tables', len(S))


# ---------------------------------------------------------------- tests on made-up curves
def slow(rows, min_depth=.5, qmode=0, one_sided=False, min_days=180):
    """The definition written out with exact fractions, from raw rows to final fades. Shares nothing with the fast code."""
    from fractions import Fraction as Fr
    def med(v): v = sorted(v); n = len(v); return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
    rows = [[jd, nt, s, Fr(round(m * 1000), 1000)] for jd, nt, s, m in rows]; size = {r[2]: sum(q[2] == r[2] for q in rows) for r in rows}
    rows = [r for r in rows if size[r[2]] >= 20]; turn = sorted({r[2] for r in rows}, key=lambda c: (-size[c], c))
    for c in turn[1:] * 5:
        dif = []
        for r in rows:
            near = [q[3] for q in rows if q[2] != c and abs(q[0] - r[0]) <= 200]
            if r[2] == c and len(near) >= 5: dif.append(r[3] - med(near))
        if len(dif) >= 20:
            move = Fr((med(dif) * 1000 * 2**16 + Fr(1, 2)).__floor__(), 1000 * 2**16)
            for r in rows: r[3] -= move * (r[2] == c)
    by = {}
    for jd, nt, s, m in rows: by.setdefault(nt, []).append((jd, s, m))
    N = [(sum(p[0] for p in v) / len(v), med([p[2] for p in v]), v) for _, v in sorted(by.items())]; out = []; lim, half = Fr(1, 4), Fr(str(min_depth)); normal = {}
    for i in range(len(N)):
        for j in range(i, len(N)):
            run, rest = N[i:j + 1], N[:i] + N[j + 1:]; days = run[-1][0] - run[0][0]
            if i < 5 or len(N) - 1 - j < 5 or len(run) < 5 or not min_days <= days <= 9131.25 or len({p[1] for r in run for p in r[2]}) < 2: continue
            base = med([r[1] for r in rest]); mad = med([abs(r[1] - base) for r in rest]); inn = sorted(r[1] for r in run); depth = med(inn) - base; k = len(run)
            q = med(inn[:[-(-k // 4), k // 4, int(k / 4 + .5)][qmode]]) - base; fl = [med([r[1] for r in N[i - 5:i]]) - base, med([r[1] for r in N[j + 1:j + 6]]) - base]
            if depth >= half and depth >= 3 * Fr('1.4826') * mad and q >= lim and all((v if one_sided else abs(v)) <= lim for v in fl): out.append((i, j, depth)); normal[i, j] = base
    left = sorted(out, key=lambda r: (-r[2], -(r[1] - r[0]), r[0])); got = []; bad = 0
    while left and len(got) < 8:
        i, j, depth = left.pop(0); pl = [p for r in N[i:j + 1] for p in r[2]]; names = [p[1] for p in pl]; most = max(names.count(c) for c in set(names))
        good = all(med([p[2] for p in pl if p[1] != c]) - normal[i, j] >= depth / 2 for c in set(names) if names.count(c) == most)
        if good: got.append((i, j))
        else: bad += 1
        left = [r for r in left if r[1] < i or r[0] > j]
    return out, got, bad


def run_selftest(a):
    from fractions import Fraction as Fr
    rng = np.random.default_rng(a.seed); t0 = time.time(); hit = runs = fails = moved = 0
    for c in range(a.n or 300):
        n = int(rng.integers(60, 130)); span = rng.choice([1500, 3000, 9000]); jd = np.sort(rng.uniform(2.42e6, 2.42e6 + span, n)); k = rng.random(n) < .25; jd[1:][k[1:]] = np.floor(jd[:-1][k[1:]]) + .3; jd = np.sort(jd)
        step = rng.choice([.001, .05, .25]); m = np.round((11 + rng.choice([.05, .1, .3]) * rng.standard_normal(n)) / step) * step; s = rng.choice(['a', 'b', 'c', 'mc'], n, p=[.4, .3, .2, .1]); off = dict(zip(['a', 'b', 'c', 'mc'], rng.choice([0, 0, .2, .4], 4))); m += [off[q] for q in s]
        for _ in range(int(rng.integers(0, 4))): u = jd[0] + rng.random() * span; one = rng.random() < .3; m[(jd > u) & (jd < u + rng.uniform(.07, .35) * span) & ((s == 'a') | (not one))] += rng.choice([.5, .75, 1, 2, -1])
        d = pd.DataFrame(dict(jd=jd, night=np.floor(jd).astype(int), series=s, mag=np.round(m, 3))); opt = dict(min_depth=float(rng.choice([.5, .5, .7])), qmode=int(rng.integers(3)), one_sided=bool(rng.random() < .25), min_days=float(rng.choice([180, 180, 730.5])))
        want, chosen, bad = slow(d.values.tolist(), **opt); Z = []; N = build_nights(d, Z); got = allowed(N, **opt)
        assert sorted((int(i), int(j), Fr(int(x), U)) for i, j, x in got) == sorted(want), f'case {c}: fast and slow differ'
        assert pick(N, got) == (chosen, bad), f'case {c}: chosen fades differ'; hit += bool(chosen); runs += len(want); fails += bad > 0; moved += sum(z['shift'] == z['shift'] for z in Z) > 1
    print(f'brute force: {a.n or 300} made-up stars, all identical; {moved} had shifted cameras, {hit} had fades ({runs} allowed runs), {fails} had a fade discarded by the second-camera rule; {time.time() - t0:.0f} s')
    A = pd.DataFrame(dict(code=['p', 'p', 'q', 'r', 's'], start=[1900., 1920, 1930, 1940, 1950], end=[1905., 1922, 1931, 1945, 1951], depth=[1., .6, .7, .8, .9], nights=[9, 8, 7, 6, 5]))
    C = A.copy(); C.loc[2, 'depth'] = .9; C.loc[3, 'end'] = 1943; C.loc[4, 'code'] = 't'; jd = C.assign(start=(C.start - 2000) * YEAR + 2451545, end=(C.end - 2000) * YEAR + 2451545); jd.to_csv('/dev/shm/_second_search_test.csv', index=False)
    C = read_events('/dev/shm/_second_search_test.csv'); os.remove('/dev/shm/_second_search_test.csv')
    assert compare_events(A, C).verdict.tolist() == ['same', 'same', 'same dates, other depth or nights', 'overlap, other dates', 'only here', 'only there'] and (compare_events(A, A).verdict == 'same').all(); print('comparison mode: ok')
    y = np.arange(12.) * 100; assert periodic(y, [(0, 1), (3, 4), (6, 7)]) and not periodic(y, [(0, 1), (2, 3), (6, 7)]) and not periodic(y, [(0, 1), (3, 4)]) and not periodic(y, [(0, 1), (3, 4), (6, 7), (8, 9)]); print('periodic flag: ok')
    assert [least_days(v) for v in (.0799, .08, np.nan)] == [180, 730.5, 180]


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0]); sub = p.add_subparsers(dest='mode', required=True)
    for name in ('search', 'plant'):
        q = sub.add_parser(name); q.add_argument('--samples', required=True); q.add_argument('--tables', required=True); q.add_argument('--out', required=True); q.add_argument('--n', type=int, default=0, help='only the first n stars')
        q.add_argument('--min-depth', type=float, default=.5); q.add_argument('--quarter', choices=list(QM), default='ceil'); q.add_argument('--key', help='file with columns code, amp'); q.add_argument('--one-sided-flanks', action='store_true')
        if name == 'search': q.add_argument('--stars-out'); q.add_argument('--cameras-out')
        else: q.add_argument('--reps', type=int, default=1); q.add_argument('--seed', type=int, default=1); q.add_argument('--depths', type=float, nargs='+', default=DEPTHS); q.add_argument('--lengths', type=float, nargs='+', default=LENGTHS); q.add_argument('--by', nargs='+', help='columns of samples.csv to split the catch rate by')
    q = sub.add_parser('compare'); q.add_argument('here'); q.add_argument('there'); q.add_argument('--stars'); q.add_argument('--out'); q.add_argument('--days', type=float, default=2); q.add_argument('--dmag', type=float, default=.005); q.add_argument('--show', type=int, default=40)
    q = sub.add_parser('standin'); q.add_argument('files'); q.add_argument('--out', required=True); q.add_argument('--n', type=int, default=0)
    q = sub.add_parser('selftest'); q.add_argument('--n', type=int, default=0); q.add_argument('--seed', type=int, default=1)
    a = p.parse_args(); dict(search=run_search, plant=run_plant, compare=run_compare, standin=run_standin, selftest=run_selftest)[a.mode](a)
