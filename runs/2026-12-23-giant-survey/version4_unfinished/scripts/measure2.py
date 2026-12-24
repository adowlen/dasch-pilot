"""measure.py on two processes; same functions, same output."""
import os, sys, pandas as pd
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import measure as M
W = M.W; c = pd.read_csv(W + '/plate_colors.csv.gz', dtype={'series': str}); color = c.set_index([c.series, c.platenum.astype(int)]).medianColortermApass.to_dict(); R = M.rules()
def one(q):
    code, ra, dec = q; x = pd.read_csv(f'{W}/lc/{code}.csv.gz', usecols=M.NEED, dtype={'series': str}); t = M.table(x, ra, dec, color, R); t.to_csv(f'{W}/tables/{code}.csv.gz', index=False, compression=dict(method='gzip', compresslevel=1)); return M.cover(code, t)
if __name__ == '__main__':
    S = pd.read_csv(W + '/samples.csv')[['code', 'ra', 'dec']]; k = pd.read_csv(W + '/check_ids.csv'); S = pd.concat([S, pd.DataFrame(dict(code='CHK_' + k.star.str.replace(' ', '_'), ra=k.ra, dec=k.dec))])
    with Pool(2) as p: o = p.map(one, list(S.itertuples(index=False, name=None)), chunksize=8)
    o = pd.DataFrame(o); o.to_csv(W + '/coverage.csv', index=False); s = o[o.code.str.startswith('G')]; print('tables', len(o)); print(s[['det_std', 'lost_c14', 'lost_c15_red', 'lost_no_color', 'lost_wrong_date', 'plates_ok', 'nights_ok', 'series20']].describe().round(0).to_string()); print('share lost for want of a color:', round(s.lost_no_color.sum() / s.det_std.sum(), 4), '| stars under 60 nights', int((s.nights_ok < 60).sum()))
