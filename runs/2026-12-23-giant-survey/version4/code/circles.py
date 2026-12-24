"""Catalog circles for the neighbors of version 4: which positions to ask DASCH about so that a target's neighbors are settled with the fewest requests, shared between targets that lie close together.
Circles have a radius of 850 arcsec, the largest used so far (larger ones were refused). patterns.json holds, for each number of circles, an arrangement around a first one at the target that covers the largest disk."""
import json, os
import numpy as np, pandas as pd
import neighbors4 as N
H = os.path.dirname(os.path.abspath(__file__)); CONE = 850.; SAFE = 5.; FULL = N.RADIUS * 3600 + N.BLEND + SAFE      # arcsec. FULL: the disk that settles every star
def plane(ra0, dec0, ra, dec):
    """offsets from a target in arcsec, east and north; distances from the target are exact"""
    a, d, d0 = np.radians(np.asarray(ra, float) - ra0), np.radians(np.asarray(dec, float)), np.radians(dec0); r = np.radians(N.apart(N.xyz(ra, dec), N.xyz(ra0, dec0))) * 206264.806; b = np.arctan2(np.sin(a) * np.cos(d), np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a)); return np.stack([r * np.sin(b), r * np.cos(b)], -1)
def sky(ra0, dec0, xy):
    """the reverse, rounded as the files are named"""
    r, b, y = np.hypot(*xy.T) / 206264.806, np.arctan2(xy[:, 0], xy[:, 1]), np.radians(dec0); p = np.arcsin(np.sin(y) * np.cos(r) + np.cos(y) * np.sin(r) * np.cos(b)); return np.stack([np.round((ra0 + np.degrees(np.arctan2(np.sin(b) * np.sin(r) * np.cos(y), np.cos(r) - np.sin(y) * np.sin(p)))) % 360, 4) % 360, np.round(np.degrees(p), 4)], -1)
def reach(c, r=CONE - 1):
    """radius of the largest disk around (0, 0) that circles of radius r centered at c cover without a gap: the distance to the nearest point of their edges that no other circle covers"""
    c = np.asarray(c, float).reshape(-1, 2); d = np.hypot(*c.T)
    if not len(c) or d.min() >= r: return 0.
    u = np.where(d[:, None] > 1e-9, c / np.maximum(d, 1e-9)[:, None], [1., 0.]); p = [c - r * u]; o = [np.stack([np.arange(len(c))] * 2, 1)]; i, j = np.triu_indices(len(c), 1); v = c[j] - c[i]; h = np.hypot(*v.T); k = (h < 2 * r) & (h > 1e-9); i, j, v, h = i[k], j[k], v[k], h[k]
    if len(i): m = (c[i] + c[j]) / 2; t = np.sqrt(r * r - h * h / 4)[:, None] * np.stack([-v[:, 1], v[:, 0]], -1) / h[:, None]; p += [m + t, m - t]; o += [np.stack([i, j], 1)] * 2
    p, o = np.concatenate(p), np.concatenate(o); s = np.hypot(p[:, None, 0] - c[None, :, 0], p[:, None, 1] - c[None, :, 1]) < r - 1e-6; s[np.arange(len(p)), o[:, 0]] = s[np.arange(len(p)), o[:, 1]] = False; e = np.hypot(*p.T)[~s.any(1)]; return float(e.min()) if len(e) else np.inf
PLAN = CONE - 4      # circles are placed as if 3 arcsec smaller than they are counted, so that rounded centers leave no slits
PATTERNS = [(p['n'], p['covers'] * PLAN, np.array(p['centers']) * PLAN) for p in json.load(open(H + '/patterns.json'))]
def extra(have, R):
    """fewest new circles that, with those at hand (have: centers around the target), cover the disk of radius R. Tries the smallest arrangement that is large enough and the next, turned 12 ways, and drops every circle that isn't needed."""
    have = np.asarray(have, float).reshape(-1, 2); best = None
    if reach(have, PLAN) >= R: return np.zeros((0, 2))
    for _, cover, c in [p for p in PATTERNS if p[1] >= R - 1e-6][:2]:
        for a in np.arange(12) * np.pi / 6 if len(have) else [0.]:
            x = c @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]); keep = np.ones(len(x), bool)
            for i in np.argsort([np.hypot(*(have - q).T).min() if len(have) else 0 for q in x]):
                keep[i] = False
                if reach(np.concatenate([have, x[keep]]), PLAN) < R: keep[i] = True
            if best is None or keep.sum() < len(best): best = x[keep]
    return best
def step(q, xy, cat, want):
    """One target. xy: centers of the circles at hand around it; cat: their stars. Returns (neighbors, None) if they are settled, else (None, radius to cover next, arcsec).
    Settled: a star not yet seen lies beyond the covered radius less the 60 arcsec that the companion check needs, so its score is above that distance / 0.5 degree; if enough stars score below, none can be displaced."""
    c = reach(xy); d = (min(c, FULL) - N.BLEND - SAFE) / 3600
    if d <= 0: return None, PLAN - 1
    r = N.pick(q.ra, q.dec, q.stdmag, cat, want=10 ** 6); r = r[r.distance_deg <= d]; s = d / N.WD
    if c >= FULL - 1: return r.head(want).reset_index(drop=True), None
    if (r.score <= s).sum() >= want: return r.head(want).reset_index(drop=True), None
    far = lambda s: s * N.WD * 3600 + N.BLEND + SAFE + 4; guess = far(s * (want / max((r.score <= s).sum(), .5)) ** (1 / 3) * 1.05); bound = far(r.score.iloc[want - 1]) if len(r) >= want else FULL
    return None, min(FULL, max(bound, c + 5), max(guess, c + 100))
class Pool:
    """circles at hand. read(ra, dec) gives the stars of one"""
    def __init__(s, centers, read): s.c = [tuple(x) for x in centers]; s.read = read; s.v = N.xyz(*np.array(s.c).T) if s.c else np.zeros((0, 3))
    def add(s, new):
        if not len(new): return
        s.c += [tuple(x) for x in new]; s.v = np.concatenate([s.v, N.xyz(*np.array(new, float).reshape(-1, 2).T)])
    def near(s, q): return [s.c[i] for i in np.flatnonzero(N.apart(s.v, N.xyz(q.ra, q.dec)) * 3600 < FULL + CONE)] if s.c else []
def round_(T, pool, want=N.WANT):
    """one look at all targets: the neighbors of those that are settled, and the circles to ask for next. A circle asked for one target counts for the next one too."""
    done, ask = {}, Pool([], None)
    for q in T.itertuples():
        near = pool.near(q); xy = plane(q.ra, q.dec, *np.array(near).T) if near else np.zeros((0, 2)); r, R = step(q, xy, pd.concat([pool.read(*c) for c in near]), want) if near else (None, PLAN - 1)
        if R is None: done[q.code] = r; continue
        soon = ask.near(q); have = np.concatenate([xy, plane(q.ra, q.dec, *np.array(soon).T)]) if soon else xy
        if R <= CONE and len(soon) and reach(have) > max(.6 * CONE, reach(xy) + 1): continue      # a circle just asked for another target comes this close: look again after it
        new = extra(have, R); len(new) and ask.add(sky(q.ra, q.dec, new))
    return done, ask.c

# ---------- what it will cost, before anything is asked ----------
def _clusters(T):
    """targets whose areas can touch"""
    v = N.xyz(T.ra, T.dec); left = set(range(len(T))); out = []
    while left:
        g, todo = set(), [left.pop()]
        while todo: i = todo.pop(); g.add(i); near = [j for j in np.flatnonzero(N.apart(v, v[i]) * 3600 < 2 * (FULL + CONE)) if j in left]; left -= set(near); todo += near
        out.append(sorted(g))
    return out
def _latitude(ra, dec): return np.abs(np.degrees(np.arcsin(np.clip(N.xyz(ra, dec) @ N.xyz(192.85948, 27.12825), -1, 1))))
def _made_sky(a):
    """one group of targets on a made-up sky: stars scattered at random as densely as in a finished field at a like distance from the Milky Way, then asked for round by round. Returns circles and light curves for each neighbor number."""
    T, F, seed, wants = a; r = np.random.default_rng(seed); area, mag, ap = F; W = (FULL + CONE + 60) / 3600; S = []; P = N.xyz(T.ra, T.dec); top = T.stdmag.max() + N.DMAG + N.BLEND_MAG; k = mag < top; mag, ap = mag[k], ap[k]
    for i, q in enumerate(T.itertuples()):
        n = r.poisson(len(mag) * np.pi * W * W / area); w = W * 3600 * np.sqrt(r.random(n)); f = r.random(n) * 2 * np.pi; t, y = w / 206264.806, np.radians(q.dec); d = np.arcsin(np.sin(y) * np.cos(t) + np.cos(y) * np.sin(t) * np.cos(f)); x = (q.ra + np.degrees(np.arctan2(np.sin(f) * np.sin(t) * np.cos(y), np.cos(t) - np.sin(y) * np.sin(d)))) % 360; d = np.degrees(d); j = r.integers(0, max(len(mag), 1), n)
        new = np.ones(n, bool)
        for p in P[:i]: new &= N.apart(N.xyz(x, d), p) > W       # that part of the sky has its stars already
        S.append(pd.DataFrame(dict(ref_text=[('APASS' if ap[m] else 'x') + f'{i}_{b}' for b, m in enumerate(j)], ref_number=0, gsc_bin_index=0, stdmag=mag[j], ra_deg=x, dec_deg=d))[new])
    S = pd.concat(S, ignore_index=True); v = N.xyz(S.ra_deg, S.dec_deg); out = []
    for want in wants:
        pool = Pool([], lambda ra, dec: S[N.apart(v, N.xyz(ra, dec)) * 3600 <= CONE]); got = {}; rest = T
        while len(rest):
            done, ask = round_(rest, pool, want); got.update(done); rest = rest[~rest.code.isin(got)]
            if len(rest) and not ask: raise RuntimeError('no progress')
            pool.add(ask)
        out.append((len(pool.c), len({n for x in got.values() for n in x.ref_text}), sum(len(x) for x in got.values())))
    return out
def project(T, catalog, wants=(6, 8, 10), tries=2, seed=4):
    """expected requests for each neighbor number: {want: [(circles, curves, neighbors) for each try]}"""
    import multiprocessing as mp
    F = []
    for f, x in catalog.groupby('field'):
        if len(x) < 1400: continue      # too small a patch to measure an area
        q = plane(x.ra_deg.iloc[0], x.dec_deg.iloc[0], x.ra_deg, x.dec_deg) / 180.; cells = len(np.unique(np.floor(q).astype(int), axis=0)) * .0025; x = x[x.stdmag.notna()]; F.append((_latitude(x.ra_deg.median(), x.dec_deg.median()), (cells, x.stdmag.values, x.ref_text.str.startswith('APASS').values)))
    b = np.array([f[0] for f in F]); r = np.random.default_rng(seed); G = _clusters(T); jobs = []
    for t in range(tries):
        for k, g in enumerate(G): x = T.iloc[g]; near = np.argsort(np.abs(b - _latitude(x.ra.iloc[0], x.dec.iloc[0])))[:5]; jobs.append((x, F[near[r.integers(5)]][1], [seed, t, k], wants))
    with mp.get_context('fork').Pool(2) as P: R = np.array(P.map(_made_sky, jobs, chunksize=4))
    n = len(G); return {w: [tuple(int(v) for v in R[t * n:(t + 1) * n, i].sum(0)) for t in range(tries)] for i, w in enumerate(wants)}, len(G), float(np.mean([_latitude(q.ra, q.dec) < b.min() for q in T.itertuples()]))
def everything(T):
    """the shared circles that settle every target whatever the stars turn out to be"""
    p = Pool([], None)
    for q in T.itertuples(): near = p.near(q); new = extra(plane(q.ra, q.dec, *np.array(near).T) if near else np.zeros((0, 2)), FULL); len(new) and p.add(sky(q.ra, q.dec, new))
    return p.c
