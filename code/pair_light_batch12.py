#!/usr/bin/env python3
"""Has a "missing" star's light left the merged image it shares with its neighbor?

When two stars merge on a plate, DASCH lists one detection, usually under the neighbor.
If the star is still there, that detection is as bright as both stars together. If the
star has gone, it drops to the neighbor's own brightness, measured on plates where both
are listed separately. Compares the neighbor's detections before and after a date.

Kept: usable non-meteor detections (same cuts as measure_dimming_recovery.load) where the
star has no usable detection of its own and the plate limit is at least 0.5 mag fainter
than the star. The neighbor is the nearest entry within 65 arcsec no more than 0.7 mag
fainter than the star. Errors are 1.253 * SD / sqrt(n), for a median.

Usage: pair_light_test.py WORKDIR OUT.csv      (public API through curl; resumable)
"""
import csv, gzip, json, os, sys, warnings
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure_dimming_recovery as R
from run_missing_plate_search import post
warnings.filterwarnings('ignore')
# star: (RA, Dec, last date seen or window start, window end if it came back)
STARS = {'cam_111': (182.902908, 77.426608, 1944.27), 'tel_123': (302.557249, -54.719618, 1949.7), 'tel_177': (302.945698, -54.661698, 1949.7), 'tel_244': (303.454625, -54.973096, 1949.48), 'tel_276': (303.748923, -55.729176, 1949.7), 'tel_304': (301.693206, -54.546418, 1949.7), 'tel_329': (302.342323, -55.434702, 1932.75)}
def curve(wd, q):
    if not R.fetch((wd, q.ref_text, int(q.ref_number), int(q.gsc_bin_index))): raise SystemExit('no light curve: ' + q.ref_text)
    r = json.load(gzip.open(os.path.join(wd, 'lc', q.ref_text + '.json.gz'))); d = pd.DataFrame(list(csv.reader(r[1:])), columns=r[0].split(','))
    t, ser, lim, m, use, nm = R.load(wd, q.ref_text); d = d.assign(t=t, lim=lim, m=m, use=use & nm)
    return d.assign(key=d.series + d.plate_number + '_' + d.solution_number)

if __name__ == '__main__':
    wd, out = sys.argv[1:3]; os.makedirs(os.path.join(wd, 'lc'), exist_ok=True); rows = []
    for k, (ra, de, a, *b) in STARS.items():
        c = pd.DataFrame(list(csv.DictReader(post('querycat', {'refcat': 'apass', 'ra_deg': ra, 'dec_deg': de, 'radius_arcsec': 65}))))
        for x in ('ra_deg', 'dec_deg', 'stdmag'): c[x] = pd.to_numeric(c[x], errors='coerce')
        c['s'] = np.hypot((c.ra_deg - ra) * np.cos(np.radians(de)), c.dec_deg - de) * 3600; c = c.sort_values('s'); me = c.iloc[0]; n = c.iloc[1:][c.iloc[1:].stdmag < me.stdmag + .7]
        if not len(n): print(k, 'has no neighbor to test'); continue
        nb = n.iloc[0]; A, B = curve(wd, me), curve(wd, nb); B = B[B.use]; own = B.key.isin(set(A[A.use].key)); M = B[~own & (B.lim > me.stdmag + .5)]
        out_ = (M.t < a) | (M.t >= b[0]) if b else M.t <= a; f = lambda x: (len(x), round(x.m.median(), 2), round(1.253 * x.m.std() / max(len(x), 1) ** .5, 3))
        i, o, sep_ = f(M[~out_]), f(M[out_]), f(B[own]); both = -2.5 * np.log10(10 ** (-.4 * me.stdmag) + 10 ** (-.4 * nb.stdmag))
        cams = {s: [f(M[out_ & (M.series == s)])[:2], f(M[~out_ & (M.series == s)])[:2]] for s in sorted(set(M.series)) if min((out_ & (M.series == s)).sum(), (~out_ & (M.series == s)).sum()) >= 8}
        rows.append(dict(star=k, sep_arcsec=round(nb.s, 1), star_mag=round(me.stdmag, 2), neighbor_mag=round(nb.stdmag, 2), pair_predicted=round(both, 2), neighbor_alone=sep_[1], n_alone=sep_[0], merged_normal=o[1], n_normal=o[0], err_normal=o[2], merged_missing=i[1], n_missing=i[0], err_missing=i[2], same_camera=json.dumps(cams, default=float)))
    d = pd.DataFrame(rows); d.to_csv(out, index=False); print(d.drop(columns='same_camera').to_string(index=False)); [print(r['star'], r['same_camera']) for r in rows]
