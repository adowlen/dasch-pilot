"""Sort the counted stars by the rule in plan.md, then get a limit for each kind."""
import sys, numpy as np, pandas as pd
D = sys.argv[1]; INJ = sys.argv[2]   # this folder; all_injections.csv from the limit audit
S = pd.read_csv(D + '/stars.csv'); G = pd.read_csv(D + '/gaia_near_stars.csv.gz', dtype={'source_id': str})
G = G.merge(S[['star', 'ra', 'dec', 'stdmag']], on='star', suffixes=('', '_dasch'))
dt = 2000.0 - 2016.0                 # DASCH catalog positions are for 2000
c = np.cos(np.radians(G.dec_dasch))
def sep(t):
    x = ((G.ra - G.ra_dasch + 180) % 360 - 180) * c * 3600 + G.pmra.fillna(0) / 1000 * t
    y = (G.dec - G.dec_dasch) * 3600 + G.pmdec.fillna(0) / 1000 * t
    return np.hypot(x, y)
G['sep2000'] = sep(dt); G['sep2016'] = sep(0)
G['sepmin'] = G[['sep2000', 'sep2016']].min(axis=1)
G['dmag'] = G.stdmag - G.phot_g_mean_mag
M = G[(G.sepmin <= 3) & G.dmag.between(-0.7, 3)].sort_values('phot_g_mean_mag').drop_duplicates('star')
T = S.merge(M.drop(columns=['ra', 'dec', 'ra_dasch', 'dec_dasch', 'stdmag']), on='star', how='left')

def kind(cut=3.5, blue=0.95, dust=False):
    g = T.phot_g_mean_mag - (T.ag_gspphot.fillna(0) if dust else 0)
    col = T.bp_rp - (0.5 * T.ag_gspphot.fillna(0) if dust else 0)
    with np.errstate(all='ignore'):
        MG = g + 5 * np.log10(T.parallax / 100)
        lo = g + 5 * np.log10((T.parallax + 2 * T.parallax_error) / 100)   # nearest it could be: faintest M_G
        hi = g + 5 * np.log10((T.parallax - 2 * T.parallax_error) / 100)   # farthest: brightest M_G
    hi = hi.where(T.parallax - 2 * T.parallax_error > 0, -np.inf)
    k = pd.Series('cannot tell', T.index)
    ok = T.source_id.notna() & T.parallax.notna() & T.bp_rp.notna()
    k[ok & (col < blue)] = 'dwarf'
    k[ok & (col >= blue) & (lo < cut)] = 'red giant'
    k[ok & (col >= blue) & (hi >= cut)] = 'dwarf'
    k[~T.source_id.notna()] = 'no Gaia match'
    return k, MG
T['kind'], T['abs_G'] = kind()
print(T.kind.value_counts().to_string())
I = pd.read_csv(INJ, low_memory=False); I = I[I.star.isin(S.star)].merge(T[['star', 'kind', 'bp_rp']], on='star')
def limit(sel, name):
    n = int(sel.sum()); i = I[I.star.isin(T.star[sel])]
    if not n or not len(i): return dict(group=name, stars=n, planted_fades=len(i))
    r = i.hit.astype(bool).mean(); e = n * r
    return dict(group=name, stars=n, planted_fades=len(i), catch_rate=round(r, 4), effective_stars=round(e), limit_pct=round(300 / e, 4) if e else None)
g = T.kind == 'red giant'
R = pd.DataFrame([limit(T.star.notna(), 'all'), limit(T.kind == 'dwarf', 'dwarf'), limit(g, 'red giant'),
    limit(g & T.bp_rp.between(1.1, 1.8, inclusive='left'), 'K giant'), limit(~T.kind.isin(['dwarf', 'red giant']), 'unsorted')])
print(R.to_string(index=False)); R.to_csv(D + '/limits_by_kind.csv', index=False)
V = []
for name, kw in {'rule': {}, 'line at 3.0': dict(cut=3.0), 'line at 4.0': dict(cut=4.0), 'color 0.90': dict(blue=.9), 'color 1.00': dict(blue=1.), 'dust corrected': dict(dust=True)}.items():
    k, _ = kind(**kw); V.append(dict(version=name, **k.value_counts().to_dict(), changed=int((k != T.kind).sum())))
V = pd.DataFrame(V).fillna(0); print(V.to_string(index=False)); V.to_csv(D + '/other_rules.csv', index=False)
b = T.logg_gspphot.notna() & T.kind.isin(['dwarf', 'red giant'])
print('against Gaia surface gravity (giant below 3.5):'); print(pd.crosstab(T.kind[b], T.logg_gspphot[b] < 3.5).to_string())
T.drop(columns=['sep_arcsec', 'sep2000', 'sep2016']).round(4).to_csv(D + '/star_types.csv.gz', index=False)
