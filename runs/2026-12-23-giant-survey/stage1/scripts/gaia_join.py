"""Join the infrared lists (cat from NASA's AllWISE table) to the Gaia lists by position -> in/IN.csv for select_samples.py cuts.
gaia_join.py GAIA1.csv [GAIA2.csv ...]. Match: one Gaia star within 2 arcsec; a second bright one within 3 arcsec drops the star."""
import sys, numpy as np, pandas as pd
from scipy.spatial import cKDTree
W = 'WORK/giants'; g = pd.concat([pd.read_csv(f, dtype={'source_id': str}) for f in sys.argv[1:]]).drop_duplicates('source_id').reset_index(drop=True); print('Gaia rows', len(g), 'by dec band', np.histogram(g.dec, 12, (-90, 90))[0].tolist(), 'by RA hour', np.histogram(g.ra / 15, 24, (0, 24))[0].tolist())
c = pd.read_csv(W + '/in/candidates_irsa.csv', dtype={'cc_flags': str}); v = lambda a, d: np.c_[np.cos(np.radians(d)) * np.cos(np.radians(a)), np.cos(np.radians(d)) * np.sin(np.radians(a)), np.sin(np.radians(d))]
r, i = cKDTree(v(g.ra, g.dec)).query(v(c.ra, c.dec), k=2); s = np.degrees(2 * np.arcsin(r / 2)) * 3600; one = s[:, 0] <= 2; amb = one & (s[:, 1] <= 3)
print('matched', {k: f'{int((one & (c.file == k)).sum())} of {int((c.file == k).sum())}' for k in ('dusty', 'plain')}, 'ambiguous dropped', int(amb.sum()), 'median separation', round(float(np.median(s[one, 0])), 3))
k = one & ~amb; x = c[k].reset_index(drop=True); y = g.iloc[i[k, 0]].reset_index(drop=True); dup = y.source_id.duplicated(keep=False).values; print('Gaia star claimed twice, dropped', int(dup.sum()))
o = pd.DataFrame(dict(designation=x.designation, ra=x.ra, dec=x.dec, glat=x.glat, j=x.j_m_2mass, k=x.k_m_2mass, ksig=x.k_msig_2mass, w4=x.w4mpro, w4sig=x.w4sigmpro, w4snr=x.w4snr, cc_flags=x.cc_flags, ext_flg=x.ext_flg, source_id=y.source_id, parallax=y.parallax, g=y.phot_g_mean_mag, bp_rp=y.bp_rp, g_flux=y.phot_g_mean_flux_over_error, g_flux_err=1.0, g_n_obs=y.phot_g_n_obs, file=x.file))[~dup]
o.to_csv(W + '/in/IN.csv', index=False); print('written', len(o))
