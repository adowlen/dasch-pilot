#!/usr/bin/env python3
"""Missing-plate search over every Program A star. Rules are fixed in
runs/2026-12-23-missing-plate-search/plan.md, pushed before the first run.

Stars: eligible stars in the 25 fields with saved records, plus the 5 first-slice
fields rebuilt from the catalog with the same eligibility rules.
Search: prototype_missing_detector.find, unchanged. Plates in
data/plate-dates/wrong_dates.csv are left out.
Also injects two dimmings per star, scored by this search (M) and by detector v2 with
lost detections (B), to measure what the two together would catch.

Usage: run_missing_plate_search.py WORKDIR OUTDIR
"""
import csv, gzip, json, os, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure_dimming_recovery as R
from prototype_missing_detector import find

SLICE = {'rycnc': (130.05, 19.85, 1), 'virgo': (187.0, 12.3, 3), 'coma': (194.9, 28.0, 3), 'leo': (152.5, 11.9, 3), 'sgp': (13.4, -27.6, 3)}
WRONG = {(a, int(b)) for a, b in pd.read_csv(os.path.join(R.ROOT, 'data', 'plate-dates', 'wrong_dates.csv'))[['series', 'plate']].values}

def post(ep, body):
    import subprocess, time
    for k in range(5):
        r = subprocess.run(['curl', '-sS', '-m', '90', '-w', '\n%{http_code}', '-H', 'content-type: application/json', '-d', json.dumps(body), 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/' + ep], capture_output=True).stdout
        out, _, code = r.rpartition(b'\n')
        if code == b'200': return json.loads(out)
        time.sleep(5 * (k + 1))
    raise SystemExit('request failed: ' + ep)

def slice_census(wd):
    fn = os.path.join(wd, 'slice_census.json')
    if os.path.exists(fn): return pd.read_json(fn, dtype={'ref_text': str})
    jobs = []
    for f, (ra, dec, n) in SLICE.items():
        d = 1600 / 3600; r = d / max(np.cos(np.radians(dec)), .2); o = [-(n // 2) + i for i in range(n)] if n > 1 else [0]
        jobs += [(f, ra + i * r, dec + j * d) for j in o for i in o]
    def one(j): return [dict(x, field=j[0]) for x in csv.DictReader(post('querycat', {'refcat': 'apass', 'ra_deg': j[1], 'dec_deg': j[2], 'radius_arcsec': 850}))]
    with ThreadPoolExecutor(4) as ex: rows = [x for o in ex.map(one, jobs) for x in o]
    c = pd.DataFrame(rows).drop_duplicates('ref_text')[['field', 'ref_text', 'ref_number', 'gsc_bin_index', 'stdmag', 'ra_deg', 'dec_deg']]
    for k in ('ref_number', 'gsc_bin_index'): c[k] = c[k].astype(np.int64)
    for k in ('stdmag', 'ra_deg', 'dec_deg'): c[k] = pd.to_numeric(c[k], errors='coerce')
    c.to_json(fn, orient='records'); return c

def neighbors(s, c):
    ra, dec, mag = c.ra_deg.values, c.dec_deg.values, c.stdmag.astype(float).values; sep, dm = [], []
    for q in s.itertuples():
        r = np.hypot((ra - q.ra_deg) * np.cos(np.radians(q.dec_deg)), dec - q.dec_deg) * 3600; w = np.where((r > .5) & (mag < q.stdmag + 1))[0]
        i = w[np.argmin(r[w])] if len(w) else None; sep.append(r[i] if i is not None else 999); dm.append(mag[i] - q.stdmag if i is not None else np.nan)
    return s.assign(sep=np.round(sep, 1), neighbor_dmag=np.round(dm, 2))

def one(a):
    wd, i, s, P = a; t, ser, lim, m, use, nm = R.load(wd, s['ref_text'])
    rows = json.load(gzip.open(os.path.join(wd, 'lc', s['ref_text'] + '.json.gz'))); h = rows[0].split(',').index('plate_number'); pl = np.array([int(x[h]) for x in csv.reader(rows[1:])])
    mt = m[use]; elig = 10 <= s['stdmag'] <= 14 and use.sum() >= 100 and (np.ptp(t[use]) if use.any() else 0) >= 50 and (use & nm).sum() >= 100
    if not elig: return s['ref_text'], False, 0, [], []
    bad = np.array([(x, y) in WRONG for x, y in zip(ser, pl)]); g = nm & ~bad; t, ser, lim, m, use, pl = t[g], ser[g], lim[g], m[g], use[g], pl[g]
    med = np.median(m[use]); deep = np.isfinite(lim) & (lim >= med + .75) & (use | ~np.isfinite(m)); normal = use & (abs(m - med) < .5); ev = sorted(find(t, ser, deep, normal)); mer = []
    for x, y in ev:
        if mer and x < mer[-1][1]: mer[-1][1] = max(mer[-1][1], y)
        else: mer.append([x, y])
    fl = []
    for x, y in mer:
        w = deep & (t >= x) & (t < y); c = {str(k): [int((w & (ser == k)).sum()), int((w & (ser == k) & normal).sum())] for k in np.unique(ser[w])}
        fl.append(dict(field=s['field'], star=s['ref_text'], ra=s['ra_deg'], dec=s['dec_deg'], stdmag=s['stdmag'], median=round(float(med), 2), start=round(float(x), 1), end=round(float(y), 1), deep_plates=int(w.sum()), normal=int((w & normal).sum()),
                       fainter=int((w & use & (m > med + .5)).sum()), missing=int((w & ~np.isfinite(m)).sum()), cameras=json.dumps(c), neighbor_sep=s['sep'], neighbor_dmag=s['neighbor_dmag']))
    # injections, on the same plates
    k = np.where(use)[0]; k = k[np.argsort(t[k], kind='stable')]; T, M, S, x = t[k], m[k], ser[k], np.where(np.isfinite(lim[k]), lim[k], 99) - s['stdmag']; rng = np.random.default_rng([20261225, i]); inj_out = []
    for _ in range(2):
        L, dp = float(rng.choice(R.DURATIONS)), float(rng.choice(R.DEPTHS)); lo, hi = T[0] + 3, T[-1] - 3 - L
        if hi <= lo: continue
        st = np.floor(rng.uniform(lo, hi) * 2) / 2; en = st + L; ov = lambda e: max([min(en, b) - max(st, a_) for a_, b in e], default=0) >= .5 * L
        inj = (T >= st) & (T < en); keep = ~inj | (rng.random(len(T)) < np.minimum(1, np.interp(x - dp, R.MID, P) / np.interp(x, R.MID, P)))
        v2, _n = R.detect(T[keep], (M + dp * inj)[keep], S[keep], np.zeros(1), np.full(1, 20.), depth_gate='none')
        w = (t >= st) & (t < en); mp = find(t, ser, deep, np.where(w, use & (abs(m + dp - med) < .5), normal))
        inj_out.append(dict(star=s['ref_text'], field=s['field'], stdmag=s['stdmag'], sep=s['sep'], years=L, depth=dp, start=float(st), B=bool(ov([e['span'] for e in v2])), M=bool(ov(mp))))
    return s['ref_text'], True, int(bad.sum()), fl, inj_out

if __name__ == '__main__':
    wd, out = sys.argv[1:3]; os.makedirs(os.path.join(wd, 'lc'), exist_ok=True); os.makedirs(out, exist_ok=True)
    e = R.eligible(); parts = []
    import glob
    for d in sorted(glob.glob(os.path.join(R.ROOT, 'runs', '2026-12-22-dimming-batch[2-6]', '*', ''))):
        f = os.path.basename(d[:-1]); parts.append(neighbors(e[e.field == f], pd.DataFrame(json.load(open(d + 'census.json'))['sources'].values())))
    c = slice_census(wd); z = c[c.stdmag.between(9.9, 14.1)]
    for f in SLICE: parts.append(neighbors(z[z.field == f], c[c.field == f]))
    S = pd.concat(parts, ignore_index=True)[['field', 'ref_text', 'ref_number', 'gsc_bin_index', 'stdmag', 'ra_deg', 'dec_deg', 'sep', 'neighbor_dmag']]
    print('stars to fetch or reuse:', len(S), flush=True)
    with ThreadPoolExecutor(5) as ex: got = list(ex.map(R.fetch, [(wd, q.ref_text, q.ref_number, q.gsc_bin_index) for q in S.itertuples()]))
    print('light curves', sum(got), 'of', len(got), flush=True); S = S[got].reset_index(drop=True)
    P = np.maximum(pd.read_csv(os.path.join(R.ROOT, 'runs', '2026-12-23-dimming-recovery', 'loss_curve.csv')).fraction.values, 1e-6); flags, inj, el, nb = [], [], [], 0
    with ProcessPoolExecutor(2) as ex:
        for n, ok, b, fl, tr in ex.map(one, [(wd, i, s, P) for i, s in enumerate(S.to_dict('records'))], chunksize=10):
            if ok: el.append(n); nb += b; flags += fl; inj += tr
    pd.DataFrame(flags).to_csv(os.path.join(out, 'flags.csv'), index=False); X = pd.DataFrame(inj); X.to_csv(os.path.join(out, 'injections.csv'), index=False)
    k = S[S.ref_text.isin(el)].groupby('field').size(); print('eligible', len(el), k.to_dict()); print('detections and limits left out on wrong-date plates:', nb)
    print('stars flagged', len({f['star'] for f in flags}), 'windows', len(flags)); print('injections', len(X), 'caught: v2 %.3f, missing-plate %.3f, either %.3f' % (X.B.mean(), X.M.mean(), (X.B | X.M).mean())); print('DONE')
