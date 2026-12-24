"""Neighbors for version 4 of the fade search (version4 design.md, items 1 and 2): which similar catalog stars stand beside a target, and what each of them says about a plate.
pick() sees only catalog values: the target's catalog position and blue magnitude, never its light curve. record() turns a neighbor's own light curve into one line per plate: expected or not, seen or not."""
import re
import numpy as np, pandas as pd
import fade3
WANT, RADIUS, DMAG, BLEND, BLEND_MAG = 10, .7, 1., 60., 2.      # how many; degrees; blue magnitudes; arcsec; a companion this much fainter or brighter spoils a neighbor
WD, WM = .5, .5                                     # weights of the score: degrees, magnitudes
OWN = .10                                           # a neighbor says nothing about a camera on which it is itself missed more often than this
SCATTER = .3                                        # a neighbor whose own detections scatter more than this (1.48 MAD, mag) is not used
COLS = ['ref_text', 'ref_number', 'gsc_bin_index', 'stdmag', 'ra_deg', 'dec_deg']

def xyz(ra, dec): a, d = np.radians(np.asarray(ra, float)), np.radians(np.asarray(dec, float)); return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], -1)
def apart(u, v): return np.degrees(2 * np.arcsin(np.minimum(np.sqrt(((u - v) ** 2).sum(-1)) / 2, 1)))
def pick(ra, dec, mag, cat, self_ref=None, want=WANT, have=None):
    """cat: catalog rows around the target. APASS stars only, within RADIUS and DMAG, more than BLEND from the target and with no catalog star of up to BLEND_MAG fainter within BLEND of them.
    The lowest scores are taken: root of the sum of squares of distance / 0.5 degree and magnitude difference / 0.5. have: names whose light curves exist (stand-ins only)."""
    c = cat.drop_duplicates('ref_text'); p = xyz(c.ra_deg.values, c.dec_deg.values); y = c.dec_deg.values.astype(float); m = c.stdmag.values.astype(float); d = apart(p, xyz(ra, dec))
    ok = c.ref_text.str.startswith('APASS').values & (np.abs(m - mag) <= DMAG) & (d <= RADIUS) & (d * 3600 > BLEND) & (c.ref_text.values != self_ref)
    if have is not None: ok &= c.ref_text.isin(have).values
    i = np.flatnonzero(ok); s = np.hypot(d[i] / WD, (m[i] - mag) / WM); out, score = [], []
    for k in np.argsort(s, kind='stable'):
        q = i[k]; near = np.flatnonzero(np.abs(y - y[q]) * 3600 <= BLEND); near = near[near != q]; near = near[apart(p[near], p[q]) * 3600 <= BLEND]
        if (m[near] < m[q] + BLEND_MAG).any(): continue
        out.append(q); score.append(s[k])
        if len(out) == want: break
    r = c.iloc[out][COLS].copy(); r['distance_deg'] = d[out].round(4); r['score'] = np.round(score, 4); return r.reset_index(drop=True)

LETTERS = {c: k for k, c in enumerate(' abcdefghijklmnopqrstuvwxyz0123456789_-.')}
def pid(series, plate):
    """One whole number per plate name, the same in every file. One-to-one by construction, and checked here (review R13): a series name is read as a number in base 40 (at most 6 of the characters a-z 0-9 _ - . and the empty place is 0),
    and a plate number must be under a thousand million. It is names that are one-to-one: the test's neutral codes may give one real plate several names, and each is then a plate of its own."""
    u, k = np.unique(np.asarray(series, str), return_inverse=True); c = np.zeros(len(u), np.int64); n = np.asarray(plate, np.int64)
    if len(n) and (n.min() < 0 or n.max() >= 10 ** 9): raise ValueError('plate number outside 0 to 999,999,999')
    for i, s in enumerate(u):
        if not re.fullmatch('[a-z0-9_.-]{1,6}', s): raise ValueError(f'series name {s!r} breaks the one-to-one plate number')
        for ch in s.ljust(6): c[i] = c[i] * 40 + LETTERS[ch]
    return c[k] * 10 ** 9 + n

def record(t):
    """t: the neighbor's measurement table (measure.table). Returns plates on which it was expected (the same rule that makes a target's row a missing row: limit at least 0.7 mag fainter than its own
    normal level, plate solved, color term in range, date right, camera with 20 or more detections of it) and whether it was seen there (any row of the plate with a magnitude, flagged or not).
    None if the star can't serve as a neighbor."""
    s = fade3.Star(fade3.usable(t)); z = s.level(s.mag)
    if z is None: return None
    det, miss, x, lim, normal, deep, sh, good = z; scatter = 1.4826 * np.median(np.abs(x[det] - np.median(x[det])))
    if scatter > SCATTER: return None
    shift = dict(zip(s.name, sh)); n = np.bincount(s.cam[det], minlength=s.nc); big = {c for c, k in zip(s.name, n) if k >= 20}
    p = pid(t.series.values, t.plate.values); seen = np.unique(p[t.mag.notna().values]); q = t.limit.notna() & t.c14.astype(bool) & t.c15.astype(bool) & ~t.meteor.astype(bool) & ~t.wrong_date.astype(bool) & t.series.isin(big)
    q &= (t.limit - t.series.map(shift).fillna(0) >= normal + fade3.MARGIN); q = t[q.values].assign(p=p[q.values]).drop_duplicates('p'); s_ = np.isin(q.p.values, seen)
    # cameras on which the neighbor itself is often missed say nothing
    r = pd.Series(~s_).groupby(q.series.values).agg(['sum', 'size']); a = r['sum'].sum() / max(r['size'].sum(), 1); bad = {c for c, k, m in zip(r.index, r['sum'], r['size']) if (k / m if m >= 20 else a) > OWN}
    k = ~q.series.isin(bad).values; o = np.argsort(q.p.values[k]); return dict(p=q.p.values[k][o].astype(np.int64), seen=s_[k][o], normal=float(normal), scatter=float(scatter))

def votes(plates, recs):
    """for each of the target's plates: how many neighbors were expected, and how many of them were seen"""
    e, g = np.zeros(len(plates), np.int32), np.zeros(len(plates), np.int32)
    for r in recs:
        if r is None or not len(r['p']): continue
        i = np.minimum(np.searchsorted(r['p'], plates), len(r['p']) - 1); h = r['p'][i] == plates; e += h; g += h & r['seen'][i]
    return e, g
