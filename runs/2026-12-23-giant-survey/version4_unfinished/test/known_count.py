"""Part A. Known stars never opened: catalog lookup, light curve, plate list and ten ordinary neighbors each, through api.py (its log, its cap; at most 5 at once). Prints counts only, never a brightness of a known star.
Usage: known_count.py lookup | fetch 'A,B' [neighbors] | count"""
import sys, csv, io, os, gzip, json, math, numpy as np, pandas as pd
sys.path.insert(0, 'WORK/giants/scripts'); import api, plate_colors as pc, measure as M
from concurrent.futures import ThreadPoolExecutor
W = api.W; D = os.path.dirname(os.path.abspath(__file__)); U = D + '/known_ids.csv'; cap = 150
STARS = [('PU Vul', 305.30546, 21.57186), ('R Lep', 74.90145, -14.80626), ('RX Pup', 123.55, -41.70833), ('HZ Her', 254.45763, 35.34239), ('UV Cas', 345.56092, 59.61017), ('DY Cen', 201.392, -54.24531), ('AM Her', 274.05523, 49.86799), ('V1223 Sgr', 283.75963, -31.16389)]
WIN = {'PU Vul': [(1980.1, 1981.4)], 'R Lep': [(1959.5, 1960.5)], 'RX Pup': [(1904.5, 1909.5)], 'HZ Her': [(1937.5, 1945.5), (1949.5, 1957.5)], 'UV Cas': [(1954.62, 1956.62)], 'DY Cen': [(1906.3, 1908.5)], 'AM Her': [(1949.23, 1951.97)], 'V1223 Sgr': [(1937., 1952.)]}
def used(): return sum(1 for _ in open(api.LOG))
def near(ra, dec, x): return math.hypot((float(x['ra_deg']) - ra + 180) % 360 * 0 + (((float(x['ra_deg']) - ra + 180) % 360) - 180) * math.cos(math.radians(dec)), float(x['dec_deg']) - dec) * 3600
def lookup():
    def one(s):
        q = api.post('querycat', dict(refcat='apass', ra_deg=s[1], dec_deg=s[2], radius_arcsec=1500)); return s, sorted(((near(s[1], s[2], x), x) for x in csv.DictReader(io.StringIO('\n'.join(q or [])))), key=lambda v: v[0])
    o = []
    with ThreadPoolExecutor(5) as ex: R = list(ex.map(one, STARS))
    for s, L in R:
        n = s[0].replace(' ', '_'); g = [v for v in L if v[0] <= 6]; print(s[0], 'catalog rows', len(L), 'within 6 arcsec', len(g), 'offset', [round(v[0], 1) for v in g])
        if not g: continue
        x = min(g, key=lambda v: float(v[1]['stdmag'] or 99))[1]; o.append(dict(star=s[0], code='T4_' + n, ra=float(x['ra_deg']), dec=float(x['dec_deg']), ref_number=x['ref_number'], gsc=x['gsc_bin_index'], stdmag=x['stdmag'], sep=0))
        c = [v for v in L if v[0] > 60 and v[1]['stdmag'] and 10.5 <= float(v[1]['stdmag']) <= 14.2]; want = np.linspace(11, 14, 10); k = []
        for m in want:
            z = [v for v in c if v[1]['ref_number'] not in k]
            if z: k.append(min(z, key=lambda v: abs(float(v[1]['stdmag']) - m) + v[0] / 6000)[1]['ref_number'])
        for i, r in enumerate(k): y = [v for v in c if v[1]['ref_number'] == r][0]; o.append(dict(star=s[0], code=f'T4_{n}_n{i}', ra=float(y[1]['ra_deg']), dec=float(y[1]['dec_deg']), ref_number=r, gsc=y[1]['gsc_bin_index'], stdmag=y[1]['stdmag'], sep=round(y[0])))
    pd.DataFrame(o).to_csv(U, index=False)
def fetch(which, n0, neighbors):
    I = pd.read_csv(U); I = I[I.star.isin(which) & ((I.sep > 0) == neighbors)]
    def one(r):
        f = f'{W}/lc/{r.code}.csv.gz'
        if not os.path.exists(f):
            if used() - n0 >= cap - 6: return r.code, 'budget'
            o = api.post('lightcurve', dict(refcat='apass', ref_number=int(r.ref_number), gsc_bin_index=int(r.gsc)), tries=2)
            if o is None: return r.code, 'no curve'
            gzip.open(f, 'wt').write('\n'.join(o))
        if r.sep == 0 and not os.path.exists(f'{W}/exp/{r.code}.csv.gz'): pc.q((r.code, r.ra, r.dec))
        return r.code, 'ok'
    with ThreadPoolExecutor(5) as ex: R = list(ex.map(one, I.itertuples()))
    print(pd.Series([v for _, v in R]).value_counts().to_dict(), [c for c, v in R if v != 'ok'])
def tables(which):
    t = pc.table(); color = t.set_index([t.series, t.platenum.astype(int)]).medianColortermApass.to_dict(); R = M.rules(); I = pd.read_csv(U)
    for r in I[I.star.isin(which)].itertuples():
        f = f'{W}/lc/{r.code}.csv.gz'
        if os.path.exists(f): M.table(pd.read_csv(f, usecols=M.NEED, dtype={'series': str}), r.ra, r.dec, color, R).to_csv(f'{W}/tables/{r.code}.csv.gz', index=False)
def count():
    """only jd, series, limit, cuts that don't use brightness, and whether a magnitude is present"""
    o = []; I = pd.read_csv(U)
    for s, w in WIN.items():
        f = f"{W}/tables/T4_{s.replace(' ', '_')}.csv.gz"
        if not os.path.exists(f): o.append(dict(star=s, start='', nights_inside='no table')); continue
        t = pd.read_csv(f, dtype={'series': str}); t['has'] = t.pop('mag').notna(); t = t[t.c14 & t.c15 & ~t.meteor & ~t.wrong_date]; t = t[t.ok | ~t.has]; cat = float(I[(I.star == s) & (I.sep == 0)].stdmag.iloc[0]); big = t[t.ok].series.value_counts(); t = t[t.series.isin(big[big >= 20].index) & (t.has | (t.limit >= cat + 1))]
        for a, b in w: i = t[t.year.between(a, b)]; o.append(dict(star=s, start=a, end=b, nights_inside=i.night.nunique(), nights_star_missing=i.night.nunique() - i[i.has].night.nunique(), cameras=i.series.nunique(), nights_before=t[t.year < a].night.nunique(), nights_after=t[t.year > b].night.nunique(), neighbors=int(((I.star == s) & (I.sep > 0)).sum())))
    o = pd.DataFrame(o); o['testable'] = (pd.to_numeric(o.nights_inside, errors='coerce') >= 5) & (o.cameras >= 2) & (o.nights_before >= 5) & (o.nights_after >= 5); o.to_csv(D + '/known_counts.csv', index=False); print(o.to_string())
if __name__ == '__main__':
    n0f = D + '/sealed/work/requests_before.txt'
    if not os.path.exists(n0f): open(n0f, 'w').write(str(used()))
    n0 = int(open(n0f).read())
    if sys.argv[1] == 'lookup': lookup()
    if sys.argv[1] == 'fetch': fetch(sys.argv[2].split(','), n0, len(sys.argv) > 3); tables(sys.argv[2].split(','))
    if sys.argv[1] == 'count': count()
    print('log now', used(), 'before', n0, 'difference (includes anyone else using the log)', used() - n0)
