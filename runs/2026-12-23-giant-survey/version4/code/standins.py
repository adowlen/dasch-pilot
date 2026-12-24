"""Finished stand-in stars under the survey's row rules (design item 13; review R2): measure.table() with the real blind-plate list, and a plate without a color term fails C15. Nothing else is changed or added.
Writes stand/NAME.pkl (usable rows, neighbor record), stand/index.csv, stand/catalog.csv.gz, stand/targets.csv, stand/neighbors.json.  Survey and known test stars are left out by position (60 arcsec).
  python3 standins.py"""
import glob, gzip, io, json, multiprocessing as mp, os, pickle, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import conf, fade3, measure as M, neighbors4 as N
from conf import C, STAND
MIN_OK, BRIGHT, FAINT = 100, 10., 13.7      # a stand-in is searched if it has 100 good detections and its middle magnitude lies in this range, as in the first development round
SEE = ['jd', 'year', 'night', 'series', 'plate', 'mag', 'mag_rms', 'limit', 'color_term', 'rejected']
def files():
    f = {}
    for d in C['standin_folders']:
        for p in sorted(glob.glob(f"{C['standin_root']}/{d}/lc/*.json.gz")): f.setdefault(os.path.basename(p)[:-8], p)
    return f
def raw(p):
    """a light curve as downloaded: a list of lines in .json.gz, or the lines themselves in .csv.gz"""
    f = io.StringIO('\n'.join(json.load(gzip.open(p)))) if p.endswith('.json.gz') else p; return pd.read_csv(f, usecols=M.NEED, dtype={'series': str})
def left_out():
    x = [pd.read_csv(f)[['ra', 'dec']].values.astype(float) for f in C['exclude_lists']] + [np.array([[r, d] for _, r, d in C['exclude_extra']])]; return N.xyz(*np.vstack(x).T)
def one(a):
    n, p = a
    try: x = raw(p)
    except Exception as e: return n, 'unreadable: ' + type(e).__name__, None
    if len(x) < 100 or x.ra_deg.notna().sum() < 50: return n, 'few rows', None
    ra, dec = (POS[n][0], POS[n][1]) if n in POS else (x.ra_deg.median(), x.dec_deg.median())
    if (N.apart(OUT, N.xyz(ra, dec)) * 3600 < 60).any(): return n, 'survey or test star', None
    t = M.table(x, ra, dec, COLOR, RULES); u = fade3.usable(t); mag = t.mag[t.ok]; c = M.cover(n, t); c.pop('code')
    pickle.dump(dict(name=n, ra=ra, dec=dec, usable=u[SEE].reset_index(drop=True), rec=(r := N.record(t))), open(f'{STAND}/{n}.pkl', 'wb'))
    return n, 'ok', dict(name=n, src=p.split('/')[-3], ra=ra, dec=dec, n_ok=len(mag), median=mag.median() if len(mag) else np.nan, serves=r is not None, usable_rows=len(u), blind_field=bool(M.fields_of(ra, dec, RULES[2])), **c)
def choose(q): n, ra, dec, mag = q; return n, list(N.pick(ra, dec, mag, CAT[N.apart(P3, N.xyz(ra, dec)) < .8], n, have=HAVE).ref_text)
if __name__ == '__main__':
    os.makedirs(STAND, exist_ok=True); t0 = time.time(); OUT = left_out(); COLOR, RULES = M.colors(), M.rules()
    CAT = pickle.load(open(C['standin_catalog'], 'rb')).drop_duplicates('ref_text').reset_index(drop=True); CAT.to_csv(STAND + '/catalog.csv.gz', index=False); POS = {n: (r, d) for n, r, d in zip(CAT.ref_text, CAT.ra_deg, CAT.dec_deg)}
    with mp.get_context('fork').Pool(2) as P: R = list(P.imap_unordered(one, files().items(), chunksize=20))
    for f in glob.glob(STAND + '/*.pkl'):
        if os.path.basename(f)[:-4] not in {r[0] for r in R if r[2]}: os.remove(f)
    why = pd.Series([r[1] for r in R]).value_counts(); I = pd.DataFrame([r[2] for r in R if r[2]]).sort_values('name'); I.to_csv(STAND + '/index.csv', index=False)
    T = I[(I.n_ok >= MIN_OK) & I['median'].between(BRIGHT, FAINT) & I.name.isin(CAT.ref_text)].merge(CAT[['ref_text', 'stdmag', 'field']].rename(columns=dict(ref_text='name')), on='name'); HAVE = set(I.name); P3 = N.xyz(CAT.ra_deg, CAT.dec_deg)
    # neighbors are chosen among all stand-ins with a light curve, steady or not: one that can't serve is not replaced (design item 1)
    with mp.get_context('fork').Pool(2) as P: NBL = dict(P.map(choose, list(T[['name', 'ra', 'dec', 'stdmag']].itertuples(index=False, name=None)), chunksize=50))
    serves = set(I.name[I.serves]); T['chosen'] = T.name.map(lambda n: len(NBL[n])); T['serving'] = T.name.map(lambda n: sum(x in serves for x in NBL[n])); T.to_csv(STAND + '/targets.csv', index=False)
    conf.write(STAND + '/neighbors.json', json.dumps(NBL)); conf.write(STAND + '/made.json', json.dumps(dict(made_utc=conf.now(), seconds=round(time.time() - t0), outcome=why.to_dict(), stars=len(I), searched=len(T), code_sha256=conf.code_hashes(), rule_data_sha256=conf.rule_data_hashes(), pandas=pd.__version__, numpy=np.__version__), indent=1))
    print(why.to_string()); print('stand-ins', len(I), 'searched', len(T), 'serving', int(I.serves.sum()), round(time.time() - t0), 's')
