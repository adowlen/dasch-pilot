"""Turn the two Gaia archive files into IN.csv for select_samples.py cuts.   from_gaia.py DUSTY.csv.gz PLAIN.csv.gz OUT.csv
W4 signal-to-noise is worked out from the magnitude error (1.0857 / error), since the archive's table has no such column.
A star with two infrared partners, or an infrared source claimed by two Gaia stars, is dropped: its colors can't be trusted."""
import sys, pandas as pd
d, p = (pd.read_csv(f, dtype={'source_id': str, 'cc_flags': str}) for f in sys.argv[1:3])
print('rows: dusty', len(d), 'plain', len(p)); d['file'] = 'dusty'; p['file'] = 'plain'; x = pd.concat([d, p], ignore_index=True)
x.columns = [c.lower() for c in x.columns]
need = ['source_id', 'ra', 'dec', 'b', 'parallax', 'phot_g_mean_mag', 'phot_g_mean_flux', 'phot_g_mean_flux_error', 'phot_g_n_obs', 'designation', 'w4mpro', 'w4mpro_error', 'cc_flags', 'ext_flag', 'j_m', 'ks_m', 'ks_msigcom']
miss = [c for c in need if c not in x]
if miss: sys.exit(f'missing columns: {miss}; have {list(x.columns)}')
n = len(x); x = x.drop_duplicates(['source_id', 'designation']); x = x[~x.duplicated('source_id', keep=False) & ~x.duplicated('designation', keep=False)]; print('dropped as repeated or ambiguous', n - len(x))
o = x.rename(columns=dict(b='glat', j_m='j', ks_m='k', ks_msigcom='ksig', w4mpro='w4', w4mpro_error='w4sig', ext_flag='ext_flg', phot_g_mean_mag='g', phot_g_mean_flux='g_flux', phot_g_mean_flux_error='g_flux_err', phot_g_n_obs='g_n_obs'))
o['designation'] = o.designation.str.replace('WISEA ', '', regex=False).str.strip(); o['w4snr'] = 1.0857 / o.w4sig
o[['designation', 'ra', 'dec', 'glat', 'j', 'k', 'ksig', 'w4', 'w4sig', 'w4snr', 'cc_flags', 'ext_flg', 'source_id', 'parallax', 'g', 'g_flux', 'g_flux_err', 'g_n_obs', 'file']].to_csv(sys.argv[3], index=False); print('written', len(o))
