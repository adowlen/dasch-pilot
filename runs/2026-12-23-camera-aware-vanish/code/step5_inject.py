#!/usr/bin/env python3
"""Fake disappearances and appearances: 1,500 each, one per randomly drawn star, year uniform 1890-1990. Everything after (before) the year is
deleted, usable or flagged. 'strays' keeps usable detections more than 1 mag from the star's own median: listings that are probably not the star, which would survive a real loss."""
from explain import *
SL = {'coma', 'leo', 'rycnc', 'sgp', 'virgo'}; prim = S.index[(S.primary == 1) & ~S.offset_entry & (S.n_use >= 5)].values; rng = np.random.default_rng(20261223); nh = 200 * ((S.primary == 1) & ~S.offset_entry).sum(); out = []
sim = {d: np.sort(np.load(f'cache/sims_{d}.npy')) for d in ('vanished', 'appeared')}; pc = lambda p, d: max(p, (np.searchsorted(sim[d], np.float32(p), 'right') + 1) / nh)
for rev, d in ((False, 'vanished'), (True, 'appeared')):
    for i in rng.choice(prim, 1500, replace=False):
        Y = round(float(rng.uniform(1890, 1990)), 1); j, _ = donors(i); t, c, g, u, dk, dE = star(i, j=j); a, b = S.plo[i], S.phi[i]; far = t < Y if rev else t > Y; m = P['m'][a:b]; stray = u & far & (abs(m - S.mag[i]) > 1); r = dict(field=S.field[i], star=S['name'][i], direction=d, year=Y, median=round(float(S.mag[i]), 2), glare=round(S.glare[i], 2), eligible=bool(S.eligible[i]), listed_before=int((u & (t <= Y)).sum()), listed_after=int((u & (t > Y)).sum()), strays=int(stray.sum()))
        for tag, w in (('', u & ~far), ('_strays', (u & ~far) | stray)):
            if w.sum() < 5: r.update({'caught' + tag: False}); continue
            mg = float(np.median(m[w])); _, _, g2, _, dk2, dE2 = star(i, mag=mg, j=j); p, e, eo, y, K, cut = L.stat(t, c, g2, w, dk2, dE2, GRP, rev, np.nan); ok = K >= 5 and y >= 10 and e >= 8 and pc(p, d) < 1e-5; r['caught' + tag] = bool(ok)
            if tag == '': r.update(expected=round(e, 1), expected_own=round(eo, 1), years=round(y, 1), p_corrected=pc(p, d), saved=bool((w.sum() >= 100 and np.ptp(t[w]) >= 50) or S.field[i] in SL)); r['explained_as'] = explain(i, rev, Y, gone=True)['explanation'] if ok else ''
        out.append(r)
X = pd.DataFrame(out); X['saved'] = X.saved.fillna(False).astype(bool); X['clean'] = X.caught & (X.explained_as == 'UNEXPLAINED'); X.to_csv('injections.csv', index=False)
for d, g in X.groupby('direction'):
    print('\n', d, len(g), 'caught %.3f, and not explained away %.3f, with strays kept %.3f' % (g.caught.mean(), g.clean.mean(), g.caught_strays.mean()), '| would still have been saved %.3f; saved and caught %.3f; saved, caught and unexplained %.3f; saved, unexplained, strays kept %.3f' % (g.saved.mean(), (g.saved & g.caught).mean(), (g.saved & g.clean).mean(), (g.saved & g.clean & g.caught_strays).mean()))
    g = g.assign(dec=(g.year // 10 * 10).astype(int), gl=pd.cut(g.glare, [-10, -3, -1.5, -.5, 7], labels=['alone', 'mild', 'some glare', 'strong glare'])); f = lambda k: g.groupby(k, observed=True).agg(n=('caught', 'size'), caught=('caught', 'mean'), unexplained=('clean', 'mean'), strays=('caught_strays', 'mean'), saved=('saved', 'mean'), any_stray=('strays', lambda x: (x > 0).mean())).round(2).to_string(); print(f('dec')); print(f('gl')); print(g[g.caught].explained_as.value_counts().to_string())
