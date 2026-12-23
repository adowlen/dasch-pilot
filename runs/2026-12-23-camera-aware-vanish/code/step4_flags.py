#!/usr/bin/env python3
"""Apply the correction for searching over the cut year, make the flag list, attach explanations."""
from explain import *
R = pd.read_csv('cache/raw_scan.csv'); out = []; prim = S.index[(S.primary == 1) & ~S.offset_entry]; nstar = len(prim); nh = 200 * nstar
for rev, d in ((False, 'vanished'), (True, 'appeared')):
    g = R[(R.direction == d) & (R.listed >= 5) & (R.years >= 10) & (R.expected >= 8)]; allsim = np.sort(np.load(f'cache/sims_{d}.npy'))
    for q in g.itertuples():
        t, c, gg, u, dk, dE = star(q.i); E = np.bincount(c, gg * (gg >= L.GMIN), NC); k = np.bincount(c, u, NC); rate = np.where(E > 0, k / np.maximum(E, 1e-9), 0)
        own = L.simulate(t, c, gg, rate, dk, dE, GRP, rev, 200, 7000000 * rev + q.i); n = np.searchsorted(allsim, np.float32(q.p_raw), 'right') - (own <= q.p_raw).sum()
        big = L.simulate(t, c, gg, rate, dk, dE, GRP, rev, 20000, 99 + q.i)
        r = dict(field=q.field, star=q.star, direction=d, median=round(float(S.mag[q.i]), 2), cut_year=round(q.cut, 2), listed=q.listed, years=round(q.years, 1), expected=round(q.expected, 1), expected_own_cameras=round(q.expected_own, 1), p_raw=q.p_raw, p_corrected=max(q.p_raw, (max(n, 0) + 1) / nh), steady_star_rate=float((big <= q.p_raw).mean()),
                 as_written_expected=round(L.stat(t, c, gg, u, dk, dE, GRP, rev, np.nan, False, True)[1], 1), nn=S.nn[q.i], nn_sep=round(S.nsep[q.i], 1), nn_dmag=round(S.ndm[q.i], 2), eligible=bool(S.eligible[q.i]), i=q.i)
        r['flag'] = r['p_corrected'] < 1e-5; r.update(explain(q.i, rev, q.cut)); far = (t < q.cut) if rev else (t > q.cut)
        r['cameras'] = '; '.join('%s %d/%.0f then 0/%.0f' % (us[a], u[(c == a) & ~far].sum(), gg[(c == a) & ~far].sum(), gg[(c == a) & far].sum()) for a in range(NC) if gg[(c == a) & far].sum() >= .5 or u[(c == a) & ~far].sum()); out.append(r)
F = pd.DataFrame(out).sort_values(['direction', 'p_corrected']); F.to_csv('cache/near_flags.csv', index=False); F[F.flag].drop(columns=['i', 'flag']).to_csv('flags.csv', index=False)
pd.set_option('display.width', 250); print(F.groupby('direction').flag.agg(['size', 'sum'])); print(F.drop(columns=['cameras']).T.to_string()); [print(q.direction, q.star, q.flag, q.cameras) for q in F.itertuples()]
