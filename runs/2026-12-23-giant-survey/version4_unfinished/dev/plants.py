"""Planted fades in unaltered stand-ins: single ones as in version 3's test, and two to eight in one star. Versions 3 and 4 get the same planted magnitudes."""
import sys, time, multiprocessing as mp; from common import *
OUT, NS, K, MODE = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; GS = [float(x) for x in sys.argv[5].split(',')]
over = lambda e, a, b: min(e['end'], b) - max(e['start'], a) >= .5 * min(e['end'] - e['start'], b - a)
def several(s, D, w):
    y = s.year; i = np.zeros(len(y), bool)
    for a, b in w: i |= (y >= a) & (y <= b)
    m = s.mag + D * i; return np.where(i & (m > s.limit) & (s.limit > -99), np.nan, m)
def windows(r, n):
    for _ in range(1000):
        L = np.exp(r.uniform(np.log(.5), np.log(3.), n)); a = np.sort(r.uniform(1893, 1986 - L.max(), n)); w = [(x, x + l) for x, l in zip(a, L)]
        if all(w[k + 1][0] - w[k][1] >= 1 for k in range(n - 1)): return w
    return None
def enough(s, m, w):
    """plates enough to test it, detected or missing, judged without neighbors: 5 nights on 2 cameras inside"""
    z = fade3.Star.level(s, m)
    if z is None: return False
    k = (z[0] | z[1]) & (s.year >= w[0]) & (s.year <= w[1]); return len(set(s.night[k])) >= 5 and len(set(s.cam[k])) >= 2
def f(i):
    q = T.iloc[i]; a, b = star(q['name'], K); o = []; r = np.random.default_rng([11, i]); jobs = []
    if MODE == 'single': jobs = [(D, [(x, x + L)]) for D in (.7, 1., 2., 3.) for L in (.5, 1., 3., 8., 15.) for x in [r.uniform(1900, 1985 - L)]]
    else: jobs = [(D, windows(r, n)) for D in (1., 2., 3.) for n in (2, 4, 8)]
    for D, w in jobs:
        m = several(a, D, w); ok = [enough(a, m, x) for x in w]; res = [('v3', 10, a.fades(m))]; z = b.nights(m); res += [('v4', g, b.find(z, g=g)) for g in GS]
        for ver, g, e in res:
            hit = [any(over(x, *y) for x in e) for y in w]; o.append((q['name'], ver, g, D, len(w), round(w[0][1] - w[0][0], 2), sum(ok), sum(hit), sum(h and k for h, k in zip(hit, ok)), int(fade.periodic(e))))
    return o
if __name__ == '__main__':
    t0 = time.time(); r = np.random.default_rng(3); g = T[T.nnb >= 8]; pick = np.concatenate([r.permutation(g.index[g.kind == k])[:NS] for k in ('bright', 'faint')])
    with mp.Pool(2) as P: d = pd.DataFrame([y for x in P.imap(f, pick, chunksize=5) for y in x], columns=['name', 'ver', 'G', 'D', 'n', 'years', 'testable', 'hits', 'hits_testable', 'periodic']).merge(T[['name', 'kind', 'half', 'median']], on='name')
    d.to_csv(OUT, index=False); print(len(pick), 'stars', round(time.time() - t0), 's'); d['any'] = (d.hits > 0) & (d.periodic == 0); d['set_aside'] = (d.hits > 0) & (d.periodic == 1)
    c = ['kind', 'ver', 'G', 'D']; x = 'years' if MODE == 'single' else 'n'
    print('share of stars with at least one planted fade found'); print(d.pivot_table(index=c, columns=x, values='any').round(3).to_string())
    print('the same, only stars with a testable planted fade'); print(d[d.testable > 0].pivot_table(index=c, columns=x, values='any').round(3).to_string())
    s = d.groupby(c + [x])[['hits_testable', 'testable']].sum(); print('share of testable planted fades found'); print((s.hits_testable / s.testable).unstack().round(3).to_string())
