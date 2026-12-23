#!/usr/bin/env python3
"""Step 1b. Add the five fields whose light curves are not cached here but whose saved arrays in the
repo hold non-detections (gru hor pic crb ser). Those arrays lack mosaic and solution numbers and
leave out detections rejected by a quality cut. Exposures of one plate are told apart by their time
and coded 50, 51, ... (written as -1, unknown, in the output lists).

Usage: add_saved_arrays.py REPO CACHE     (appends to CACHE/rows.npz and stars.csv; run once, after load_rows.py)
"""
import glob, json, os, sys
import numpy as np, pandas as pd
repo, cache = sys.argv[1:3]; z = dict(np.load(os.path.join(cache, 'rows.npz'))); S = pd.read_csv(os.path.join(cache, 'stars.csv')); F = ['gru', 'hor', 'pic', 'crb', 'ser']
if set(F) & set(S.field.dropna()): raise SystemExit('already added')
sr = {s: i for i, s in enumerate(z['series'])}; st, out = [], []
for f in F:
    d = glob.glob(os.path.join(repo, 'runs', '*dimming*', f, ''))[0]; q = pd.DataFrame([json.loads(x) for x in open(d + 'stats_v2.jsonl') if x.strip()]); R = []
    for s in q.itertuples():
        fn = d + 'arrays/src_%04d.npz' % s.src_index
        if not os.path.exists(fn): continue
        a = np.load(fn); k = len(S) + len(st); i = np.clip(np.searchsorted(a['lim_t'], a['t']), 0, len(a['lim_t']) - 1); lim = np.where(a['lim_t'][i] == a['t'], a['lim_v'][i], np.nan); m = a['mag'].astype(float); g = m[~a['is_meteor']]
        st.append(dict(star=s.ref_text, field=f, stdmag=s.stdmag, ra=s.ra_deg, dec=s.dec_deg, median=np.median(g) if len(g) else np.nan, n_use=len(m), n_rows=len(m) + len(a['n_t']), source='arrays'))
        L = np.r_[lim, a['n_lim']].astype(float); L[(L > 90) | (L < 0)] = np.nan; n = len(L); y = np.arange(n) < len(m)
        R.append(pd.DataFrame(dict(star=k, s=np.r_[a['series'], a['n_series']].astype(str), plate=np.r_[a['platenum'], a['n_platenum']], t=np.r_[a['t'], a['n_t']], lim=L, mag=np.r_[m, np.full(n - len(m), np.nan)], listed=y, use=y)))
    R = pd.concat(R, ignore_index=True); R['tt'] = (R.t * 365.25 * 1440).round(); R['sol'] = 50 + R.groupby(['s', 'plate']).tt.rank(method='dense').astype(int) - 1; assert R.sol.max() < 100, R.sol.max(); out.append(R)
R = pd.concat(out, ignore_index=True)
for s in R.s.unique(): sr.setdefault(s, len(sr))
new = dict(star=R.star.astype(np.int32), ser=R.s.map(sr).astype(np.int16), plate=R.plate.astype(np.int32), sol=R.sol.astype(np.int16), mos=np.zeros(len(R), np.int16), jd=2451545 + (R.t - 2000) * 365.25, lim=R.lim.astype(np.float32), mag=R.mag.astype(np.float32), listed=R.listed, use=R.use, cdist=np.full(len(R), np.nan, np.float32))
np.savez(os.path.join(cache, 'rows.npz'), **{k: np.r_[z[k], np.asarray(v)] for k, v in new.items()}, series=np.array(sorted(sr, key=sr.get))); pd.concat([S, pd.DataFrame(st)], ignore_index=True).to_csv(os.path.join(cache, 'stars.csv'), index=False)
print('added stars', len(st), 'rows', len(R))
