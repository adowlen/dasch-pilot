"""Plan v2 sample selection. Two steps, both before any light curve is fetched.
 cuts  IN.csv   : catalog cuts -> cat/candidates.csv (label dusty/plain) and cat/cutflow_catalog.csv
 match          : needs cat/dasch.csv (from dasch_match.py) -> samples.csv, samples_key.csv, freeze.json
IN.csv columns: designation,ra,dec,glat,j,k,ksig,w4,w4sig,w4snr,cc_flags,ext_flg,source_id,parallax,g,g_flux,g_flux_err,g_n_obs"""
import hashlib, json, os, sys, time
import numpy as np, pandas as pd
W = os.environ.get('GIANTS', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); SEED = 20261223; INDUS = 'APASS_J220044.7-542312'
TOL = dict(stdmag=.3, jk=.1, MK=.75, lgamp=.15)
def cuts(fn):
    x = pd.read_csv(fn, dtype={'cc_flags': str, 'source_id': str}); flow = [('catalog rows', len(x))]
    def keep(name, m):
        nonlocal x; x = x[m.fillna(False)].copy(); flow.append((name, len(x)))
    x['jk'] = x.j - x.k; x['kw4'] = x.k - x.w4; x['ekw4'] = np.hypot(x.ksig, x.w4sig)
    keep('J-K 0.7 to 1.3', x.jk.between(.7, 1.3)); keep('|b| > 15', x.glat.abs() > 15)
    keep('clean AllWISE flags (cc 0000, ext 0)', (x.cc_flags.str.zfill(4) == '0000') & (x.ext_flg == 0)); keep('W4 signal >= 10', x.w4snr >= 10)
    keep('K error known', x.ksig.notna()); keep('positive Gaia parallax', x.parallax > 0)
    x['MK'] = x.k + 5 * np.log10(x.parallax) - 10; keep('absolute K < -3', x.MK < -3)
    x['amp'] = x.g_flux_err / x.g_flux * np.sqrt(x.g_n_obs); x['lgamp'] = np.log10(x.amp); keep('Gaia scatter known', np.isfinite(x.lgamp))
    x['label'] = np.where(x.kw4 - 2 * x.ekw4 >= .55, 'dusty', np.where(x.kw4 + x.ekw4 < .40, 'plain', '')); keep('dusty or plain', x.label != '')
    x = x.drop_duplicates('designation'); os.makedirs(W + '/cat', exist_ok=True); x.to_csv(W + '/cat/candidates.csv', index=False)
    pd.DataFrame(flow, columns=['cut', 'left']).to_csv(W + '/cat/cutflow_catalog.csv', index=False); print(flow); print(x.label.value_counts().to_dict())
def match(ratio=4, maxd=400):
    if os.path.exists(W + '/samples.csv'): raise SystemExit('samples.csv is frozen; refusing to overwrite')
    c = pd.read_csv(W + '/cat/candidates.csv', dtype={'source_id': str}).merge(pd.read_csv(W + '/cat/dasch.csv', dtype={'ref_number': str}), on='designation'); flow = [('looked up in DASCH', c.label.value_counts().to_dict())]
    for name, f in (('DASCH entry within 3 arcsec', lambda d: d.ref_text.notna()), ('not the Indus star', lambda d: d.ref_text != INDUS), ('DASCH magnitude 10 to 13', lambda d: d.stdmag.between(10, 13)), ('no neighbor within 60 arcsec brighter than star + 2', lambda d: d.n_bright == 0)):
        c = c[f(c)]; flow.append((name, c.label.value_counts().to_dict()))
    c = c.sort_values('designation').drop_duplicates('ref_text').reset_index(drop=True); c['band'] = np.floor((c.dec + 90) / 15).clip(0, 11)
    rng = np.random.default_rng(SEED); D = c[c.label == 'dusty']; D = D.iloc[rng.permutation(len(D))[:maxd]].reset_index(drop=True); P = c[c.label == 'plain']; P = P.iloc[rng.permutation(len(P))].reset_index(drop=True)
    d = {k: (D[k].values[:, None] - P[k].values[None]) for k in TOL}; ok = np.all([abs(d[k]) <= TOL[k] + 1e-9 for k in TOL], 0) & (D.band.values[:, None] == P.band.values[None]); dist = np.sqrt(sum((d[k] / TOL[k]) ** 2 for k in TOL)); dist[~ok] = np.inf
    # optimal assignment, one plain star per dusty star per round, so that as many dusty stars as possible get a match first
    from scipy.optimize import linear_sum_assignment
    free = np.ones(len(P), bool); pairs = []
    for r in range(ratio):
        cost = np.where(np.isfinite(dist) & free, dist, 1e3)
        if not len(D) or not free.any(): break
        i, j = linear_sum_assignment(cost); g = cost[i, j] < 1e3; pairs += [(a, b, r) for a, b in zip(i[g], j[g])]; free[j[g]] = False
    D['set'] = range(len(D)); P['set'] = -1
    for a, b, _ in pairs: P.loc[b, 'set'] = a
    S = pd.concat([D, P[P.set >= 0]], ignore_index=True); n = pd.Series([a for a, _, _ in pairs]).value_counts()
    codes = [f'G{v:05d}' for v in np.random.default_rng([SEED, 7]).choice(np.arange(10000, 99999), len(S), replace=False)]; S['code'] = codes; S = S.sort_values('code').reset_index(drop=True)
    pub = S[['code', 'ref_text', 'ref_number', 'gsc_bin_index', 'ra', 'dec', 'stdmag']]; pub.to_csv(W + '/samples.csv', index=False)
    S[['code', 'label', 'set', 'designation', 'source_id', 'jk', 'MK', 'kw4', 'ekw4', 'w4snr', 'amp', 'lgamp', 'parallax', 'color', 'band']].to_csv(W + '/samples_key.csv', index=False)
    h = {f: hashlib.sha256(open(f'{W}/{f}', 'rb').read()).hexdigest() for f in ('samples.csv', 'samples_key.csv')}
    m = dict(frozen_utc=time.strftime('%FT%TZ', time.gmtime()), sha256=h, dusty=len(D), plain=int((P.set >= 0).sum()), dusty_with_a_match=int(len(n)), match_share=round(len(n) / max(len(D), 1), 3), dusty_with_full_ratio=int((n >= ratio).sum()), flow=flow)
    q = [(a, b) for a, b, _ in pairs]; m['mean_abs_diff'] = {k: round(float(np.mean([abs(d[k][a, b]) for a, b in q])), 3) for k in TOL} if q else {}; m['mean_signed_diff_dusty_minus_plain'] = {k: round(float(np.mean([d[k][a, b] for a, b in q])), 3) for k in TOL} if q else {}
    json.dump(m, open(W + '/freeze.json', 'w'), indent=1); print(json.dumps(m, indent=1))
if __name__ == '__main__': cuts(sys.argv[2]) if sys.argv[1] == 'cuts' else match()
