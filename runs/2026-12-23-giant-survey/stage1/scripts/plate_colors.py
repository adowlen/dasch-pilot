"""Plate table (color term, limit) shared by all stars. medianColortermApass is a property of the plate:
13,406 plates seen from more than one check-star position, none differed. So positions are queried only
until every plate in every fetched light curve is known. Needs light curves on disk, so run after fetch.py.
Greedy: query at the star whose light curve holds the most plates still missing."""
import glob, gzip, io, os, sys, time
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import api
W = api.W; USE = ['series', 'platenum', 'mosnum', 'expnum', 'solnum', 'medianColortermApass', 'limMagApass']
def table():
    x = pd.concat([pd.read_csv(f, usecols=USE, dtype={'series': str}) for f in glob.glob(W + '/exp/*.csv.gz')]); x = x[x.solnum == 0]
    return x.sort_values('medianColortermApass', na_position='last').drop_duplicates(['series', 'platenum'])
def q(a):
    n, ra, dec = a; r = api.post('queryexps', dict(ra_deg=ra, dec_deg=dec))
    if not r: return 0
    x = pd.read_csv(io.StringIO('\n'.join(r)), usecols=USE, dtype={'series': str}); x.to_csv(f'{W}/exp/{n}.csv.gz', index=False); return len(x)
if __name__ == '__main__':
    S = pd.read_csv(W + '/samples.csv'); P = {}
    for r in S.itertuples():
        f = f'{W}/lc/{r.code}.csv.gz'
        if os.path.exists(f): x = pd.read_csv(f, usecols=['series', 'plate_number', 'solution_number'], dtype={'series': str}); x = x[x.solution_number == 0]; P[r.code] = set(zip(x.series, x.plate_number.astype(int)))
    pos = {r.code: (r.code, r.ra, r.dec) for r in S.itertuples()}; asked = {os.path.basename(f)[:-7] for f in glob.glob(W + '/exp/*.csv.gz')}
    while True:
        t = table(); known = set(zip(t.series, t.platenum.astype(int))); miss = {c: p - known for c, p in P.items() if c not in asked}; pick = []
        for _ in range(5):
            if not miss: break
            c = max(miss, key=lambda k: len(miss[k]))
            if not miss[c]: break
            got = miss.pop(c); pick.append(c); miss = {k: v - got for k, v in miss.items()}
        if not pick: break
        with ThreadPoolExecutor(5) as ex: list(ex.map(q, [pos[c] for c in pick]))
        asked |= set(pick); print(time.strftime('%T'), 'asked', len(asked), 'stars still incomplete', sum(bool(v) for v in miss.values()), 'requests', api.count(), flush=True)
    t = table(); t.to_csv(W + '/plate_colors.csv.gz', index=False); print('plates', len(t), 'with a color term', int(t.medianColortermApass.notna().sum()))
