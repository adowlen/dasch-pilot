"""DASCH querycat for every candidate -> cat/dasch.csv. Resumable. One request per star.
Entry = nearest within 3 arcsec; any other entry within 3 arcsec is noted. Neighbors without a magnitude are counted, not used."""
import csv, io, math, os, sys
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import api
W = api.W; OUT = W + '/cat/dasch.csv'; COL = ['designation', 'ref_text', 'ref_number', 'gsc_bin_index', 'stdmag', 'color', 'sep', 'n_within3', 'n_bright', 'n_nomag']
def one(a):
    n, ra, dec = a; q = api.post('querycat', dict(refcat='apass', ra_deg=ra, dec_deg=dec, radius_arcsec=75))
    if q is None: return None
    R = []
    for r in csv.DictReader(io.StringIO('\n'.join(q))):
        d = float(r['dec_deg']); dx = ((float(r['ra_deg']) - ra + 180) % 360 - 180) * math.cos(math.radians(dec)) * 3600; dy = (d - dec) * 3600; R.append((math.hypot(dx, dy), dx, dy, float(r['stdmag'] or 'nan'), r))
    N = sorted([r for r in R if r[0] <= 3], key=lambda r: r[0])
    if not N: return [n] + [''] * 6 + [0, 0, 0]
    b = N[0]; o = [r for r in R if r is not b and math.hypot(r[1] - b[1], r[2] - b[2]) <= 60]
    return [n, b[4]['ref_text'], b[4]['ref_number'], b[4]['gsc_bin_index'], b[3], b[4]['color'], round(b[0], 2), len(N), sum(r[3] < b[3] + 2 for r in o), sum(r[3] != r[3] for r in o)]
if __name__ == '__main__':
    c = pd.read_csv(W + '/cat/candidates.csv'); done = set(pd.read_csv(OUT).designation) if os.path.exists(OUT) else set(); T = [t for t in c[['designation', 'ra', 'dec']].itertuples(index=False, name=None) if t[0] not in done]
    f = open(OUT, 'a', newline=''); w = csv.writer(f)
    if not done: w.writerow(COL)
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(one, T):
            if r: w.writerow(r); f.flush()
    print('done', len(T), 'requests so far', api.count())
