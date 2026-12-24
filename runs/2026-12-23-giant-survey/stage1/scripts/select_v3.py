"""Sample selection with the full plain pool and two kinds of comparison stars. Written before any survey light curve was fetched.
 wide GAIA... : join every plain candidate (all last digits) to Gaia, apply the same cuts, choose which need a DASCH lookup -> cat/candidates.csv
 freeze       : samples.csv, samples_key.csv, freeze.json.  tier A = plain star also matched in pulsation; tier B = matched in everything but pulsation"""
import hashlib, json, os, subprocess, sys, time
import numpy as np, pandas as pd
from scipy.optimize import linear_sum_assignment
W = 'WORK/giants'; SEED = 20261224; INDUS = 'APASS_J220044.7-542312'; TOL = dict(stdmag=.3, jk=.1, MK=.75, lgamp=.15); band = lambda d: np.floor((d + 90) / 15).clip(0, 11)
def rd(f): return pd.read_csv(f, dtype={'source_id': str, 'cc_flags': str})
def predict(m):
    """blue magnitude from Gaia G and color, fitted on stars already looked up"""
    q = m[m.stdmag.between(8, 17) & m.bp_rp.notna()]; A = lambda t: np.c_[np.ones(len(t)), t.g, t.bp_rp, t.bp_rp ** 2]; c = np.linalg.lstsq(A(q), q.stdmag, rcond=None)[0]; r = q.stdmag - A(q) @ c; k = abs(r) < 1.5; c = np.linalg.lstsq(A(q[k]), q.stdmag[k], rcond=None)[0]; r = q.stdmag - A(q) @ c; print('blue magnitude guess: 5-95% error', r.quantile([.05, .5, .95]).round(2).tolist(), 'n', len(q)); return lambda t: A(t) @ c
if sys.argv[1] == 'wide':
    a = pd.concat([pd.read_csv(W + '/in/candidates_irsa.csv', dtype={'cc_flags': str}), pd.read_csv(sys.argv[2], dtype={'cc_flags': str}).assign(file='plain')]).drop_duplicates('designation'); a.to_csv(W + '/in/candidates_irsa_all.csv', index=False)
    s = open(W + '/scripts/gaia_join.py').read().replace('candidates_irsa.csv', 'candidates_irsa_all.csv').replace("'/in/IN.csv'", "'/in/IN_all.csv'"); open('/tmp/gj.py', 'w').write(s); subprocess.check_call([sys.executable, '/tmp/gj.py', *sys.argv[3:]]); subprocess.check_call([sys.executable, W + '/scripts/select_samples.py', 'cuts', W + '/in/IN_all.csv'])
    c = rd(W + '/cat/candidates.csv'); c['band'] = band(c.dec); c.to_csv(W + '/cat/all_candidates.csv', index=False); d = pd.read_csv(W + '/cat/dasch.csv'); m = c.merge(d, on='designation'); c['guess'] = predict(m)(c)
    D = m[(m.label == 'dusty') & m.stdmag.between(10, 13) & (m.n_bright == 0) & (m.ref_text != INDUS)]; P = c[(c.label == 'plain') & c.guess.between(9.3, 13.7)].reset_index(drop=True); near = np.zeros((len(P), 2), bool)
    for b in range(12):
        i = np.where(P.band == b)[0]; q = D[D.band == b]
        if len(i) and len(q):
            u = P.iloc[i]; k = np.all([abs(u[t].values[:, None] - q[t].values) <= TOL[t] for t in ('jk', 'MK')], 0) & (abs(u.guess.values[:, None] - q.stdmag.values) <= 1); near[i, 1] = k.any(1); near[i, 0] = (k & (abs(u.lgamp.values[:, None] - q.lgamp.values) <= TOL['lgamp'])).any(1)
    r = np.random.default_rng(SEED); T1 = P[near[:, 0]]; T2 = P[near[:, 1] & ~near[:, 0]]; T2 = T2.iloc[r.permutation(len(T2))[:4000]]; print('dusty usable', len(D), '| plain that could match with pulsation', len(T1), '| without', int((near[:, 1] & ~near[:, 0]).sum()), 'taking', len(T2))
    pd.concat([c[c.label == 'dusty'], T1, T2]).to_csv(W + '/cat/candidates.csv', index=False)
else:
    assert not os.path.exists(W + '/samples.csv'), 'already frozen'
    c = rd(W + '/cat/all_candidates.csv').merge(pd.read_csv(W + '/cat/dasch.csv', dtype={'ref_number': str}), on='designation'); flow = [('looked up', c.label.value_counts().to_dict())]
    for n, f in (('DASCH entry within 3 arcsec', lambda d: d.ref_text.notna()), ('not the Indus star', lambda d: d.ref_text != INDUS), ('DASCH magnitude 10 to 13', lambda d: d.stdmag.between(10, 13)), ('no neighbor brighter than star + 2 within 60 arcsec', lambda d: d.n_bright == 0)): c = c[f(c)]; flow.append((n, c.label.value_counts().to_dict()))
    c = c.sort_values('designation').drop_duplicates('ref_text').reset_index(drop=True); r = np.random.default_rng(SEED); D = pd.read_csv(W + '/dusty_frozen.csv', dtype={'source_id': str, 'cc_flags': str, 'ref_number': str}); assert hashlib.sha256(open(W + '/dusty_frozen.csv', 'rb').read()).hexdigest() == json.load(open(W + '/dusty_freeze.json'))['sha256']; D['band'] = band(D.dec); c = c[(c.label == 'plain') & ~c.ref_text.isin(D.ref_text)]; P = c[c.label == 'plain']; P = P.iloc[r.permutation(len(P))].reset_index(drop=True)
    d = {k: D[k].values[:, None] - P[k].values[None] for k in TOL}; same = D.band.values[:, None] == P.band.values[None]; free = np.ones(len(P), bool); have = np.zeros(len(D), int); pairs = []
    for tier, keys in (('A', list(TOL)), ('B', ['stdmag', 'jk', 'MK'])):
        ok = same & np.all([abs(d[k]) <= TOL[k] + 1e-9 for k in keys], 0); dist = np.where(ok, np.sqrt(sum((d[k] / TOL[k]) ** 2 for k in keys)), 1e3)
        for _ in range(4):
            cost = np.where(free[None] & (have < 4)[:, None], dist, 1e3); i, j = linear_sum_assignment(cost); g = cost[i, j] < 1e3; pairs += [(a, b, tier) for a, b in zip(i[g], j[g])]; free[j[g]] = False; np.add.at(have, i[g], 1)
    D['set'] = range(len(D)); D['tier'] = 'D'; P['set'] = -1; P['tier'] = ''
    for a, b, t in pairs: P.loc[b, ['set', 'tier']] = [a, t]
    S = pd.concat([D, P[P.set >= 0]], ignore_index=True); S['code'] = [f'G{v:05d}' for v in np.random.default_rng([SEED, 7]).choice(np.arange(10000, 99999), len(S), replace=False)]; S = S.sort_values('code').reset_index(drop=True)
    S[['code', 'ref_text', 'ref_number', 'gsc_bin_index', 'ra', 'dec', 'stdmag']].to_csv(W + '/samples.csv', index=False); S[['code', 'label', 'tier', 'set', 'designation', 'source_id', 'jk', 'MK', 'kw4', 'ekw4', 'w4snr', 'amp', 'lgamp', 'parallax', 'color', 'g', 'bp_rp', 'band']].to_csv(W + '/samples_key.csv', index=False)
    def diffs(t): q = [(a, b) for a, b, u in pairs if u == t]; return {k: dict(mean_dusty_minus_plain=round(float(np.mean([d[k][x] for x in q])), 3), mean_abs=round(float(np.mean([abs(d[k][x]) for x in q])), 3)) for k in TOL} if q else {}
    cov = lambda t: len({a for a, _, u in pairs if t is None or u == t}); m = dict(frozen_utc=time.strftime('%FT%TZ', time.gmtime()), sha256={f: hashlib.sha256(open(f'{W}/{f}', 'rb').read()).hexdigest() for f in ('samples.csv', 'samples_key.csv')}, dusty=len(D), plain_A=sum(p[2] == 'A' for p in pairs), plain_B=sum(p[2] == 'B' for p in pairs), dusty_with_A_match=cov('A'), dusty_with_any_match=cov(None), share_with_A=round(cov('A') / len(D), 3), flow=flow, balance_A=diffs('A'), balance_B=diffs('B')); json.dump(m, open(W + '/freeze.json', 'w'), indent=1); print(json.dumps(m, indent=1))
