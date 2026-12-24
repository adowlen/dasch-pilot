"""Light curves by catalog number -> lcref/REF.csv.gz.  fetch_ref.py LIST.csv (columns ref_number, gsc_bin_index). The list must be frozen first."""
import gzip, os, sys
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import api
W = api.W; os.makedirs(W + '/lcref', exist_ok=True)
def one(a):
    f = f'{W}/lcref/{a[0]}.csv.gz'
    if os.path.exists(f): return True
    r = api.post('lightcurve', dict(refcat='apass', ref_number=int(a[0]), gsc_bin_index=int(a[1])))
    if r is None: return False
    with gzip.open(f + '.tmp', 'wt', 6) as g: g.write('\n'.join(r))
    os.rename(f + '.tmp', f); return True
T = list(pd.read_csv(sys.argv[1], dtype={'ref_number': str})[['ref_number', 'gsc_bin_index']].itertuples(index=False, name=None))
with ThreadPoolExecutor(4) as ex: ok = list(ex.map(one, T))
print('have', sum(ok), 'of', len(T), 'failed', [t[0] for t, o in zip(T, ok) if not o][:10], 'requests', api.count())
