#!/usr/bin/env python3
"""Step 3. Rerun the missing-plate search with blind plates left out. Same code, rules and random
seeds as the repo's run_missing_plate_search.py (30 fields) and run_missing_plate_batch.py (13 fields
with saved non-detections); the only change is which plate rows it sees:
  all       every row, as published
  no_blind  rows on entries called blind in that field are dropped
  strict    also nearly blind entries and every row with solution number above 0
One process, no network.

Usage: search_without_blind.py REPO WORKDIR CACHE OUTDIR [--limit N]
WORKDIR holds lc/ and slice_census.json. Writes OUTDIR/search_flags.csv; injections go to CACHE.
"""
import argparse, collections, csv, glob, gzip, json, os, sys, time, types, warnings
import numpy as np, pandas as pd
warnings.filterwarnings('ignore'); a = argparse.ArgumentParser(); [a.add_argument(x) for x in ('repo', 'wd', 'cache', 'out')]; a.add_argument('--limit', type=int, default=0); a = a.parse_args(); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(a.repo, 'code')); import measure_dimming_recovery as R, run_missing_plate_search as M, run_missing_plate_batch as B
def nonet(*x): raise SystemExit('network call blocked')
R.fetch = M.post = nonet; V = ('all', 'no_blind', 'strict'); t0 = time.time()

# --- which rows sit on blind entries (rows.npz keeps each star's rows in file order)
T = pd.read_csv(os.path.join(a.cache, 'entries.csv')); T = T[T.verdict != 'normal']; z = np.load(os.path.join(a.cache, 'rows.npz')); S0 = pd.read_csv(os.path.join(a.cache, 'stars.csv')); sr = {s: i for i, s in enumerate(z['series'])}
f, fn = pd.factorize(S0.field.fillna('')); fi = {n: i for i, n in enumerate(fn)}; kk = lambda f, s, p, m, o: (((f * 200 + s) * 200000 + p) * 40 + m) * 100 + o
key = kk(f[z['star']].astype(np.int64), z['ser'], z['plate'], z['mos'], z['sol']); tk = np.array([kk(fi[q.field], sr[q.series], q.plate, q.mosaic, q.solution) for q in T.itertuples()], np.int64); b = (T.verdict == 'blind').values
bl = np.isin(key, tk[b]); st = np.isin(key, tk) | ((z['sol'] > 0) & (z['sol'] < 50)); s0 = np.searchsorted(z['star'], np.arange(len(S0) + 1)); at = {n: i for i, n in enumerate(S0.star)}
drop = lambda name, v: {'all': np.zeros(s0[at[name] + 1] - s0[at[name]], bool), 'no_blind': bl[s0[at[name]]:s0[at[name] + 1]], 'strict': st[s0[at[name]]:s0[at[name] + 1]]}[v]
def tkeys(q): return set(zip(z['series'][z['ser'][q]], z['plate'][q].tolist(), np.round(z['jd'][q] * 1440).astype(int).tolist()))
P = np.maximum(pd.read_csv(os.path.join(a.repo, 'runs', '2026-12-23-dimming-recovery', 'loss_curve.csv')).fraction.values, 1e-6); F, I, n = [], [], collections.Counter()

# --- the 30 fields: the repo's own per-star function, fed cached rows with the dropped ones blanked
e = R.eligible(); parts = []
for d in sorted(glob.glob(os.path.join(a.repo, 'runs', '2026-12-22-dimming-batch[2-6]', '*', ''))):
    x = os.path.basename(d[:-1]); parts.append(M.neighbors(e[e.field == x], pd.DataFrame(json.load(open(d + 'census.json'))['sources'].values())))
c = M.slice_census(a.wd); y = c[c.stdmag.between(9.9, 14.1)]
for x in M.SLICE: parts.append(M.neighbors(y[y.field == x], c[c.field == x]))
S = pd.concat(parts, ignore_index=True)[['field', 'ref_text', 'ref_number', 'gsc_bin_index', 'stdmag', 'ra_deg', 'dec_deg', 'sep', 'neighbor_dmag']]; load0 = R.load; cur = {}
def load(wd, name):
    t, ser, lim, m, use, nm = (x.copy() for x in cur['base']); k = cur['drop']; lim[k] = np.nan; m[k] = np.nan; use[k] = False; return t, ser, lim, m, use, nm
R.load = load; M.gzip = types.SimpleNamespace(open=lambda *x, **k: None); M.json = types.SimpleNamespace(load=lambda *_: cur['rows'], dumps=json.dumps)
for i, s in enumerate(S.to_dict('records')):
    if a.limit and i >= a.limit: break
    nme = s['ref_text']; rows = json.load(gzip.open(os.path.join(a.wd, 'lc', nme + '.json.gz'))); h = rows[0].split(',').index('plate_number'); cur['base'] = load0(a.wd, nme); cur['rows'] = ['plate_number'] + [x.split(',', h + 1)[h] for x in rows[1:]]; prev = None
    for v in V:
        k = drop(nme, v); assert len(k) == len(rows) - 1; cur['drop'] = k
        if prev is None or k.sum() != prev[0]: prev = (k.sum(), M.one((a.wd, i, s, P)))
        _, ok, _b, fl, inj = prev[1]; n[v, '30'] += ok; F += [dict(run=v, part='30', **{q: x[q] for q in ('field', 'star', 'start', 'end', 'deep_plates', 'normal', 'missing')}) for x in fl]; I += [dict(run=v, part='30', field=x['field'], star=x['star'], years=x['years'], depth=x['depth'], start=x['start'], v2=x['B'], missing=x['M']) for x in inj]
    if i % 500 == 0: print(i, 'stars, %.0f s' % (time.time() - t0), flush=True)
R.load = load0

# --- the 13 later fields: the repo's batch code, with its row reader filtered (rows matched on series, plate and minute)
rows0 = B.rows
def filt(q):
    k = ~np.isin(q['series'].astype(str), list(R.METEOR)); w = ~np.isin(q['n_series'].astype(str), list(R.METEOR)); s = np.r_[q['series'][k].astype(str), q['n_series'][w].astype(str)]; p = np.r_[q['platenum'][k], q['n_platenum'][w]]; g = np.array([(x, int(y)) not in M.WRONG for x, y in zip(s, p)]); s, p = s[g], p[g]
    t, ser, lim, m = rows0(q); assert len(t) == len(s); mi = np.round((2451545 + (t - 2000) * 365.25) * 1440).astype(int); out = np.array([(x, int(y), int(u)) in cur['set'] or (x, int(y), int(u) - 1) in cur['set'] or (x, int(y), int(u) + 1) in cur['set'] for x, y, u in zip(s, p, mi)], bool) if cur['set'] else np.zeros(len(t), bool); return t[~out], ser[~out], lim[~out], m[~out]
B.rows = filt
for f_ in [] if a.limit else ['gru', 'hor', 'pic', 'crb', 'ser', 'hyi', 'pav', 'tuc', 'men', 'oct', 'vol', 'aps', 'cha']:
    d = glob.glob(os.path.join(a.repo, 'runs', '*dimming*', f_, ''))[0]; q = [json.loads(x) for x in open(d + 'stats_v2.jsonl') if x.strip()]; q = [s for s in q if s.get('eligible') and (s.get('offset_arcsec') or 0) <= 12 and s['ref_text'] not in B.OFFSET]; inf = f[z['star']] == fi[f_]; sets = {'all': set(), 'no_blind': tkeys(inf & bl), 'strict': tkeys(inf & st)}
    for s in q:
        A = dict(np.load(os.path.join(d, 'arrays', 'src_%04d.npz' % s['src_index'])))
        for v in V: cur['set'] = sets[v]; fl, inj = B.search(A, s['stdmag'], s['src_index'], P); n[v, '13'] += 1; F += [dict(run=v, part='13', field=f_, star=s['ref_text'], **{q_: x[q_] for q_ in ('start', 'end', 'deep_plates', 'normal', 'missing')}) for x in fl]; I += [dict(run=v, part='13', field=f_, star=s['ref_text'], **x) for x in inj]
    print(f_, len(q), 'stars, %.0f s' % (time.time() - t0), flush=True)

F, I = pd.DataFrame(F, columns='run part field star start end deep_plates normal missing'.split()), pd.DataFrame(I); print(dict(n)); I['either'] = I.v2 | I.missing; print(I.groupby(['part', 'run'])[['v2', 'missing', 'either']].agg(['mean']).round(4)); print(I.groupby(['part', 'run']).size().to_dict())
F.to_csv(os.path.join(a.out if not a.limit else a.cache, 'search_flags.csv'), index=False); I.to_csv(os.path.join(a.cache, 'injections%s.csv' % ('_test' if a.limit else '')), index=False)
X = F.groupby(['run', 'part']).star.apply(set).to_dict(); g = lambda v, p: X.get((v, p), set())
for p in ('30', '13'): print(p, 'flagged stars', {v: len(g(v, p)) for v in V}, 'gone', {v: sorted(g('all', p) - g(v, p)) for v in V[1:]}, 'new', {v: sorted(g(v, p) - g('all', p)) for v in V[1:]})
print('DONE %.0f s' % (time.time() - t0))
