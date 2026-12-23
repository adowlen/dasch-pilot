#!/usr/bin/env python3
"""Program B trial. Rules: runs/2026-12-23-mira-trial/plan.md. Usage: run_mira_trial.py WORKDIR RUNDIR   (public API; resumable)"""
import os, sys, warnings
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_known_miras import curve, period, windows
warnings.filterwarnings('ignore')

def apart(w):
    out = []
    for r in w.itertuples():
        if not out or r.mid - out[-1].mid >= 25: out.append(r)
    return out

if __name__ == '__main__':
    wd, rd = sys.argv[1:3]; os.makedirs(os.path.join(wd, 'lc'), exist_ok=True); rows, W, nreq = [], [], 0
    for s in pd.read_csv(os.path.join(rd, 'stars.csv')).itertuples():
        c, d = curve(wd, s.ra, s.dec); nreq += 1 + len(c); r = dict(star=s.star, catalog_period=s.period, max_mag=s.max_mag, entries=len(c), detections=0 if d is None else len(d), success=False, follow_up=False)
        if d is not None and len(d) >= 40:
            P, pw = period(d.t.values, d.m.values); w = windows(d, s.period); k = w[w.power >= .4]; W.append(w.assign(star=s.star)); n70 = int((d.t > 1968).sum())
            r.update(after_1968=n70, period=round(P, 1), power=round(pw, 2), recovered=abs(P / s.period - 1) < .1, clear=len(k), clear_early=int((k.mid < 1953).sum()), clear_late=int((k.mid > 1968).sum()))
            r['success'] = bool(r['recovered'] and r['clear_early'] and r['clear_late']); a = apart(k)
            if len(k) >= 2: r.update(first=round(k.period.iloc[0], 1), last=round(k.period.iloc[-1], 1), change_pct=round((k.period.iloc[-1] / k.period.iloc[0] - 1) * 100, 1), apart=len(a))
            if len(a) >= 3 and abs(r['change_pct']) >= 5:
                p = np.array([x.period for x in a]); sg = np.sign(r['change_pct']); ok = (np.sign(np.diff(p)) == sg).all() and (abs(k.period / 365.25 - 1) > .03).all(); cams = 0
                for z in d.ser.unique():
                    q = windows(d[d.ser == z], s.period); q = q[q.power >= .4]
                    if len(q) >= 2 and q.mid.iloc[-1] - q.mid.iloc[0] >= 15: cams += np.sign(q.period.iloc[-1] - q.period.iloc[0]) == sg
                r['cameras_agree'] = int(cams); r['follow_up'] = bool(ok and cams >= 2)
        rows.append(r)
    d = pd.DataFrame(rows); d.to_csv(os.path.join(rd, 'results.csv'), index=False); pd.concat(W).round(3).to_csv(os.path.join(rd, 'windows.csv'), index=False)
    print('stars', len(d), 'requests about', nreq); print('success', int(d.success.sum()), 'recovered', int((d.recovered == True).sum()), 'clear early', int((d.clear_early > 0).sum()), 'clear late', int((d.clear_late > 0).sum()), 'follow-up', int(d.follow_up.sum()))
