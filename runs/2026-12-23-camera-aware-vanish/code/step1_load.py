#!/usr/bin/env python3
"""Read every cached light curve once and keep the needed columns as flat arrays.
primary = the search's own stars; extra = curves cached for other reasons (neighbors, past flags), used only for look-ups."""
import csv, glob, gzip, io, json, os, sys, time
import numpy as np, pandas as pd
sys.path.insert(0, 'REPO/code'); import measure_dimming_recovery as R
H = 'WORK/'; COL = ['date_jd','series','plate_number','mosaic_number','solution_number','exposure_number','limiting_mag_local','magcal_magdep','ra_deg','dec_deg','aflags','bflags','fwhm_deg','plate_center_dist_deg','blended_mag','pm_ra_masyr','pm_dec_masyr','mag_auto']
prim = {}
for d in ('dimall/lc', 'off14/lc', 'off15/lc'):
    for f in sorted(glob.glob(H + d + '/*.gz')): prim.setdefault(os.path.basename(f)[:-8], f)
ruled = ['S2100101335', 'APASS_J073432.5-824650', 'APASS_J020503.8-494055', 'S012301255']
print('ruled stars already in the main folders:', [r for r in ruled if r in prim])
for r in ruled: prim.setdefault(r, H + 'vanish4/lc/' + r + '.json.gz')
extra = {}
for f in sorted(glob.glob(H + '*/lc/*.gz') + glob.glob(H + 'dimall/nb/lc/*.gz')):
    n = os.path.basename(f)[:-8]
    if n not in prim and '/mira/' not in f: extra.setdefault(n, f)
print('primary', len(prim), 'extra', len(extra), flush=True)
D = {c: [] for c in COL}; S = []; pos = 0; t0 = time.time(); bad = []
for k, (n, f, p) in enumerate([(n, f, 1) for n, f in prim.items()] + [(n, f, 0) for n, f in extra.items()]):
    r = json.load(gzip.open(f))
    if len(r) < 2: bad.append(n); continue
    d = pd.read_csv(io.StringIO('\n'.join(r)), usecols=COL, dtype={'series': str})
    for c in COL:
        v = d[c].values
        D[c].append(v if c == 'series' else pd.to_numeric(d[c], errors='coerce').values.astype(np.float64 if c in ('date_jd', 'ra_deg', 'dec_deg', 'aflags', 'bflags') else np.float32))
    S.append(dict(name=n, file=f, primary=p, lo=pos, hi=pos + len(d))); pos += len(d)
    if k % 1000 == 0: print(k, pos, round(time.time() - t0), flush=True)
ser = np.concatenate(D.pop('series')).astype(str); us, code = np.unique(ser, return_inverse=True)
np.save('cache/series_names.npy', us); np.save('cache/ser.npy', code.astype(np.int16))
for c in list(D): np.save('cache/' + c + '.npy', np.concatenate(D.pop(c)))
pd.DataFrame(S).to_csv('cache/stars_raw.csv', index=False); print('empty curves', bad, 'rows', pos, 'DONE', round(time.time() - t0))
