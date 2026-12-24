"""Same job as plate_colors.py, faster: many positions per round, new results added as they arrive. Stops when no star has an unknown plate it hasn't asked about."""
import glob, gzip, io, os, time, random
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import api, plate_colors as pc
W = api.W; S = pd.read_csv(W + '/samples.csv'); P = {}
def plates(r):
    x = pd.read_csv(f'{W}/lc/{r.code}.csv.gz', usecols=['series', 'plate_number', 'solution_number'], dtype={'series': str}); x = x[x.solution_number == 0]; return r.code, set((x.series + ':' + x.plate_number.astype(int).astype(str)))
P = dict(plates(r) for r in S.itertuples()); pos = {r.code: (r.code, r.ra, r.dec) for r in S.itertuples()}; asked = {os.path.basename(f)[:-7] for f in glob.glob(W + '/exp/*.csv.gz')}
key = lambda f: (lambda x: set((x.series + ':' + x.platenum.astype(int).astype(str))[x.solnum == 0]))(pd.read_csv(f, usecols=['series', 'platenum', 'solnum'], dtype={'series': str}))
known = set().union(*[key(f) for f in glob.glob(W + '/exp/*.csv.gz')]); miss = {c: p - known for c, p in P.items()}; print('loaded', len(P), 'plates wanted', len(set().union(*P.values())), 'missing', len(set().union(*miss.values())), flush=True)
while True:
    left = {c: v for c, v in miss.items() if v and c not in asked}; pick = []
    while left and len(pick) < 24:
        c = max(left, key=lambda k: len(left[k])); got = left.pop(c); pick.append(c); left = {k: v - got for k, v in left.items() if v - got}
    if not pick: break
    with ThreadPoolExecutor(5) as ex: list(ex.map(pc.q, [pos[c] for c in pick]))
    asked |= set(pick); new = set().union(*[key(f'{W}/exp/{c}.csv.gz') for c in pick if os.path.exists(f'{W}/exp/{c}.csv.gz')]); miss = {c: v - new for c, v in miss.items()}; print(time.strftime('%T'), 'positions', len(asked), 'plates missing', len(set().union(*miss.values())), 'stars incomplete', sum(bool(v) for v in miss.values()), flush=True)
t = pc.table(); t.to_csv(W + '/plate_colors.csv.gz', index=False); print('DONE plates', len(t), 'with a color term', int(t.medianColortermApass.notna().sum()))
