"""Mechanics tests. Uses a synthetic catalog for the cuts and matching, and light curves saved by earlier project work for
the loader. Prints counts only: no magnitudes, no dates of anything."""
import glob, gzip, io, json, os, shutil, subprocess, sys, tempfile
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); T = tempfile.mkdtemp(); os.environ['GIANTS'] = T; sys.path.insert(0, H)
import select_samples as S, measure as M
r = np.random.default_rng(1); n = 9000; k = r.uniform(5, 8, n); dust = r.random(n) < .08; w4 = k - np.where(dust, r.uniform(.5, 2, n), r.normal(.1, .1, n)); amp = 10 ** np.where(dust, r.normal(-1.4, .3, n), r.normal(-2, .4, n))
x = pd.DataFrame(dict(designation=[f'J{i:05d}' for i in range(n)], ra=r.uniform(0, 360, n), dec=np.degrees(np.arcsin(r.uniform(-1, 1, n))), glat=r.uniform(-90, 90, n), j=k + r.uniform(.6, 1.4, n), k=k, ksig=.02, w4=w4, w4sig=.05, w4snr=r.uniform(5, 40, n), cc_flags='0000', ext_flg=0, source_id='1', parallax=r.uniform(-.1, 2, n), g=9, g_flux=1e5, g_flux_err=1e5 * amp / np.sqrt(400), g_n_obs=400)); x.to_csv(T + '/in.csv', index=False)
S.cuts(T + '/in.csv'); c = pd.read_csv(T + '/cat/candidates.csv'); m = len(c); assert ((c.kw4 - 2 * c.ekw4 >= .55) == (c.label == 'dusty')).all() and (c.MK < -3).all() and (c.glat.abs() > 15).all() and np.allclose(c.amp, 10 ** c.lgamp)
pd.DataFrame(dict(designation=c.designation, ref_text=c.designation, ref_number=range(m), gsc_bin_index=1, stdmag=r.uniform(9.5, 13.5, m), color=1.5, sep=.1, n_within3=1, n_bright=(r.random(m) < .2).astype(int), n_nomag=0)).to_csv(T + '/cat/dasch.csv', index=False)
S.match(); s = pd.read_csv(T + '/samples.csv').merge(pd.read_csv(T + '/samples_key.csv'), on='code'); D = s[s.label == 'dusty'].set_index('set'); P = s[s.label == 'plain']; j = P.join(D, on='set', rsuffix='_d')
assert all((abs(j[a] - j[a + '_d']) <= t + 1e-6).all() for a, t in S.TOL.items()) and (j.band == j.band_d).all() and P.code.is_unique and P.groupby('set').size().max() <= 4 and 'label' not in pd.read_csv(T + '/samples.csv').columns; print('MATCH TESTS PASS')
# loader: against the project's own function on saved light curves away from 0h; then moved to 0h; then given a fast proper motion
sys.path.insert(0, M.REPO + '/code'); import measure_dimming_recovery as Q
R = M.rules(); same = tot = w0 = pm = 0; fs = sorted(glob.glob('WORK/b9/lc/*.json.gz'))[:30]
for f in fs:
    name = os.path.basename(f)[:-8]; rows = json.load(gzip.open(f)); a = pd.read_csv(io.StringIO('\n'.join(rows)), usecols=M.NEED, dtype={'series': str}); use, nm = Q.load('WORK/b9', name)[4:6]; ra, dec = a.ra_deg.median(), a.dec_deg.median(); col = {}
    t = M.table(a, ra, dec, col, R); tot += 1; same += int(t.pass_std.sum() == (use & nm).sum()); b = a.copy(); b['ra_deg'] = (b.ra_deg - ra) % 360; w0 += int(M.table(b, 0.0, dec, col, R).pass_std.sum() == t.pass_std.sum())
    d = a.copy(); y = 2000 + (d.date_jd - 2451545) / 365.25; d['dec_deg'] = d.dec_deg + .4 * (y - 2000) / 3600; d['pm_dec_masyr'] = d.pm_dec_masyr.fillna(0).median() + 400; pm += int(abs(M.table(d, ra, dec, col, R).pass_std.sum() - t.pass_std.sum()) <= 2)
print('loader equals project count', same, 'of', tot, '| unchanged when moved to 0h', w0, '| unchanged with 0.4 arcsec/yr motion (within 2)', pm)
e = pd.read_csv('WORK/giants/exp/chk_Indus.csv.gz', dtype={'series': str}); e = e[e.solnum == 0]; col = e.set_index([e.series, e.platenum.astype(int)]).medianColortermApass.to_dict(); f = 'WORK/b9/lc/' + S.INDUS + '.json.gz'
a = pd.read_csv(io.StringIO('\n'.join(json.load(gzip.open(f)))), usecols=M.NEED, dtype={'series': str}); t = M.table(a, 330.18625, -54.38671, col, R); q = M.cover('Indus', t); print('Indus coverage', {k: v for k, v in q.items() if k not in ('first', 'last')}); print('fields', M.fields_of(330.18625, -54.38671, R[2])); shutil.rmtree(T)
