#!/usr/bin/env python3
"""Known-Mira control for Program B. Rules: runs/2026-12-23-program-b-review/control_plan.md
Usage: check_known_miras.py WORKDIR OUT.csv      (public API through curl; resumable)"""
import csv, gzip, json, os, sys, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
from astropy.timeseries import LombScargle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure_dimming_recovery as R
from run_missing_plate_search import WRONG, post
warnings.filterwarnings('ignore')
S = [('R Aql', 286.5929, 8.2303, 280.7, -1), ('R Hya', 202.4280, -23.2813, 388.0, -1), ('W Dra', 271.3943, 65.9560, 279.3, 1), ('Z Tau', 88.1037, 15.7955, 458.5, -1), ('T Lyn', 125.6787, 33.5197, 409.0, -1), ('T UMi', 203.6712, 73.4314, 317.3, 0),
     ('LX Cyg', 328.9875, 48.3481, 477.0, 1), ('R Cen', 214.1429, -59.9136, 571.5, -1), ('BH Cru', 184.0700, -56.2861, 528.7, 1), ('S Ori', 82.2538, -4.6924, 409.2, None), ('T Cep', 317.3825, 68.4909, 390.2, None), ('T Hya', 133.9163, -9.1414, 285.7, None),
     ('S Her', 252.9746, 14.9417, 305.5, None), ('U CMi', 115.3329, 8.3800, 411.6, None), ('TY Cyg', 293.4667, 28.3292, 357.0, None), ('R Leo', 146.8895, 11.4288, 312.2, None), ('U Cnc', 128.9438, 18.8956, 304.0, None)]

def curve(wd, ra, de, rad=15):
    c = pd.DataFrame(list(csv.DictReader(post('querycat', {'refcat': 'apass', 'ra_deg': ra, 'dec_deg': de, 'radius_arcsec': rad})))); D = []
    if not len(c): return c, None
    with ThreadPoolExecutor(5) as ex: list(ex.map(R.fetch, [(wd, q.ref_text, q.ref_number, q.gsc_bin_index) for q in c.itertuples()]))
    for q in c.itertuples():
        try: t, ser, lim, m, use, nm = R.load(wd, q.ref_text)
        except Exception: continue
        r = json.load(gzip.open(os.path.join(wd, 'lc', q.ref_text + '.json.gz'))); h = r[0].split(',').index('plate_number'); pl = [int(x[h]) for x in csv.reader(r[1:])]
        g = use & np.array([(a, b) not in WRONG for a, b in zip(ser, pl)]); D.append(pd.DataFrame(dict(t=t, m=m, ser=ser, pl=pl, lim=lim))[g])
    return c, pd.concat(D).drop_duplicates(['ser', 'pl', 't']).sort_values('t') if D else None

def period(t, m, lo=100, hi=1000):
    ls = LombScargle(t * 365.25, m); f = np.arange(1 / hi, 1 / lo, 1 / (8 * max(np.ptp(t) * 365.25, 3000))); p = ls.power(f); i = p.argmax(); return 1 / f[i], p[i]

def windows(d, P):
    out = []
    for a in np.arange(1885, 1970, 5):
        w = d[(d.t >= a) & (d.t < a + 25)]
        if len(w) >= 40 and np.ptp(w.t) > 12: p, q = period(w.t.values, w.m.values, .7 * P, 1.3 * P); out.append((w.t.mean(), p, q, len(w)))
    return pd.DataFrame(out, columns='mid period power n'.split())

if __name__ == '__main__':
    wd, out = sys.argv[1:3]; os.makedirs(os.path.join(wd, 'lc'), exist_ok=True); rows, W = [], []
    for n, ra, de, P0, sign in S:
        c, d = curve(wd, ra, de); r = dict(star=n, published=P0, entries=len(c))
        if d is None or len(d) < 30: rows.append(dict(r, detections=0 if d is None else len(d))); continue
        P, pw = period(d.t.values, d.m.values); q5, q95 = d.m.quantile([.05, .95]); r.update(detections=len(d), first=round(d.t.min(), 1), last=round(d.t.max(), 1), bright=round(q5, 1), faint=round(q95, 1), period=round(P, 1), power=round(pw, 2), recovered=abs(P / P0 - 1) < .1)
        w = windows(d, P0); r['windows'] = len(w)
        if len(w) >= 4:
            x = w.mid - w.mid.mean(); k, b = np.polyfit(x, np.log(w.period), 1); s = np.std(np.log(w.period) - k * x - b, ddof=2) / np.sqrt((x ** 2).sum()) * np.sqrt(5); r.update(slope_1e4=round(k * 1e4, 1), err_1e4=round(s * 1e4, 1), first_window=round(w.period.iloc[0], 1), last_window=round(w.period.iloc[-1], 1), expected=sign, sign_ok=None if not sign else bool(np.sign(k) == sign))
        rows.append(r); W.append(w.assign(star=n))
    d = pd.DataFrame(rows); d.to_csv(out, index=False); pd.concat(W).round(3).to_csv(out.replace('.csv', '_windows.csv'), index=False); pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30); print(d.to_string(index=False))
