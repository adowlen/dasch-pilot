"""Development only: every finished stand-in as (a) the rows a target needs and (b) its record as a neighbor. Survey and test stars left out by position (60 arcsec)."""
import glob, gzip, io, json, os, pickle, sys, numpy as np, pandas as pd, multiprocessing as mp
sys.path.insert(0, 'WORK/giants/scripts'); import measure, fade3, neighbors4 as N
W = 'WORK/giants'; OUT = W + '/v4/work/stand'; os.makedirs(OUT, exist_ok=True)
c = pd.read_csv(W + '/plate_colors.csv.gz', dtype={'series': str}); col = c.set_index([c.series, c.platenum.astype(int)]).medianColortermApass.to_dict()
w = pd.read_csv(measure.REPO + '/data/plate-dates/wrong_dates.csv'); wrong = set(zip(w.series, w.plate.astype(int)))
S = pd.read_csv(W + '/samples.csv')[['ra', 'dec']]; X = pd.concat([S] + [pd.read_csv(W + f)[['ra', 'dec']] for f in ('/check_ids.csv', '/v3/new_entries.csv', '/v3/new_entries2.csv')]).values.astype(float)
def f(p):
    n = os.path.basename(p)[:-8]
    try: x = pd.read_csv(io.StringIO('\n'.join(json.load(gzip.open(p)))), usecols=measure.NEED, dtype={'series': str})
    except Exception as e: return n, str(e)[:60], None
    if len(x) < 100 or x.ra_deg.notna().sum() < 50: return n, 'few rows', None
    ra, dec = x.ra_deg.median(), x.dec_deg.median()
    if (np.hypot(((X[:, 0] - ra + 180) % 360 - 180) * np.cos(np.radians(dec)), X[:, 1] - dec) * 3600 < 60).any(): return n, 'survey or test star', None
    t = measure.table(x, ra, dec, col, (wrong, {}, {})); t['c15'] = t.c15 | t.color_term.isna(); t['ok'] = t.pass_std & t.c14 & t.c15 & ~t.wrong_date
    rec = N.record(t); u = fade3.usable(t)[['jd', 'year', 'night', 'series', 'plate', 'mag', 'mag_rms', 'limit', 'color_term', 'rejected']].reset_index(drop=True); ok = t.mag[t.ok]
    pickle.dump(dict(name=n, ra=ra, dec=dec, usable=u, rec=rec), open(f'{OUT}/{n}.pkl', 'wb')); return n, 'ok', (p.split('/')[3], ra, dec, len(ok), ok.median() if len(ok) else np.nan, rec is not None)
if __name__ == '__main__':
    fs = {}
    for d in 'dimall dim dim2 off off14 off15 b9 b11 b12 b13 b14 b15 b16'.split():
        for p in sorted(glob.glob(f'WORK/{d}/lc/*.json.gz')): fs.setdefault(os.path.basename(p), p)
    with mp.Pool(2) as P: R = list(P.imap_unordered(f, fs.values(), chunksize=20))
    print(pd.Series([r[1] for r in R]).value_counts()); I = pd.DataFrame([(r[0], *r[2]) for r in R if r[2]], columns=['name', 'src', 'ra', 'dec', 'n_ok', 'median', 'serves']); I.sort_values('name').to_csv(W + '/v4/work/stand_index.csv', index=False); print(I.describe())
