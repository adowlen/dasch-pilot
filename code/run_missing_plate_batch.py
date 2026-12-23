#!/usr/bin/env python3
"""Missing-plate search on a finished dimming batch, from its saved arrays. No downloads.

Same rules as run_missing_plate_search.py (runs/2026-12-23-missing-plate-search/plan.md).
Needs batches run since 2026-12-23, whose arrays hold non-detections (n_t, n_lim, n_series,
n_platenum). Fields without them stop with a message. A detection's plate limit comes from
lim_t/lim_v at the same time.

Usage: run_missing_plate_batch.py BATCHDIR [FIELD ...]     (BATCHDIR/FIELD/arrays/src_NNNN.npz)
Skips mismatched catalog entries (rule C12, approved by Alex 2026-12-23 12:29; data/offset-entries/).
Writes BATCHDIR/missing_plate_flags.csv and missing_plate_injections.csv, and prints the
combined catch rate (this search or detector v2). Flags still need viewing and a ruling.
"""
import glob, json, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure_dimming_recovery as R
from prototype_missing_detector import find
from run_missing_plate_search import WRONG

# C12: skip entries whose detections sit over 12 arcsec from their catalog position
OFFSET = set(pd.read_csv(os.path.join(R.ROOT, 'data', 'offset-entries', 'offset_entries.csv')).star)

# C14: known blind plates are left out, by field. Rows with a solution number above 0 must be dropped when the arrays are saved
B_ = pd.read_csv(os.path.join(R.ROOT, 'runs', '2026-12-23-blind-plates', 'blind_plates.csv')); BLIND = {k: set(zip(g.series, g.plate.astype(int))) for k, g in B_[B_.solution <= 0].groupby('field')}

def rows(z, field=''):
    """all usable detections and non-detections: time, series, limit, magnitude (nan if none)"""
    k = ~np.isin(z['series'].astype(str), list(R.METEOR)); t, m, s, p = z['t'][k], z['mag'][k], z['series'][k].astype(str), z['platenum'][k]
    i = np.clip(np.searchsorted(z['lim_t'], t), 0, len(z['lim_t']) - 1); lim = np.where(z['lim_t'][i] == t, z['lim_v'][i], np.nan)
    q = ~np.isin(z['n_series'].astype(str), list(R.METEOR)); T = np.r_[t, z['n_t'][q]]; S = np.r_[s, z['n_series'][q].astype(str)]; N = np.r_[p, z['n_platenum'][q]]
    L = np.r_[lim, z['n_lim'][q]].astype(float); L[(L > 90) | (L < 0)] = np.nan; bl = BLIND.get(field, ()); g = np.array([(a, int(b)) not in WRONG and (a, int(b)) not in bl for a, b in zip(S, N)])
    return T[g], S[g], L[g], np.r_[m, np.full(q.sum(), np.nan)][g]

def merge(ev):
    out = []
    for a, b in sorted(ev):
        if out and a < out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out

def search(z, mag, seed, P, field=''):
    t, ser, lim, m = rows(z, field); use = np.isfinite(m); med = np.median(m[use]); deep = np.isfinite(lim) & (lim >= med + .75); normal = use & (abs(m - med) < .5); fl, inj = [], []
    for a, b in merge(find(t, ser, deep, normal)):
        w = deep & (t >= a) & (t < b); fl.append(dict(median=round(float(med), 2), start=round(float(a), 1), end=round(float(b), 1), deep_plates=int(w.sum()), normal=int((w & normal).sum()), missing=int((w & ~use).sum())))
    k = np.where(use)[0]; k = k[np.argsort(t[k], kind='stable')]; T, M, S, x = t[k], m[k], ser[k], np.where(np.isfinite(lim[k]), lim[k], 99) - mag; rng = np.random.default_rng([20261227, seed])
    for _ in range(2):
        L, dp = float(rng.choice(R.DURATIONS)), float(rng.choice(R.DEPTHS)); lo, hi = T[0] + 3, T[-1] - 3 - L
        if hi <= lo: continue
        st = np.floor(rng.uniform(lo, hi) * 2) / 2; en = st + L; ov = lambda e: max([min(en, b) - max(st, a) for a, b in e], default=0) >= .5 * L
        i = (T >= st) & (T < en); keep = ~i | (rng.random(len(T)) < np.minimum(1, np.interp(x - dp, R.MID, P) / np.interp(x, R.MID, P)))
        v2, _n = R.detect(T[keep], (M + dp * i)[keep], S[keep], np.zeros(1), np.full(1, 20.), depth_gate='none'); w = (t >= st) & (t < en)
        inj.append(dict(years=L, depth=dp, start=float(st), v2=bool(ov([e['span'] for e in v2])), missing=bool(ov(find(t, ser, deep, np.where(w, use & (abs(m + dp - med) < .5), normal))))))
    return fl, inj

if __name__ == '__main__':
    bd = sys.argv[1]; fields = sys.argv[2:] or sorted(os.path.basename(os.path.dirname(d[:-1])) for d in glob.glob(os.path.join(bd, '*', 'arrays', ''))); F, I, n = [], [], {}
    if not fields: raise SystemExit('no FIELD/arrays folders in ' + bd)
    P = np.maximum(pd.read_csv(os.path.join(R.ROOT, 'runs', '2026-12-23-dimming-recovery', 'loss_curve.csv')).fraction.values, 1e-6)
    for f in fields:
        sf = [p for p in (os.path.join(bd, f, x) for x in ('stats_v2.jsonl', 'stats.jsonl')) if os.path.exists(p)][0]; st = [json.loads(x) for x in open(sf) if x.strip()]; st = [s for s in st if s.get('eligible') and (s.get('offset_arcsec') or 0) <= 12 and s['ref_text'] not in OFFSET]; n[f] = len(st)
        for s in st:
            z = np.load(os.path.join(bd, f, 'arrays', 'src_%04d.npz' % s['src_index']))
            if 'n_t' not in z.files: raise SystemExit(f + ': arrays have no non-detections (run before 2026-12-23); use run_missing_plate_search.py')
            fl, inj = search(z, s['stdmag'], s['src_index'], P, f); h = dict(field=f, star=s['ref_text'], ra=s['ra_deg'], dec=s['dec_deg'], stdmag=s['stdmag']); F += [dict(h, **x) for x in fl]; I += [dict(field=f, star=s['ref_text'], **x) for x in inj]
    pd.DataFrame(F, columns='field star ra dec stdmag median start end deep_plates normal missing'.split()).to_csv(os.path.join(bd, 'missing_plate_flags.csv'), index=False); I = pd.DataFrame(I); I.to_csv(os.path.join(bd, 'missing_plate_injections.csv'), index=False)
    print('eligible', sum(n.values()), n); print('stars flagged', len({x['star'] for x in F})); print('injections %d caught: v2 %.3f, missing-plate %.3f, either %.3f' % (len(I), I.v2.mean(), I.missing.mean(), (I.v2 | I.missing).mean()))
