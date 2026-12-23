#!/usr/bin/env python3
"""Star table (field, magnitude, neighbors) and one line per star and plate, with the locked exclusions."""
import glob, json, os, re, sys
import numpy as np, pandas as pd
sys.path.insert(0, 'REPO/code'); import measure_dimming_recovery as R; from run_missing_plate_search import WRONG
RP = 'REPO/'; L = lambda c: np.load('cache/' + c + '.npy')
S = pd.read_csv('cache/stars_raw.csv')
cat = []
for d in sorted(glob.glob(RP + 'runs/*dimming*/*/census.json')): c = pd.DataFrame(json.load(open(d))['sources'].values()); cat.append(c.assign(field=d.split('/')[-2]))
sc = pd.read_json('WORK/dimall/slice_census.json', dtype={'ref_text': str}); have = {c.field.iloc[0] for c in cat}; print('fields with census', len(have), sorted(have), 'slice', sorted(set(sc.field)))
cat.append(sc[~sc.field.isin(have)]); C = pd.concat(cat, ignore_index=True)
for k in ('ra_deg', 'dec_deg', 'stdmag', 'color'): C[k] = pd.to_numeric(C[k], errors='coerce')
C.to_pickle('cache/catalog.pkl'); u = C.drop_duplicates('ref_text').set_index('ref_text')
S = S.join(u[['field', 'ra_deg', 'dec_deg', 'stdmag', 'color', 'ref_number', 'gsc_bin_index']], on='name'); print('no catalog match', S[S.field.isna()].groupby('primary').size().to_dict())
# neighbors: the project's rule (nearest catalog star brighter than star+1), and the worst glare source within 180"
o = {k: np.full(len(S), v) for k, v in dict(nsep=999., ndm=9., gsep=999., gdm=9., glare=-9.).items()}; nn = [''] * len(S); gn = [''] * len(S)
for f, g in S.groupby('field'):
    c = C[C.field == f]; ra, dec, mag, nm = c.ra_deg.values, c.dec_deg.values, c.stdmag.values, c.ref_text.values
    for q in g.itertuples():
        r = np.hypot(((ra - q.ra_deg + 180) % 360 - 180) * np.cos(np.radians(q.dec_deg)), dec - q.dec_deg) * 3600; w = np.where((r > .5) & (r < 300) & (mag < q.stdmag + 1))[0]
        if len(w):
            i = w[np.argmin(r[w])]; o['nsep'][q.Index], o['ndm'][q.Index], nn[q.Index] = r[i], mag[i] - q.stdmag, nm[i]
            G = -.4 * (mag[w] - q.stdmag) - 2 * np.log10(np.maximum(r[w], 8) / 10); i = w[np.argmax(G)]  # halo light at the star relative to its own light, 1/r^2 halo
            o['gsep'][q.Index], o['gdm'][q.Index], o['glare'][q.Index], gn[q.Index] = r[i], mag[i] - q.stdmag, G.max(), nm[i]
S = S.assign(**o, nn=nn, gn=gn)
off = pd.read_csv(RP + 'data/offset-entries/offset_entries.csv'); S['offset_entry'] = S.name.isin(off.star)
# rows
us = L('series_names'); ser = L('ser'); pl = L('plate_number'); sol = L('solution_number'); lim = L('limiting_mag_local'); m = L('magcal_magdep'); jd = L('date_jd'); fl = np.nan_to_num(L('aflags')).astype(np.int64); ra, dec = L('ra_deg'), L('dec_deg')
t = 2000 + (jd - 2451545) / 365.25; star = np.repeat(np.arange(len(S)), S.hi - S.lo); m[(m > 90) | (m < 0)] = np.nan; lim[(lim > 90) | (lim < 0)] = np.nan
print('rows', len(t), 'mag but no position', int((np.isfinite(m) & ~np.isfinite(ra)).sum()), 'position but no mag', int((~np.isfinite(m) & np.isfinite(ra)).sum()), 'mag but no limit', int((np.isfinite(m) & ~np.isfinite(lim)).sum()), 'limits missing', int((~np.isfinite(lim)).sum()), 'mosaic values', np.unique(np.nan_to_num(L('mosaic_number'), nan=-9))[:9], 'solutions', {int(k): int(v) for k, v in zip(*np.unique(np.nan_to_num(sol, nan=-9), return_counts=True))})
W = np.array([us[a] for a in range(len(us))]); w = {(x, y) for x, y in WRONG}; key = ser.astype(np.int64) * 1000000 + np.nan_to_num(pl).astype(np.int64)
wk = np.array([np.where(us == a)[0][0] * 1000000 + b for a, b in WRONG if a in set(us)]); wrong = np.isin(key, wk)
fields = sorted(S.field.dropna().unique()); fi = {f: i for i, f in enumerate(fields)}; S['fi'] = S.field.map(fi).fillna(-1).astype(int)
B = pd.read_csv(RP + 'runs/2026-12-23-blind-plates/blind_plates.csv'); print('blind plates by kind', B.kind.value_counts().to_dict(), 'fields', B.field.nunique(), 'not in our fields', sorted(set(B.field) - set(fields)))
bk = np.array([fi[q.field] * 10**9 + np.where(us == q.series)[0][0] * 1000000 + q.plate for q in B.itertuples() if q.field in fi and q.series in set(us)]); blind = np.isin(S.fi.values[star] * 10**9 + key, bk)
met = np.isin(ser, [i for i, a in enumerate(us) if a in R.METEOR]); sol1 = np.nan_to_num(sol) > 0; nolim = ~np.isfinite(lim)
det = np.isfinite(m); stdbad = (fl & R.STANDARD_BAD) != 0; defect = (fl & R.DEFECT) != 0
# position offsets from the star's own median position (RA wrap safe), linear motion fitted later
ok = det & ~stdbad & np.isfinite(ra); cr, cd = S.ra_deg.values.copy(), S.dec_deg.values.copy()
for i, (a, b) in enumerate(zip(S.lo, S.hi)):
    k = np.where(ok[a:b])[0] + a
    if not np.isfinite(cr[i]) or len(k) == 0:
        kk = np.where(np.isfinite(ra[a:b]))[0] + a
        if not np.isfinite(cr[i]) and len(kk): cr[i], cd[i] = ra[kk[0]], np.median(dec[kk])
dx = (((ra - cr[star] + 180) % 360) - 180) * np.cos(np.radians(cd[star])) * 3600; dy = (dec - cd[star]) * 3600
mx, my = np.zeros(len(S)), np.zeros(len(S))
for i, (a, b) in enumerate(zip(S.lo, S.hi)):
    k = ok[a:b]
    if k.any(): mx[i], my[i] = dx[a:b][k].mean(), dy[a:b][k].mean()     # mean, as the project's loader does
S['cat_off'] = np.hypot(mx, my).round(1); far = np.hypot(dx - mx[star], dy - my[star]) > 15
use = ok & ~far & ~defect
state = np.where(use, 3, np.where(det & ~stdbad & ~defect & far, 2, np.where(det, 1, 0))).astype(np.int8)    # 3 usable, 2 only fails the 15" match, 1 flagged, 0 not listed
keep = ~(met | sol1 | nolim | wrong | blind); print('dropped: meteor', int(met.sum()), 'solution>0', int((sol1 & ~met).sum()), 'no limit', int((nolim & ~met & ~sol1).sum()), 'of these with usable detection', int((nolim & use & ~met & ~sol1).sum()), 'wrong date', int((wrong & ~met & ~sol1).sum()), 'blind', int((blind & ~met & ~sol1).sum()), 'kept', int(keep.sum()))
n_all = np.bincount(star[use], minlength=len(S)); S['n_use_all'] = n_all; S['n_use'] = np.bincount(star[use & keep], minlength=len(S))
tt = np.where(use, t, np.nan); S['span'] = [np.nanmax(tt[a:b]) - np.nanmin(tt[a:b]) if n_all[i] else 0 for i, (a, b) in enumerate(zip(S.lo, S.hi))]; nmu = np.bincount(star[use & ~met], minlength=len(S))
S['eligible'] = S.stdmag.between(10, 14) & (n_all >= 100) & (S.span >= 50) & (nmu >= 100)
S['median'] = [np.median(m[a:b][(use & keep)[a:b]]) if S.n_use[i] else np.nan for i, (a, b) in enumerate(zip(S.lo, S.hi))]
k = np.where(keep)[0]; o = np.lexsort((-state[k], np.nan_to_num(-lim[k]), t[k], star[k])); k = k[o]
# one line per plate: several rows of one star on one plate become one, listed if any row is
pk = star[k].astype(np.int64) * 10**9 + key[k]; q = np.lexsort((-lim[k], -state[k], pk)); k2 = k[q]; first = np.r_[True, np.diff(pk[q]) != 0]; print('plates with several rows for one star:', int((~first).sum())); k2 = np.sort(k2[first]); k2 = k2[np.lexsort((t[k2], star[k2]))]
P = dict(star=star[k2].astype(np.int32), t=t[k2], ser=ser[k2], plate=pl[k2].astype(np.int64), lim=lim[k2], m=m[k2], state=state[k2], dx=dx[k2].astype(np.float32), dy=dy[k2].astype(np.float32), fl=fl[k2], row=k2.astype(np.int64), sol=np.nan_to_num(sol[k2]).astype(np.int8))
np.savez('cache/plates.npz', **P); S['plo'] = np.searchsorted(P['star'], np.arange(len(S))); S['phi'] = np.searchsorted(P['star'], np.arange(len(S)), 'right')
S.to_pickle('cache/stars.pkl'); p = S[S.primary == 1]
print('primary', len(p), 'fields', p.field.nunique(), 'eligible', int(p.eligible.sum()), 'offset entries', int(p.offset_entry.sum()), 'mag range', p.stdmag.min(), p.stdmag.max()); print(p.groupby('field').agg(n=('name', 'size'), el=('eligible', 'sum')).T.to_string()); print('plate lines', len(k2), 'state counts', np.bincount(P['state'])); print('wrong/blind done')
print(p[['n_use', 'nsep', 'ndm', 'gsep', 'gdm', 'glare']].describe().round(2).to_string()); print(S[S.name.isin(['S2100101335', 'APASS_J073432.5-824650', 'APASS_J020503.8-494055', 'S012301255'])].T.to_string())
