#!/usr/bin/env python3
"""Step 1. Read every cached light curve once and keep the few columns the check needs.

One row per star x plate x solution: star number, plate, solution, date, listed local limit,
listed magnitude (nan if not detected), usable flag (the project's own cuts, as in
code/measure_dimming_recovery.load).

Usage: load_rows.py REPO CACHE LCDIR [LCDIR ...]     writes CACHE/rows.npz and CACHE/stars.csv
"""
import glob, gzip, json, os, sys, time
import numpy as np
import pandas as pd

METEOR = {'ad', 'ai', 'al', 'bi', 'darnor', 'darsou', 'fa', 'ka', 'kb', 'kh', 'meteor', 'pz'}
STANDARD_BAD, DEFECT = 47168, 1 << 25

def star_table(repo, lcdirs):
    """field, position and catalog magnitude of every star, from the repo's stats files and the two offset lists"""
    parts = []
    for d in sorted(glob.glob(os.path.join(repo, 'runs', '*dimming*', '*', ''))):
        f = [p for p in (d + 'stats_v2.jsonl', d + 'stats.jsonl') if os.path.exists(p)]
        if f: parts.append(pd.DataFrame([json.loads(x) for x in open(f[0]) if x.strip()])[['ref_text', 'stdmag', 'ra_deg', 'dec_deg']].assign(field=os.path.basename(d[:-1])))
    for lc in lcdirs:
        for p in glob.glob(os.path.join(os.path.dirname(lc.rstrip('/')), 'offsets1*.csv')): parts.append(pd.read_csv(p)[['field', 'ref_text', 'stdmag', 'ra_deg', 'dec_deg']])
        p = os.path.join(os.path.dirname(lc.rstrip('/')), 'slice_census.json')
        if os.path.exists(p): parts.append(pd.read_json(p, dtype={'ref_text': str})[['field', 'ref_text', 'stdmag', 'ra_deg', 'dec_deg']])
    return pd.concat(parts, ignore_index=True).drop_duplicates('ref_text').set_index('ref_text')

def num(col): return np.array([float(x) if x else np.nan for x in col])

def main(repo, cache, lcdirs):
    os.makedirs(cache, exist_ok=True); S = star_table(repo, lcdirs); t0 = time.time(); series = {}; out = []; stars = []; seen = set(); bad = []
    files = [p for d in lcdirs for p in sorted(glob.glob(os.path.join(d, '*.json.gz')))]
    for fn in files:
        name = os.path.basename(fn)[:-8]
        if name in seen: continue
        try: rows = json.load(gzip.open(fn))
        except Exception as e: bad.append((name, repr(e))); continue
        if len(rows) < 2: bad.append((name, 'no rows')); continue
        seen.add(name); h = rows[0].split(','); d = list(zip(*[x.split(',') for x in rows[1:]])); assert len(d) == len(h), name
        c = {k: d[h.index(k)] for k in ('date_jd', 'series', 'plate_number', 'solution_number', 'mosaic_number', 'limiting_mag_local', 'magcal_magdep', 'mag_auto', 'ra_deg', 'dec_deg', 'aflags', 'plate_center_dist_deg')}
        m, lim, ra, dec = num(c['magcal_magdep']), num(c['limiting_mag_local']), num(c['ra_deg']), num(c['dec_deg']); fl = np.nan_to_num(num(c['aflags'])).astype(np.int64)
        listed = np.isfinite(num(c['mag_auto'])) | np.isfinite(ra); m[(m > 90) | (m < 0)] = np.nan; lim[(lim > 90) | (lim < 0)] = np.nan; ok = np.isfinite(m) & ((fl & STANDARD_BAD) == 0)
        far = np.ones(len(m), bool)
        if ok.any(): far = np.hypot((ra - ra[ok].mean()) * np.cos(np.radians(dec[ok].mean())), dec - dec[ok].mean()) * 3600 > 15
        use = ok & ~far & ((fl & DEFECT) == 0); n = len(m); k = len(stars)
        nm = np.array([s not in METEOR for s in c['series']]); mu = m[use & nm]
        s = S.loc[name] if name in S.index else pd.Series(dict(field='', stdmag=np.nan, ra_deg=np.nan, dec_deg=np.nan))
        stars.append(dict(star=name, field=s.field, stdmag=s.stdmag, ra=s.ra_deg, dec=s.dec_deg, median=np.median(mu) if len(mu) else np.nan, n_use=int(use.sum()), n_rows=n, source=os.path.basename(os.path.dirname(os.path.dirname(fn)))))
        out.append((np.full(n, k, np.int32), np.array([series.setdefault(x, len(series)) for x in c['series']], np.int16), np.array(c['plate_number'], dtype=np.int32), np.array(c['solution_number'], dtype=np.int16), np.array(c['mosaic_number'], dtype=np.int16),
                    num(c['date_jd']), lim.astype(np.float32), m.astype(np.float32), listed, use, num(c['plate_center_dist_deg']).astype(np.float32)))
    A = [np.concatenate(x) for x in zip(*out)]
    np.savez(os.path.join(cache, 'rows.npz'), **dict(zip('star ser plate sol mos jd lim mag listed use cdist'.split(), A)), series=np.array(sorted(series, key=series.get)))
    pd.DataFrame(stars).to_csv(os.path.join(cache, 'stars.csv'), index=False)
    print('files', len(files), 'stars', len(stars), 'rows', len(A[0]), 'unreadable or empty', len(bad), bad[:3], 'seconds %.0f' % (time.time() - t0))
    print('stars with no field:', sum(s['field'] == '' for s in stars))

if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3:])
