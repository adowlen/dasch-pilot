#!/usr/bin/env python3
"""How often would Program A catch a real dimming, once lost detections count?

run_dimming_injections.py dims in-window detections but keeps all of them. A star
that really dims also drops below the limit of many plates. This repeats the
injections on a random sample of eligible stars, with the project's detector v2, scored:
  A    as the project does: every detection kept
  B    detections dropped at the rate measured from the plates themselves
  C30  as B, with constant light from catalog neighbors within 30 arcsec added
  C60  same, within 60 arcsec
Loss rate: usable-detection fraction against (plate limit - star magnitude), over all
non-meteor rows of the sample. A detection at margin x survives a dimming of d with
probability P(x - d) / P(x), capped at 1.

Usage: measure_dimming_recovery.py WORKDIR [--sample 600] [--trials 4] [--jobs 2]
Fetches one light curve per sampled star (public API, curl); resumable.
"""
import argparse, csv, glob, gzip, json, os, subprocess, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METEOR = {'ad', 'ai', 'al', 'bi', 'darnor', 'darsou', 'fa', 'ka', 'kb', 'kh', 'meteor', 'pz'}
STANDARD_BAD, DEFECT = 47168, 1 << 25
DEPTHS = (1.0, 1.25, 1.5, 2.0, 2.5)
_src = open(os.path.join(ROOT, 'code', 'run_dimming_screen.py')).read()      # the detector itself, unchanged, without daschlab
_ns = {'np': np}; exec('MIN_DET_ELIGIBLE = 100\n' + _src[_src.index('DURATIONS = '):_src.index('def patch_centers')], _ns)
detect, DURATIONS = _ns['detect_dimming'], _ns['DURATIONS']
EDGES = np.arange(-3, 6.01, .25); MID = (EDGES[:-1] + EDGES[1:]) / 2

def eligible():
    out = []
    for d in sorted(glob.glob(os.path.join(ROOT, 'runs', '*dimming*', '*', ''))):
        s = pd.DataFrame([json.loads(x) for x in open(d + 'stats_v2.jsonl') if x.strip()]); s = s[s.eligible.fillna(False).astype(bool)].copy()
        c = pd.DataFrame(json.load(open(d + 'census.json'))['sources'].values()); ra, dec, mag = c.ra_deg.values, c.dec_deg.values, c.stdmag.astype(float).values
        f30, f60, sep = [], [], []
        for q in s.itertuples():
            r = np.hypot((ra - q.ra_deg) * np.cos(np.radians(q.dec_deg)), dec - q.dec_deg) * 3600; o = (r > .5) & np.isfinite(mag); rel = 10 ** (-.4 * (mag - q.stdmag))
            f30.append(rel[o & (r < 30)].sum()); f60.append(rel[o & (r < 60)].sum()); w = o & (mag < q.stdmag + 1); sep.append(r[w].min() if w.any() else 999)
        out.append(s.assign(field=os.path.basename(d[:-1]), f30=f30, f60=f60, sep=sep))
    return pd.concat(out, ignore_index=True)

def fetch(a):
    wd, name, ref, gsc = a; fn = os.path.join(wd, 'lc', name + '.json.gz')
    for k in range(5):
        if os.path.exists(fn): return True
        r = subprocess.run(['curl', '-sS', '-m', '90', '-w', '\n%{http_code}', '-H', 'content-type: application/json', '-d', json.dumps({'refcat': 'apass', 'ref_number': int(ref), 'gsc_bin_index': int(gsc)}),
                            'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/lightcurve'], capture_output=True).stdout
        body, _, code = r.rpartition(b'\n')
        if code == b'200':
            with gzip.open(fn, 'wb', 3) as f: f.write(body)
        else: time.sleep(30 if code == b'429' else 4 * (k + 1))
    return False

def load(wd, name):
    rows = json.load(gzip.open(os.path.join(wd, 'lc', name + '.json.gz'))); h = rows[0].split(',')
    d = list(zip(*csv.reader(rows[1:]))); col = lambda c: np.array([float(x) if x else np.nan for x in d[h.index(c)]])
    t = 2000 + (col('date_jd') - 2451545) / 365.25; lim, m, ra, dec = col('limiting_mag_local'), col('magcal_magdep'), col('ra_deg'), col('dec_deg')
    fl = np.nan_to_num(col('aflags')).astype(np.int64); m[(m > 90) | (m < 0)] = np.nan; lim[(lim > 90) | (lim < 0)] = np.nan
    ok = np.isfinite(m) & ((fl & STANDARD_BAD) == 0)
    far = np.hypot((ra - np.nanmean(ra[ok])) * np.cos(np.radians(np.nanmean(dec[ok]))), dec - np.nanmean(dec[ok])) * 3600 > 15
    ser = np.array(d[h.index('series')]); return t, ser, lim, m, ok & ~far & ((fl & DEFECT) == 0), ~np.isin(ser, list(METEOR))

def curve(a):
    wd, name, mag = a; t, ser, lim, m, use, nm = load(wd, name); g = nm & np.isfinite(lim); x = lim[g] - mag
    return np.histogram(x, EDGES)[0], np.histogram(x[use[g]], EDGES)[0], int(use.sum())

def trials(a):
    wd, i, s, P, ntr = a; t, ser, lim, m, use, nm = load(wd, s['ref_text']); k = np.where(use & nm)[0]; k = k[np.argsort(t[k], kind='stable')]
    t, m, ser, x = t[k], m[k], ser[k], np.where(np.isfinite(lim[k]), lim[k], 99) - s['stdmag']; rng = np.random.default_rng([20261223, i]); out = []
    for _ in range(ntr):
        L, dp = float(rng.choice(DURATIONS)), float(rng.choice(DEPTHS)); lo, hi = t[0] + 3, t[-1] - 3 - L
        if hi <= lo: continue
        st = np.floor(rng.uniform(lo, hi) * 2) / 2; en = st + L; inj = (t >= st) & (t < en); u = rng.random(len(t))
        def run(dm, drop):
            keep = ~inj | (u < np.minimum(1, np.interp(x - dm, MID, P) / np.interp(x, MID, P))) if drop else np.ones(len(t), bool)
            mm = m + dm * inj; ev, _ = detect(t[keep], mm[keep], ser[keep], np.zeros(1), np.full(1, 20.), depth_gate='none')
            return bool(max([min(en, e['span'][1]) - max(st, e['span'][0]) for e in ev], default=0) >= .5 * L), int((inj & keep).sum())
        dim = lambda f: -2.5 * np.log10((10 ** (-.4 * dp) + f) / (1 + f)); A, _ = run(dp, False); B, left = run(dp, True)
        out.append(dict(star=s['ref_text'], stdmag=s['stdmag'], years=L, depth=dp, start=float(st), n_in=int(inj.sum()), n_left=left, in_pool=bool(len(t) >= 150 and np.ptp(t) >= 70), sep=s['sep'],
                        A=bool(A and inj.sum() >= 8), B=B, C30=run(dim(s['f30']), True)[0] if s['f30'] > .02 else B, C60=run(dim(s['f60']), True)[0] if s['f60'] > .02 else B))
    return out

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('wd'); p.add_argument('--sample', type=int, default=600); p.add_argument('--trials', type=int, default=4); p.add_argument('--jobs', type=int, default=2); p.add_argument('--skip', type=int, default=0, help='start this far down the shuffled list, for a fresh sample'); a = p.parse_args()
    os.makedirs(os.path.join(a.wd, 'lc'), exist_ok=True); S = eligible(); S = (S.sample(a.sample, random_state=20261223) if not a.skip else S.drop(S.sample(a.skip, random_state=20261223).index).sample(a.sample, random_state=20261224)).reset_index(drop=True)
    with ThreadPoolExecutor(5) as ex: got = list(ex.map(fetch, [(a.wd, q.ref_text, q.ref_number, q.gsc_bin_index) for q in S.itertuples()]))
    print('light curves', sum(got), 'of', len(got), flush=True); S = S[got].reset_index(drop=True)
    with ProcessPoolExecutor(a.jobs) as ex:
        H = list(ex.map(curve, [(a.wd, q.ref_text, q.stdmag) for q in S.itertuples()], chunksize=10)); n, k = sum(h[0] for h in H), sum(h[1] for h in H)
        print('detection counts equal to the project records:', int((np.array([h[2] for h in H]) == S.n_det_post.values).sum()), 'of', len(S), flush=True)
        P = np.maximum(np.where(n > 50, k / np.maximum(n, 1), 0), 1e-6); pd.DataFrame(dict(limit_minus_mag=MID, plates=n, usable=k, fraction=(k / np.maximum(n, 1)).round(4))).to_csv(os.path.join(a.wd, 'loss_curve.csv'), index=False)
        T = [r for o in ex.map(trials, [(a.wd, i, s, P, a.trials) for i, s in enumerate(S[['ref_text', 'stdmag', 'f30', 'f60', 'sep']].to_dict('records'))], chunksize=5) for r in o]
    pd.DataFrame(T).to_csv(os.path.join(a.wd, 'trials.csv'), index=False); print('DONE', len(T), 'trials')
