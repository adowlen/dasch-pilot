#!/usr/bin/env python3
"""1. steady-star simulations: how much searching over the cut year inflates the raw chance.  2. the search itself, both directions (raw flags saved, not printed star by star).
3. what the search can test, star by star."""
import time, sys; from model import *
SL = {'coma', 'leo', 'rycnc', 'sgp', 'virgo'}; prim = S.index[(S.primary == 1) & ~S.offset_entry]; t0 = time.time(); NS = 200
sims = [[], []]; raw = []; T = []; grid = np.arange(1890, 1990, 5.)
for n, i in enumerate(prim):
    t, c, g, u, dk, dE = star(i); q = S.loc[i]
    if u.sum() < 5: T.append(dict(field=q.field, star=q['name'], listed=int(u.sum()), eligible=bool(q.eligible))); continue
    E = np.bincount(c, g * (g >= L.GMIN), NC); k = np.bincount(c, u, NC); rate = np.where(E > 0, k / np.maximum(E, 1e-9), 0)
    r = dict(field=q.field, star=q['name'], stdmag=round(q.stdmag, 2), median=round(float(q.mag), 2), nn_sep=round(q.nsep, 1), nn_dmag=round(q.ndm, 2), eligible=bool(q.eligible), listed=int(u.sum()), listed_before_1950=int(u[t <= 1950].sum()), listed_after_1950=int(u[t > 1950].sum()))
    su = np.sort(t[u])
    for rev, d in ((False, 'vanished'), (True, 'appeared')):
        sims[rev].append(L.simulate(t, c, g, rate, dk, dE, GRP, rev, NS, 7000000 * rev + i))
        p, e, eo, y, K, cut = L.stat(t, c, g, u, dk, dE, GRP, rev, np.nan)
        raw.append(dict(field=q.field, star=q['name'], i=i, direction=d, cut=cut, listed=K, expected=e, expected_own=eo, years=y, p_raw=p))
        ok = {}
        for Y in list(grid) + [1950.]:
            f = (t < Y) if rev else (t > Y); w = u & ~f; p, e, eo, y, K, _ = L.stat(t, c, g, w, dk, dE, GRP, rev, Y); s2 = su[su >= Y] if rev else su[su <= Y]
            ok[Y] = (p, e, eo, y, K, K >= 5 and y >= 10 and e >= 8, (len(s2) >= 100 and np.ptp(s2) >= 50) or q.field in SL)
        a = 'before' if rev else 'after'; v = ok[1950.]; r[f'expected_{a}_1950'] = round(v[1], 2); r[f'own_expected_{a}_1950'] = round(v[2], 2); r[f'p_{d}_1950'] = v[0]; r[f'cond_{d}_1950'] = v[5]; r[f'saved_{d}_1950'] = v[6]
        r[f'minp_{d}'] = min([x[0] for x in ok.values() if x[5]], default=1.); r[f'minp_{d}_saved'] = min([x[0] for x in ok.values() if x[5] and x[6]], default=1.)
    T.append(r)
    if n % 500 == 0: print(n, round(time.time() - t0), flush=True)
infl = {}
for rev, d in ((0, 'vanished'), (1, 'appeared')):
    x = np.concatenate(sims[rev]); np.save(f'cache/sims_{d}.npy', x[x < 1].astype(np.float32)); print(d, 'simulated histories', len(x), 'meeting the other conditions', int((x < 1).sum()))
    z = [(u, int((x <= u).sum())) for u in (1e-1, 1e-2, 1e-3, 3e-4, 1e-4, 3e-5, 1e-5, 3e-6, 1e-6)]; print('   raw chance -> true rate over all histories', [(u, m, '%.2g' % (m / len(x)), 'ratio %.2f' % (m / len(x) / u)) for u, m in z]); infl[d] = z
import json; json.dump(infl, open('cache/null.json', 'w')); pd.DataFrame(raw).to_csv('cache/raw_scan.csv', index=False); pd.DataFrame(T).to_csv('cache/testable_raw.csv', index=False)
R = pd.DataFrame(raw)
for d, g in R.groupby('direction'):
    w = g[(g.listed >= 5) & (g.years >= 10) & (g.expected >= 8)]; print(d, 'meeting conditions', len(w), {u: int((w.p_raw < u).sum()) for u in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6)})
print('DONE', round(time.time() - t0))
