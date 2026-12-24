"""Step 1. Finished southern stars turned into the survey's table format by measure.py's own rules (real blind-plate set, real wrong dates, missing color term fails C15), then per-star numbers, the plate-loss curve and catalog neighbors by design item 1.
Nothing is planted here. Replaces the earlier build/base.py and build/stats.py, which passed an empty blind-plate set."""
import sys, json, gzip, io, glob, time, pickle, numpy as np, pandas as pd
sys.path.insert(0, 'WORK/giants/scripts'); import measure as M, fade3
B = 'WORK'; O = B + '/giants/v4test/sealed/work2/'
def sep(ra, dec, a, d): return np.hypot(((ra - a + 180) % 360 - 180) * np.cos(np.radians(d)), dec - d) * 3600
def star(t): return fade3.Star(fade3.usable(t))
def color_table():
    c = pd.read_csv(B + '/giants/plate_colors.csv.gz', dtype={'series': str}); return c.set_index([c.series, c.platenum.astype(int)]).medianColortermApass.to_dict()
def census(): return {p.split('/')[-2]: pd.DataFrame(json.load(open(p))['sources'].values()).assign(ra_deg=lambda d: d.ra_deg.astype(float), dec_deg=lambda d: d.dec_deg.astype(float), stdmag=lambda d: pd.to_numeric(d.stdmag, errors='coerce')).dropna(subset=['stdmag']) for f in 'aps cha men oct vol hyi pav tuc'.split() for p in glob.glob(B + f'/dasch-pilot/runs/*dimming-batch*/{f}/census.json')}
def stars():
    s = pd.concat([pd.read_csv(B + '/off15/offsets15.csv').assign(src='off15'), pd.read_csv(B + '/off14/offsets14.csv').assign(src='off14')], ignore_index=True)[['src', 'field', 'ref_text', 'ra_deg', 'dec_deg', 'stdmag', 'offset_arcsec']]; why = np.array([''] * len(s), object); x = []
    for f in ('/giants/samples.csv', '/giants/check_ids.csv', '/giants/v3/new_ids.csv', '/giants/v3/new_ids2.csv', '/dimall/offsets.csv'): x.append(pd.read_csv(B + f)[['ra', 'dec']])
    x = pd.concat(x)
    for i, r in enumerate(s.itertuples()):
        if sep(x.ra.values, x.dec.values, r.ra_deg, r.dec_deg).min() < 60: why[i] = 'survey, test or builder star'
        elif sep(s.ra_deg.values[:i], s.dec_deg.values[:i], r.ra_deg, r.dec_deg).min(initial=99) < 3: why[i] = 'same star twice'
        elif not np.isfinite(r.offset_arcsec): why[i] = 'no data'
    return s.assign(why=why)
def candidates(q, C):
    """design item 1, from the catalog alone: indices into C, best first. (Up to 10 are taken by whoever calls.)"""
    d = sep(C.ra_deg.values, C.dec_deg.values, q.ra_deg, q.dec_deg); m = C.stdmag.values; k = np.flatnonzero((d <= .7 * 3600) & (d > 60) & (np.abs(m - q.stdmag) <= 1)); s = np.hypot(d[k] / 1800, (m[k] - q.stdmag) / .5); k = k[np.argsort(s)]
    return [i for i in k if clear(i, C)]
_c = {}
def clear(i, C):
    h = (id(C), i)
    if h not in _c: e = sep(C.ra_deg.values, C.dec_deg.values, C.ra_deg.values[i], C.dec_deg.values[i]); e[i] = 1e9; _c[h] = not ((e <= 60) & (C.stdmag.values < C.stdmag.values[i] + 2)).any()
    return _c[h]
def numbers(T, s, cen):
    o, X, Y, Z = [], [], [], []
    for r in s.itertuples():
        t = T[r.ref_text]; S = star(t); z = S.level(S.mag); d = dict(ref_text=r.ref_text, rows=len(t), nights_ok=t[t.ok].night.nunique(), blind_rows=int((~t.c14).sum()), wrong_rows=int(t.wrong_date.sum()), nocolor=int(t.color_term.isna().sum()))
        if z is not None:
            det, miss, x, lim, normal, deep, sh, good = z; e = x[det] - normal; n = (deep & (det | miss)).sum(); c = cen[r.field]; w = sep(c.ra_deg.values, c.dec_deg.values, r.ra_deg, r.dec_deg); m = c.stdmag.values; k = (w > 2) & (w < 45) & (m < r.stdmag + 1.5); y = S.year[det]; yr = pd.Series(e).groupby(np.floor(y / 3)).agg(['median', 'size']); yr = yr[yr['size'] >= 8]['median']
            d.update(normal=normal, scatter=1.4826 * np.median(np.abs(e - np.median(e))), missrate=miss.sum() / max(n, 1), slow=yr.max() - yr.min() if len(yr) > 1 else np.nan, near=w[k].min() if k.any() else np.nan, near_mag=(m[k][w[k].argmin()] - r.stdmag) if k.any() else np.nan, cams=(np.bincount(S.cam[det]) >= 20).sum())
            if r.offset_arcsec <= 5: q = (det | (~np.isfinite(S.mag) & ~S.rej)) & (S.limit > 0); X.append((lim - normal)[q]); Y.append(det[q]); Z.append(np.where(det, x - normal, np.nan)[q])
        o.append(d)
    X, Y, Z = map(np.concatenate, (X, Y, Z)); E = np.arange(-1.5, 5.01, .25); k = np.digitize(X, E)
    C = pd.DataFrame([dict(margin=(E[i - 1] + E[i]) / 2, n=(k == i).sum(), seen=Y[k == i].mean(), noise=1.4826 * np.nanmedian(np.abs(Z[k == i] - np.nanmedian(Z[k == i]))), bias=np.nanmedian(Z[k == i])) for i in range(1, len(E))]); return s.merge(pd.DataFrame(o), on='ref_text'), C
def run():
    t0 = time.time(); s = stars(); print(s.why.value_counts().to_dict()); s = s[s.why == ''].drop(columns='why').reset_index(drop=True); color, R, cen = color_table(), M.rules(), census(); T = {}
    for r in s.itertuples(): T[r.ref_text] = M.table(pd.read_csv(io.StringIO('\n'.join(json.load(gzip.open(f'{B}/{r.src}/lc/{r.ref_text}.json.gz')))), usecols=M.NEED, dtype={'series': str}), r.ra_deg, r.dec_deg, color, R)
    print('tables', len(T), round(time.time() - t0)); s, C = numbers(T, s, cen); have = set(s.ref_text); N, ncat = {}, []
    for q in s.itertuples():
        c = cen[q.field]; k = candidates(q, c); names = c.ref_text.values[k]; ncat.append(len(k)); N[q.ref_text] = [n for n in names if n in have]
    s['n_catalog'] = ncat; s['n_have'] = [len(N[k]) for k in s.ref_text]; s.to_csv(O + 'stars.csv', index=False); C.to_csv(O + 'loss_curve.csv', index=False); pickle.dump(dict(T=T, N=N), open(O + 'base.pkl', 'wb'), 4); print('done', round(time.time() - t0)); return s, C, T, N
if __name__ == '__main__': run()
