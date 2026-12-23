#!/usr/bin/env python3
"""testable.csv, the past Program C flags, the check of predictions against what was listed, limits, and one unscored extra (stray listings ignored)."""
import glob, json, sys; from explain import *
SL = ['coma', 'leo', 'rycnc', 'sgp', 'virgo']; nstar = int(((S.primary == 1) & ~S.offset_entry).sum()); nh = 200 * nstar; sim = {d: np.sort(np.load(f'cache/sims_{d}.npy')) for d in ('vanished', 'appeared')}; pc = lambda p, d: np.maximum(p, (np.searchsorted(sim[d], np.asarray(p, np.float32), 'right') + 1) / nh)
T = pd.read_csv('cache/testable_raw.csv')
for d in ('vanished', 'appeared'):
    p = T[f'p_{d}_1950'].fillna(1); T[f'testable_{d}_1950'] = (T[f'cond_{d}_1950'].fillna(False).astype(bool)) & (pc(p, d) < 1e-5); T[f'saved_{d}_1950'] = T[f'saved_{d}_1950'].fillna(False).astype(bool); T[f'testable_{d}_any_year'] = pc(T[f'minp_{d}'].fillna(1), d) < 1e-5; T[f'testable_{d}_any_year_and_saved'] = pc(T[f'minp_{d}_saved'].fillna(1), d) < 1e-5
print('stars searched (C12 applied)', nstar, 'with 5+ listings', int((T.listed >= 5).sum()), 'eligible', int(T.eligible.sum()))
for d in ('vanished', 'appeared'): print(d, {k: (int(T[k].sum()), 'eligible', int((T[k] & T.eligible).sum())) for k in (f'testable_{d}_1950', f'testable_{d}_any_year', f'testable_{d}_any_year_and_saved')}, 'testable at 1950 and saved', int((T[f'testable_{d}_1950'] & T[f'saved_{d}_1950']).sum()))
print('expected after 1950 under 8:', int((T.expected_after_1950 < 8).sum()), ' expected before 1950 under 8:', int((T.expected_before_1950 < 8).sum())); print(T[['expected_after_1950', 'expected_before_1950', 'listed_before_1950', 'listed_after_1950']].describe().round(1).to_string())
# prediction check
for a, b in (('after', 'before'),):
    for x, y in (('expected_after_1950', 'listed_after_1950'), ('expected_before_1950', 'listed_before_1950')):
        q = T[T[x] >= 8]; r = q[y] / q[x]; print(x, 'stars', len(q), 'listed/expected percentiles 0.1,1,5,25,50,75,95,99', np.percentile(r, [.1, 1, 5, 25, 50, 75, 95, 99]).round(2))
keep = [c for c in T.columns if not c.startswith('minp') and not c.startswith('cond')]; T[keep].to_csv('testable.csv', index=False)
# past flags
R = []; repo = 'REPO/runs/'
for f in sorted(glob.glob(repo + '*vanished-batch*/*/stats.jsonl') + glob.glob(repo + '2026-12-21-vanished-screen/stats.jsonl')):
    for l in open(f):
        s = json.loads(l)
        if str(s.get('status', '')).startswith('candidate_vanished'): R.append(dict(field=s.get('field') or (f.split('/')[-2] if 'batch' in f else 'rycnc'), star=s['ref_text'], old_expected=s['early_det_frac_deep'] * s['n_deep_after_last'], old_fraction=s['early_det_frac_deep'], late_deep=s['n_deep_after_last'], last=s['t_last_det'], early=s['n_early_det']))
R = pd.DataFrame(R).drop_duplicates('star'); print('past flags', len(R)); ix = {n: i for i, n in enumerate(S['name'])}; rows = []
for q in R.itertuples():
    r = dict(field=q.field, star=q.star, last_listed=round(q.last, 1), old_expected=round(q.old_expected, 1), curve_on_disk=q.star in ix and np.isfinite(S.ra_deg[ix.get(q.star, 0)]))
    if r['curve_on_disk']:
        i = ix[q.star]; t, c, g, u, dk, dE = star(i); p, e, eo, y, K, cut = L.stat(t, c, g, u, dk, dE, GRP, False, np.nan); r.update(primary=bool(S.primary[i]), listed=K, corrected_expected=round(e, 1), from_own_cameras=round(eo, 1), as_written_expected=round(L.stat(t, c, g, u, dk, dE, GRP, False, np.nan, False, True)[1], 1), p_raw=p, p_corrected=float(pc(p, 'vanished')), nn_sep=round(S.nsep[i], 1), nn_dmag=round(S.ndm[i], 1), cut=round(cut, 1))
    rows.append(r)
R = pd.DataFrame(rows); R.to_csv('past_flags.csv', index=False); print(R.to_string()); h = R[R.curve_on_disk]; print('on disk', len(h), 'median old', h.old_expected.median(), 'corrected', h.corrected_expected.median(), 'under 8 old/new', int((h.old_expected < 8).sum()), int((h.corrected_expected < 8).sum()), 'sum', h.old_expected.sum(), h.corrected_expected.sum())
# limits
X = pd.read_csv('injections.csv'); n5 = int((T.listed >= 5).sum())
for d, lo, hi in (('vanished', 1890, 1990), ('vanished', 1940, 1980), ('appeared', 1890, 1990), ('appeared', 1900, 1940)):
    g = X[(X.direction == d) & X.year.between(lo, hi)]; a = g.saved & g.clean; b = a & g.caught_strays; c = g.clean; print(d, lo, hi, 'n', len(g), 'catch %.3f saved&unexplained %.3f strays %.3f' % (c.mean(), a.mean(), b.mean()), '95%% limit: %.4f%% (strays %.4f%%); ignoring the saving rule %.4f%%' % (300 / n5 / a.mean(), 300 / n5 / b.mean(), 300 / n5 / c.mean()))
# unscored extra: only listings within 1 mag of the star's median count
prim = S.index[(S.primary == 1) & ~S.offset_entry & (S.n_use >= 5)]; E = []
for i in prim:
    t, c, g, u, dk, dE = star(i); a, b = S.plo[i], S.phi[i]; w = u & (abs(P['m'][a:b] - S.mag[i]) < 1)
    if w.sum() == u.sum(): continue
    for rev, d in ((False, 'vanished'), (True, 'appeared')):
        p, e, eo, y, K, cut = L.stat(t, c, g, w, dk, dE, GRP, rev, np.nan, True)
        if K >= 5 and y >= 10 and e >= 8 and pc(p, d) < 1e-5: far = t < cut if rev else t > cut; E.append(dict(direction=d, field=S.field[i], star=S['name'][i], median=round(float(S.mag[i]), 2), cut=round(cut, 1), listed=K, expected=round(e, 1), p=p, strays=int((u & far).sum()), stray_mags=' '.join('%.1f' % z for z in P['m'][a:b][u & far][:12]), **{k: v for k, v in explain(i, rev, cut).items() if k in ('motion', 'catalog_motion', 'under_neighbor_normal', 'flagged_far_at_star', 'explanation')}, nn_sep=round(S.nsep[i], 1), nn_dmag=round(S.ndm[i], 1)))
E = pd.DataFrame(E); E.to_csv('extra_strays_ignored.csv', index=False); print('extra: ', len(E)); print(E.to_string())
