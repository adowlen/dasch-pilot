#!/usr/bin/env python3
"""Pair-light search: did a Program A star fade while merged with a neighbor?

Rules are fixed in runs/2026-12-23-pair-light-search/plan.md, pushed before the first run.
Usage: run_pair_light_search.py WORKDIR OUTDIR     (WORKDIR from run_missing_plate_search.py; resumable)
"""
import csv, glob, gzip, json, os, sys, warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure_dimming_recovery as R
from run_missing_plate_search import WRONG, slice_census
warnings.filterwarnings('ignore')
MINX = .25

def curve(wd, n):
    r = json.load(gzip.open(os.path.join(wd, 'lc', n + '.json.gz'))); h = r[0].split(','); d = list(csv.reader(r[1:])); i = [h.index(c) for c in ('series', 'plate_number', 'solution_number')]
    t, ser, lim, m, use, nm = R.load(wd, n); ok = nm & np.array([(x[i[0]], int(x[i[1]])) not in WRONG for x in d])
    return pd.DataFrame(dict(key=['%s%s_%s' % tuple(x[k] for k in i) for x in d], t=t, ser=ser, lim=lim, m=np.where(use & ok, m, np.nan), bad=np.isfinite(m) & ~use, ok=ok)).drop_duplicates('key').set_index('key')

def setup(wd, s):
    """single: plates listing one of the two; both: plates listing both. x: how much light is lost if the star goes"""
    a, b = curve(wd, s['star']), curve(wd, s['nb']); j = a.join(b[['m', 'bad']], rsuffix='_nb'); j = j[j.ok & np.isfinite(j.lim) & (j.lim >= s['mag'] + .5) & ~j.bad & ~(j.bad_nb.fillna(False).astype(bool))]
    A, B = j.m.notna(), j.m_nb.notna(); one = j[A ^ B].copy(); one['mm'] = one.m.where(one.m.notna(), one.m_nb); two = j[A & B]
    if len(two) < 10 or len(one) < 60: return None
    x = float(two.m_nb.median() - one.mm.median()); return one.sort_values('t'), two, x, float(two.m.median())

def find(T, S, M, tb, sb, x):
    """T, S, M: single-listed plates. tb, sb: plates listing the star itself at normal brightness."""
    o = np.argsort(T, kind='stable'); T, S, M = T[o], S[o], M[o]; ev = []
    for L in R.DURATIONS:
        for st in np.arange(np.floor(T[0] * 2) / 2, T[-1] - L + .01, .5):
            w = (T >= st) & (T < st + L); n = w.sum()
            if n < 8 or (T < st).sum() < 10 or (T >= st + L).sum() < 10: continue
            if len(np.unique(np.floor(T[w]))) < L / 2: continue
            d = []; ok = 0
            for c in np.unique(S[w]):
                i, u = w & (S == c), ~w & (S == c)
                if i.sum() >= 3 and u.sum() >= 5:
                    q = M[i] - np.median(M[u]); d.append(q); ok += np.median(q) >= .5 * x
            if ok < 2 or ok <= len(d) / 2 or np.median(np.concatenate(d)) < .6 * x: continue
            i = (tb >= st) & (tb < st + L); exp = sum((sb[~i] == c).sum() / max((~w & (S == c)).sum(), 1) * (w & (S == c)).sum() for c in np.unique(S[w]))
            if i.sum() >= 3 and i.sum() > .3 * exp: continue
            ev.append((st, st + L))
    mer = []
    for a, b in sorted(ev):
        if mer and a < mer[-1][1]: mer[-1][1] = max(mer[-1][1], b)
        else: mer.append([a, b])
    return mer

def one(a):
    wd, s, P, inj = a; z = setup(wd, s)
    if z is None: return s, 'too few plates', None, [], []
    o, two, x, med = z
    if x < MINX: return s, 'star adds too little light', x, [], []
    T, S, M = o.t.values, o.ser.values, o.mm.values; nor = (abs(two.m - med) < .5).values; tb, sb = two.t.values, two.ser.values
    fl = [dict(s, loss=round(x, 2), start=p, end=q, single=int(((T >= p) & (T < q)).sum()), listed_normal=int((nor & (tb >= p) & (tb < q)).sum())) for p, q in find(T, S, M, tb[nor], sb[nor], x)]; out = []
    f = 1 - 10 ** (-.4 * x)
    for k, r in enumerate(inj):
        rng = np.random.default_rng([20261226, r['id']]); st, en, dp = r['start'], r['start'] + r['years'], r['depth']; w = (T >= st) & (T < en); M2 = M - 2.5 * np.log10(1 - f * (1 - 10 ** (-.4 * dp))) * w
        wb = (tb >= st) & (tb < en); g = two.lim.values - s['mag']; lost = wb & (rng.random(len(tb)) > np.minimum(1, np.interp(g - dp, R.MID, P) / np.interp(g, R.MID, P)))   # star drops out; neighbor stays, alone
        e = find(np.r_[T, tb[lost]], np.r_[S, sb[lost]], np.r_[M2, two.m_nb.values[lost]], tb[nor & ~wb], sb[nor & ~wb], x)
        out.append(dict(id=r['id'], pair=bool(max([min(en, b) - max(st, a_) for a_, b in e], default=0) >= .5 * r['years'])))
    return s, 'searched', x, fl, out

if __name__ == '__main__':
    wd, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); I = pd.read_csv(os.path.join(R.ROOT, 'runs', '2026-12-23-missing-plate-search', 'injections.csv')); I['id'] = range(len(I)); el = set(I.star)
    cat = {os.path.basename(d[:-1]): pd.DataFrame(json.load(open(d + 'census.json'))['sources'].values()) for d in glob.glob(os.path.join(R.ROOT, 'runs', '2026-12-22-dimming-batch[2-6]', '*', ''))}
    sc = slice_census(wd); cat.update({f: sc[sc.field == f] for f in sc.field.unique()}); J = []
    for f, c in cat.items():
        for k in ('ra_deg', 'dec_deg', 'stdmag'): c[k] = c[k].astype(float)
        for q in c[c.ref_text.isin(el)].itertuples():
            r = np.hypot((c.ra_deg - q.ra_deg) * np.cos(np.radians(q.dec_deg)), c.dec_deg - q.dec_deg) * 3600; n = c[(r > 5) & (r < 60) & (c.stdmag < q.stdmag + 1.5) & (c.stdmag > q.stdmag - 1.6)]
            if len(n): n = n.assign(r=r[n.index]).sort_values('stdmag').iloc[0]; J.append(dict(field=f, star=q.ref_text, nb=n.ref_text, num=int(n.ref_number), bin=int(n.gsc_bin_index), mag=round(q.stdmag, 2), nbmag=round(n.stdmag, 2), sep=round(n.r, 1), ra=q.ra_deg, dec=q.dec_deg))
    need = {j['nb']: j for j in J if not os.path.exists(os.path.join(wd, 'lc', j['nb'] + '.json.gz'))}; print('stars', len(J), 'neighbor curves to fetch', len(need), flush=True)
    with ThreadPoolExecutor(5) as ex: got = list(ex.map(R.fetch, [(wd, j['nb'], j['num'], j['bin']) for j in need.values()]))
    print('fetched', sum(got), 'of', len(got), flush=True); J = [{k: v for k, v in j.items() if k not in ('num', 'bin')} for j in J]
    P = np.maximum(pd.read_csv(os.path.join(R.ROOT, 'runs', '2026-12-23-dimming-recovery', 'loss_curve.csv')).fraction.values, 1e-6); G = {k: g.to_dict('records') for k, g in I.groupby('star')}
    with ProcessPoolExecutor(2) as ex: res = list(ex.map(one, [(wd, j, P, G[j['star']]) for j in J], chunksize=5))
    pd.DataFrame([dict(s, status=st, loss=None if x is None else round(x, 2)) for s, st, x, _, _ in res]).to_csv(os.path.join(out, 'pairs.csv'), index=False)
    fl = pd.DataFrame([f for r in res for f in r[3]]); fl.to_csv(os.path.join(out, 'flags.csv'), index=False)
    X = I.merge(pd.DataFrame([o for r in res for o in r[4]]), on='id', how='left'); X['searched'] = X.pair.notna(); X['pair'] = X.pair.fillna(False).astype(bool); X.drop(columns='id').to_csv(os.path.join(out, 'injections.csv'), index=False); old = X.B | X.M; s = X.searched
    print(pd.Series([r[1] for r in res]).value_counts().to_dict()); print('flags', len(fl), 'stars', fl.star.nunique() if len(fl) else 0)
    print('searched stars, caught: before %.3f pair %.3f either %.3f (n=%d)' % (old[s].mean(), X.pair[s].mean(), (old | X.pair)[s].mean(), s.sum())); print('all stars: before %.4f either %.4f' % (old.mean(), (old | X.pair).mean()))
