"""Catch rates on the survey's own stars: single flat fades planted in each star's real curve, with its real neighbors, judged by the locked search. Uses the locked code unchanged."""
import sys, zlib, numpy as np, pandas as pd, multiprocessing as mp
sys.path.insert(0, 'WORK/giants/v4/code'); import analyze4 as A
from conf import C, NB
import fade, fade3, fade4, neighbors4 as N, standins as SI, measure as M, depths4 as D4, json
j = json.load(open(A.LOCK)); A.G = j['G']; A.COLOR = M.colors(); A.RULES = M.rules(); least = [j['least_depth'][g] for g in D4.GROUPS4]; fade4.use_model(json.load(open(A.MODEL))); REPS = 5
def one(a):
    code, amp = a; amp = 0. if np.isnan(amp) else amp; g = D4.group(amp); t = A.read_table(f"{C['tables']}/{code}.csv.gz"); R = [A.neighbor(x.ref_text, x.ref_number, x.ra_deg, x.dec_deg) for x in pd.read_csv(f'{NB}/lists/{code}.csv').itertuples()]
    S = fade4.Star(fade3.usable(t), [x[1] for x in R]); r = np.random.default_rng([20261225, zlib.crc32(code.encode())]); o = []; k = sum(x[1] is not None for x in R)
    for D in (1., 2., 3.):
        for L in (1., 3., 8., 15.):
            for _ in range(REPS):
                a = r.uniform(1893, 1986 - L); w = (a, a + L); m, keep = fade4.plant(S, D, [w]); z = S.nights(m, keep); e, p = A.judge(S, m, A.G, z=z, mind=D4.shortest(amp)) if z is not None else ([], False)
                o.append((code, g, k, D, L, int(A.enough(S, m, keep, w)), int(any(x['depth'] >= least[g] - 1e-9 and A.hit(x, w, [w]) for x in e)), int(p)))
    return o
if __name__ == '__main__':
    print('least depths', least, 'G', A.G, flush=True); f, T = A.targets(); q = list(zip(T.code, T.amp)); q = q[:int(sys.argv[1])] if len(sys.argv) > 1 else q
    with mp.get_context('fork').Pool(2) as p: d = pd.DataFrame([x for y in p.imap(one, q, chunksize=8) for x in y], columns=['code', 'group', 'neighbors', 'depth', 'years', 'testable', 'hit', 'periodic'])
    if len(sys.argv) == 1: d.to_csv('WORK/giants/v4/survey_catch.csv.gz', index=False)
    d['caught'] = (d.hit & (d.periodic == 0)).astype(int); print(d.pivot_table(index='depth', columns='years', values='caught').round(2).to_string())
