"""Neighbors for version 4 of the fade search (v4/design.md, items 1 and 2): which similar catalog stars stand beside a target, and what each of them says about a plate.
pick() sees only catalog values: the target's catalog position and blue magnitude, never its light curve. record() turns a neighbor's own light curve into one line per plate: expected or not, seen or not."""
import csv, glob, gzip, io, json, os, sys, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fade3, measure as M
W = M.W; NB = W + '/v4/nb'                          # nb/lists/STAR.csv (the choice), nb/lc/NAME.csv.gz (light curves as downloaded), nb/rec/NAME.npz (one line per plate)
WANT, RADIUS, DMAG, BLEND, BLEND_MAG = 10, .7, 1., 60., 2.      # how many; degrees; blue magnitudes; arcsec; a companion this much fainter or brighter spoils a neighbor
OWN = .10                                           # a neighbor says nothing about a camera on which it is itself missed more often than this
SCATTER = .3                                        # a neighbor whose own detections scatter more than this (1.48 MAD, mag) is not used

def pick(ra, dec, mag, cat, self_ref=None, want=WANT, have=None):
    """cat: catalog rows around the target (ref_text, ref_number, gsc_bin_index, stdmag, ra_deg, dec_deg). APASS stars only, within RADIUS and DMAG, more than BLEND from the target and with no catalog star
    of up to BLEND_MAG fainter within BLEND of them. The nearest in the sum of squares of distance / 0.5 degree and magnitude difference / 0.5 are taken. have: names whose light curves exist (stand-ins only)."""
    c = cat.drop_duplicates('ref_text'); x = ((c.ra_deg.values.astype(float) - ra + 180) % 360 - 180) * np.cos(np.radians(dec)); y = c.dec_deg.values.astype(float) - dec; m = c.stdmag.values.astype(float); d = np.hypot(x, y)
    ok = c.ref_text.str.startswith('APASS').values & (np.abs(m - mag) <= DMAG) & (d <= RADIUS) & (d * 3600 > BLEND) & (c.ref_text.values != self_ref)
    if have is not None: ok &= c.ref_text.isin(have).values
    i = np.flatnonzero(ok); s = np.hypot(d[i] / .5, (m[i] - mag) / .5); out = []
    for k in i[np.argsort(s, kind='stable')]:
        near = (np.abs(y - y[k]) * 3600 <= BLEND) & (np.hypot(x - x[k], y - y[k]) * 3600 <= BLEND); near[k] = False
        if (m[near] < m[k] + BLEND_MAG).any(): continue
        out.append(k)
        if len(out) == want: break
    r = c.iloc[out][['ref_text', 'ref_number', 'gsc_bin_index', 'stdmag', 'ra_deg', 'dec_deg']].copy(); r['distance_deg'] = d[out].round(4); return r.reset_index(drop=True)

def pid(series, plate):
    """one whole number per plate, the same in every file"""
    u, k = np.unique(np.asarray(series, str), return_inverse=True); c = np.zeros(len(u), np.int64)
    for i, s in enumerate(u):
        for ch in s.lower().ljust(6)[:6]: c[i] = c[i] * 27 + (ord(ch) - 96 if 'a' <= ch <= 'z' else 0)
    return c[k] * 1000000 + np.asarray(plate, np.int64)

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
