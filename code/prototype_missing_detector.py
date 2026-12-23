#!/usr/bin/env python3
"""Prototype: find dimmings by counting plates where a star should look normal and doesn't.

For each star and series, take non-meteor plates whose limit is at least 0.75 mag
fainter than the star. A plate is "normal" if it has a usable detection within 0.5 mag
of the star's median. In each window (detector v2's lengths and step) compare normal
plates with the number expected from the same series outside the window.
Event: expected >= 8; normal <= 30% of expected; at least 2 series with expected >= 2 and
normal <= half; plates in at least half the years; at least 5 normal plates on each side.
Thresholds were set once, before looking at any result, and are not tuned. One rule was
added after the first run: a plate whose detection was rejected by a quality cut counts
as neither normal nor missing. All 5 flags in the first 600 stars came from such plates
or from a merged pair. That is why the second sample of 600 stars is the fair test.

Same stars, injections and loss curve as measure_dimming_recovery.py.
Usage: prototype_missing_detector.py WORKDIR
"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure_dimming_recovery import load, DURATIONS, MID

def find(t, ser, deep, normal):
    ev = []; names = np.unique(ser[deep]); cs = []
    o = np.argsort(t, kind='stable'); t, ser, deep, normal = t[o], ser[o], deep[o], normal[o]
    for s in names:
        a = deep & (ser == s)
        if a.sum() >= 10: cs.append((np.r_[0, np.cumsum(a)], np.r_[0, np.cumsum(a & normal)]))
    if len(cs) < 2: return ev
    N = np.array([c[0] for c in cs]); K = np.array([c[1] for c in cs]); alln = np.r_[0, np.cumsum(deep & normal)]
    for L in DURATIONS:
        for a in np.arange(np.floor(t[0] * 2) / 2, t[-1] - L, .5):
            i, j = np.searchsorted(t, [a, a + L]); n, k = N[:, j] - N[:, i], K[:, j] - K[:, i]; no, ko = N[:, -1] - n, K[:, -1] - k
            use = no >= 5; e = np.where(use, n * ko / np.maximum(no, 1), 0); E = e.sum()
            if E < 8 or k[use].sum() > .3 * E or ((e >= 2) & (k <= .5 * e)).sum() < 2: continue
            if alln[i] < 5 or alln[-1] - alln[j] < 5 or len(np.unique(np.floor(t[i:j][deep[i:j]]))) < .5 * L: continue
            ev.append((a, a + L))
    return ev

def one(a):
    wd, name, mag, tr, P = a; t, ser, lim, m, use, nm = load(wd, name)
    t, ser, lim, m, use = t[nm], ser[nm], lim[nm], m[nm], use[nm]; med = np.nanmedian(m[use]); x = lim - mag
    deep = np.isfinite(lim) & (lim >= med + .75) & (use | ~np.isfinite(m)); base = use & (abs(m - med) < .5); null = find(t, ser, deep, base); out = []
    for r in tr:
        inj = (t >= r['start']) & (t < r['start'] + r['years'])      # a dimming of 1 mag or more: no in-window plate stays "normal" unless its point was that much too bright
        ev = find(t, ser, deep, np.where(inj, use & (abs(m + r['depth'] - med) < .5), base)); en = r['start'] + r['years']
        ov = max([min(en, b) - max(r['start'], s) for s, b in ev], default=0); out.append(dict(r, M=bool(ov >= .5 * r['years'])))
    return name, null, out

if __name__ == '__main__':
    wd = sys.argv[1]; T = pd.read_csv(os.path.join(wd, 'trials.csv')); G = [(wd, n, g.stdmag.iloc[0], g.to_dict('records'), None) for n, g in T.groupby('star')]
    with ProcessPoolExecutor(2) as ex: R = list(ex.map(one, G, chunksize=5))
    X = pd.DataFrame([r for _, _, o in R for r in o]); X.to_csv(os.path.join(wd, 'trials_missing.csv'), index=False)
    al = [(n, round(min(s for s, _ in e), 1), round(max(b for _, b in e), 1)) for n, e, _ in R if e]
    pd.DataFrame(al, columns=['star', 'start', 'end']).to_csv(os.path.join(wd, 'false_alarm_check.csv'), index=False)
    print('stars', len(R), '| flagged with nothing injected', len(al), '| caught: detector v2 with losses %.3f, missing-plate %.3f, either %.3f' % (X.B.mean(), X.M.mean(), (X.B | X.M).mean()))
    print(X.groupby('depth')[['A', 'B', 'M']].mean().round(3)); X['mag'] = pd.cut(X.stdmag, [10, 11, 12, 13, 14], include_lowest=True); print(X.groupby('mag', observed=True)[['A', 'B', 'M']].mean().round(3)); print(al[:60])
