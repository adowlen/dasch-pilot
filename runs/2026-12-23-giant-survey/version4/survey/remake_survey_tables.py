"""Makes the 1,626 survey tables again with the locked color table. Same rules and code as the lock (v4/code/measure.py); only the colors are newer."""
import sys, pandas as pd
from multiprocessing import Pool
sys.path.insert(0, 'WORK/giants/v4/code'); import measure as M
from conf import C
G = 'WORK/giants'; color = M.colors(); R = M.rules()
def one(q):
    code, ra, dec = q; old = pd.read_csv(f'{G}/tables/{code}.csv.gz', usecols=['ok']); x = pd.read_csv(f'{G}/lc/{code}.csv.gz', usecols=M.NEED, dtype={'series': str}); t = M.table(x, ra, dec, color, R)
    t.to_csv(f'{G}/tables/{code}.csv.gz', index=False, compression=dict(method='gzip', compresslevel=1)); return dict(M.cover(code, t), rows_before=len(old), ok_before=int(old.ok.sum()), ok_now=int(t.ok.sum()))
if __name__ == '__main__':
    S = pd.read_csv(G + '/samples.csv')[['code', 'ra', 'dec']]
    with Pool(2) as p: o = pd.DataFrame(p.map(one, list(S.itertuples(index=False, name=None)), chunksize=8))
    o.to_csv(G + '/v4/survey_coverage.csv', index=False); print(len(o), 'tables; rows equal', bool((o.rows == o.rows_before).all()), '| usable plates before', o.ok_before.sum(), 'now', o.ok_now.sum(), '| stars that lost any', int((o.ok_now < o.ok_before).sum()), '| lost for want of a color', o.lost_no_color.sum())
