"""One light curve per frozen star -> lc/CODE.csv.gz. Refuses to run unless samples.csv matches its frozen hash.
fetch.py samples | fetch.py checks (checks also needs check_dates.csv, written first)"""
import csv, gzip, hashlib, json, os, sys
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import api
W = api.W
def one(a):
    code, ref, gsc = a; f = f'{W}/lc/{code}.csv.gz'
    if os.path.exists(f): return True
    r = api.post('lightcurve', dict(refcat='apass', ref_number=int(ref), gsc_bin_index=int(gsc)))
    if r is None: return False
    with gzip.open(f + '.tmp', 'wt', 6) as g: g.write('\n'.join(r))
    os.rename(f + '.tmp', f); return True
if __name__ == '__main__':
    z = json.load(open(W + '/freeze.json'))
    for f, h in z['sha256'].items(): assert hashlib.sha256(open(f'{W}/{f}', 'rb').read()).hexdigest() == h, f + ' changed since it was frozen'
    if sys.argv[1] == 'checks': assert os.path.exists(W + '/check_dates.csv'); c = pd.read_csv(W + '/check_ids.csv'); T = [('CHK_' + r.star.replace(' ', '_'), r.ref_number, r.gsc_bin_index) for r in c.itertuples()]
    else: T = list(pd.read_csv(W + '/samples.csv')[['code', 'ref_number', 'gsc_bin_index']].itertuples(index=False, name=None))
    with ThreadPoolExecutor(5) as ex: ok = list(ex.map(one, T))
    print('light curves', sum(ok), 'of', len(T), 'failed', [t[0] for t, o in zip(T, ok) if not o][:20], 'requests', api.count())
