"""Version 3 test stars: catalog lookup, light curve, plate list, table. Prints counts only, no magnitudes of the curve."""
import csv, gzip, io, math, os, pandas as pd
from concurrent.futures import ThreadPoolExecutor
import api, plate_colors as pc, measure as M
W = api.W; T = pd.read_csv(W + '/v3/new_ids2.csv'); ids = []
for r in T.itertuples():
    q = api.post('querycat', dict(refcat='apass', ra_deg=r.ra, dec_deg=r.dec, radius_arcsec=30)); L = []
    for x in csv.DictReader(io.StringIO('\n'.join(q or []))):
        L.append((math.hypot((float(x['ra_deg']) - r.ra) * math.cos(math.radians(r.dec)), float(x['dec_deg']) - r.dec) * 3600, x))
    L.sort(key=lambda v: v[0]); print(r.star, [(round(d, 1), x['ref_text'], x['stdmag'], x['color']) for d, x in L[:4]]); g = [v for v in L if v[0] <= 5]
    if g: x = min(g, key=lambda v: float(v[1]['stdmag'] or 99))[1]; ids.append(dict(star=r.star, code='NEW_' + r.star.replace(' ', '_'), ra=float(x['ra_deg']), dec=float(x['dec_deg']), ref_text=x['ref_text'], ref_number=x['ref_number'], gsc=x['gsc_bin_index'], stdmag=x['stdmag']))
I = pd.DataFrame(ids); I.to_csv(W + '/v3/new_entries2.csv', index=False)
def one(r):
    f = f'{W}/lc/{r.code}.csv.gz'
    if not os.path.exists(f):
        o = api.post('lightcurve', dict(refcat='apass', ref_number=int(r.ref_number), gsc_bin_index=int(r.gsc)))
        if o is None: return r.star, 'no curve'
        gzip.open(f, 'wt').write('\n'.join(o))
    if not os.path.exists(f'{W}/exp/{r.code}.csv.gz'): pc.q((r.code, r.ra, r.dec))
    return r.star, 'ok'
with ThreadPoolExecutor(5) as ex: print(list(ex.map(one, I.itertuples())))
t = pc.table(); color = t.set_index([t.series, t.platenum.astype(int)]).medianColortermApass.to_dict(); R = M.rules(); o = []
for r in I.itertuples(): x = pd.read_csv(f'{W}/lc/{r.code}.csv.gz', usecols=M.NEED, dtype={'series': str}); q = M.table(x, r.ra, r.dec, color, R); q.to_csv(f'{W}/tables/{r.code}.csv.gz', index=False); o.append(M.cover(r.code, q))
print(pd.DataFrame(o)[['code', 'rows', 'det_std', 'lost_no_color', 'plates_ok', 'nights_ok', 'series20', 'first', 'last']].to_string())
