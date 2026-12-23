#!/usr/bin/env python3
"""Step 2. Apply definition.md: expected and listed stars per field x plate entry, blind verdicts,
shuffle test and split-half test.

Usage: find_blind.py REPO CACHE OUTDIR [--shuffles 20]
Reads CACHE/rows.npz and stars.csv (load_rows.py). Writes CACHE/entries.csv (every testable
entry) and OUTDIR/blind_plates.csv.
"""
import argparse, os
import numpy as np
import pandas as pd

METEOR = {'ad', 'ai', 'al', 'bi', 'darnor', 'darsou', 'fa', 'ka', 'kb', 'kh', 'meteor', 'pz'}
MARGIN, PMIN, EMIN, BLIND, NEAR, PRIOR = 1.5, .7, 5, .1, .3, 4

def load(repo, cache):
    z = np.load(os.path.join(cache, 'rows.npz')); S = pd.read_csv(os.path.join(cache, 'stars.csv')); off = set(pd.read_csv(os.path.join(repo, 'data', 'offset-entries', 'offset_entries.csv')).star)
    # 226 cached stars were never screened, so no file names their field; they are left out
    S['ref'] = np.fmax(S.stdmag.where(S.stdmag < 30), S['median']); S['skip'] = S.star.isin(off) | ~np.isfinite(S.ref) | S.field.isna()
    f, names = pd.factorize(S.field.fillna('')); s = z['star']; keep = ~S['skip'].values[s] & ~np.isin(z['series'][z['ser']], list(METEOR)) & np.isfinite(z['lim'])
    keep &= z['lim'] - S.ref.values[s] >= MARGIN
    D = {k: z[k][keep] for k in ('star', 'ser', 'plate', 'sol', 'mos', 'jd', 'lim', 'mag', 'listed', 'use')}; D['field'] = f[D['star']]
    key = (((D['field'].astype(np.int64) * 200 + D['ser']) * 200000 + D['plate']) * 40 + D['mos']) * 100 + D['sol']; assert D['mos'].max() < 40 and D['sol'].max() < 100 and D['plate'].max() < 200000
    D['key'], D['e'] = np.unique(key, return_inverse=True); D['ss'] = D['star'].astype(np.int64) * 200 + D['ser']; D['u'], D['g'] = np.unique(D['ss'], return_inverse=True)
    return D, S, names, z['series']

def expected(D, det, ref=None):
    """p for each row: leave-one-out listed share of this star in this series, pulled toward the star's
    share over all series. Only rows in ref (entries not called blind) set the share."""
    r = np.ones(len(det)) if ref is None else ref.astype(float); d = det * r; g, s = D['g'], D['star']; n, k = np.bincount(g, r), np.bincount(g, d); N, K = np.bincount(s, r), np.bincount(s, d)
    base = (K[s] - d) / np.maximum(N[s] - r, 1); return (k[g] - d + PRIOR * base) / (n[g] - r + PRIOR)

def settle(D, det, rounds=20):
    """repeat: leave blind and nearly blind entries out of the shares, until the list stops changing"""
    ref = np.ones(len(det), bool)
    for i in range(rounds):
        E, K, N = tally(D, det, None, ref); bad = (E >= EMIN) & (K <= NEAR * E); new = ~bad[D['e']]
        if i == 0: first = (int(((E >= EMIN) & (K <= BLIND * E)).sum()), int((E >= EMIN).sum()))
        if (new == ref).all(): break
        ref = new
    return ref, i, first

def tally(D, det, w=None, ref=None):
    p = expected(D, det, ref); use = p >= PMIN
    if w is not None: use = use & w
    m = len(D['key']); return np.bincount(D['e'], p * use, m), np.bincount(D['e'], det * use, m), np.bincount(D['e'], use, m)

def rows_cover(cache, D, S):
    """share of the field's cached stars that have any row (listed or not) on the entry: below 1, DASCH gives rows for only part of the field"""
    z = np.load(os.path.join(cache, 'rows.npz')); f, names = pd.factorize(S.field.fillna('')); fr = f[z['star']]
    key = (((fr.astype(np.int64) * 200 + z['ser']) * 200000 + z['plate']) * 40 + z['mos']) * 100 + z['sol']; i = np.searchsorted(D['key'], key); i[i == len(D['key'])] = 0; ok = D['key'][i] == key
    n = np.bincount(i[ok], minlength=len(D['key'])); first = np.unique(D['e'], return_index=True)[1]; return n / np.bincount(f)[D['field'][first]]

def shuffle(D, det, rng):
    o1 = np.argsort(D['g'], kind='stable'); o2 = np.lexsort((rng.random(len(det)), D['g'])); x = np.empty_like(det); x[o1] = det[o2]; return x

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('repo'); a.add_argument('cache'); a.add_argument('out'); a.add_argument('--shuffles', type=int, default=20); a = a.parse_args()
    D, S, names, series = load(a.repo, a.cache); det = D['listed'].astype(float); print('tested rows', len(det), 'stars', len(np.unique(D['star'])), 'listed share %.3f' % det.mean())
    ref, rounds, fr = settle(D, det); print('first run (as written): blind %d of %d testable; stable after %d rounds' % (*fr, rounds)); E, K, N = tally(D, det, None, ref); p = expected(D, det, ref); first = np.unique(D['e'], return_index=True)[1]
    T = pd.DataFrame(dict(field=names[D['field'][first]], series=series[D['ser'][first]], plate=D['plate'][first], mosaic=D['mos'][first], solution=D['sol'][first], date_jd=D['jd'][first].round(5), year=np.round(2000 + (D['jd'][first] - 2451545) / 365.25, 2), stars=N, expected=E, listed=K.astype(int), cover=rows_cover(a.cache, D, S)))
    T['limit'] = np.round(pd.Series(D['lim']).groupby(D['e']).median().values, 1); normal = (abs(D['mag'] - S['median'].values[D['star']]) < .5) & D['use']; T['listed_normal'] = np.bincount(D['e'], normal * (p >= PMIN), len(E)).astype(int)
    low = np.full(len(E), 99.); q = (p >= PMIN) & (det == 0); np.minimum.at(low, D['e'][q], S.ref.values[D['star'][q]]); T['brightest_missing'] = np.where(low < 99, low, np.nan).round(1)
    T = T[E >= EMIN].copy(); T['share'] = (T.listed / T.expected).round(3); T['verdict'] = np.where(T.listed <= BLIND * T.expected, 'blind', np.where(T.listed <= NEAR * T.expected, 'nearly blind', 'normal'))
    ent = ['series', 'plate', 'mosaic', 'solution']; g = T.groupby(ent); T['fields_testable'] = g.field.transform('size'); T['fields_blind'] = (T.verdict == 'blind').groupby([T[c] for c in ent]).transform('sum')
    T['kind'] = np.where(T.solution >= 50, 'exposure unknown', np.where(T.solution > 0, 'extra solution', np.where(T.cover > .9, 'whole field', 'part of field')))
    T['expected'] = T.expected.round(1); T.to_csv(os.path.join(a.cache, 'entries.csv'), index=False)
    W = pd.read_csv(os.path.join(a.repo, 'data', 'plate-dates', 'wrong_dates.csv'))[['series', 'plate']].drop_duplicates().assign(wrong_date=True); B = T[T.verdict == 'blind'].merge(W, how='left', on=['series', 'plate']); B['wrong_date'] = B.wrong_date.eq(True)
    B['seen_elsewhere'] = B.fields_blind < B.fields_testable; B = B.sort_values(ent + ['field'])
    def tidy(x): x = x.drop(columns=['share', 'verdict']); x['solution'] = x.solution.where(x.solution < 50, -1); x['cover'] = x.cover.round(2); return x
    tidy(B).to_csv(os.path.join(a.out, 'blind_plates.csv'), index=False); tidy(T[T.verdict == 'nearly blind'].sort_values(ent + ['field'])).to_csv(os.path.join(a.out, 'nearly_blind_plates.csv'), index=False)
    print(pd.crosstab(T.kind, T.verdict))
    q = p >= PMIN; v = np.where(E < EMIN, 'untestable', np.where(K <= BLIND * E, 'blind', np.where(K <= NEAR * E, 'nearly blind', 'normal')))[D['e']]; v = np.where((D['sol'] > 0) & (D['sol'] < 50) & (v != 'blind'), 'extra solution, not testable', v)
    o = pd.DataFrame(dict(v=v[q], miss=det[q] == 0, chance=1 - p[q])).groupby('v').agg(rows=('miss', 'size'), missing=('miss', 'sum'), usual_missing=('chance', 'sum')); print(o.assign(share_of_missing=o.missing / o.missing.sum()).round(3))
    print('testable entries', len(T), 'different plates', len(T[['series', 'plate']].drop_duplicates())); print(T.verdict.value_counts().to_dict(), 'blind plates', len(B[['series', 'plate']].drop_duplicates()))
    known = pd.read_csv(os.path.join(a.repo, 'runs', '2026-12-23-dimming-batch14', 'plates_with_no_stars.csv')).plate; q = T.series + T.plate.astype(str); print(T[q.isin(set(known))].to_string())
    rng = np.random.default_rng(20261223)
    def shuffled(DD, dd, label, st):
        fp = []
        for _ in range(a.shuffles):
            x = shuffle(DD, dd, rng); r = settle(DD, x)[0] if st else None; e, k, _n = tally(DD, x, None, r); t = e >= EMIN; fp.append((int(t.sum()), int((k[t] <= BLIND * e[t]).sum()), int((k[t] <= NEAR * e[t]).sum())))
        fp = np.array(fp); print('shuffled, %s: testable %.0f, blind per shuffle mean %.2f max %d, blind or nearly mean %.2f' % (label, fp[:, 0].mean(), fp[:, 1].mean(), fp[:, 1].max(), fp[:, 2].mean()))
    shuffled(D, det, 'all plates, as planned', True)
    G = {k: v[ref] for k, v in D.items() if k not in ('key', 'u')}; G['key'] = D['key']; shuffled(G, det[ref], 'blind plates left out', False)
    half = rng.random(len(S)) < .5; r = []
    for A in (half, ~half):
        w = A[D['star']]; H = {k: v[w] for k, v in D.items() if k not in ('key', 'u')}; H['key'] = D['key']; rh = settle(H, det[w])[0]; e1, k1, _n = tally(H, det[w], None, rh)
        b1 = (e1 >= EMIN) & (k1 <= BLIND * e1); O = {k: v[~w] for k, v in D.items() if k not in ('key', 'u')}; O['key'] = D['key']; bad = (e1 >= EMIN) & (k1 <= NEAR * e1); e2, k2, _n = tally(O, det[~w], None, ~bad[O['e']])
        t = (e1 >= EMIN) & (e2 >= EMIN); b = t & b1; r.append((int(t.sum()), int(b.sum()), int((k2[b] <= BLIND * e2[b]).sum()), int((k2[b] <= NEAR * e2[b]).sum()), round(k2[b].sum() / max(e2[b].sum(), 1e-9), 3), round(k2[t & ~b].sum() / e2[t & ~b].sum(), 3)))
    print('split halves (both testable, blind in one half, also blind in the other, also blind or nearly, share listed in other half, same for not-blind):', r)
