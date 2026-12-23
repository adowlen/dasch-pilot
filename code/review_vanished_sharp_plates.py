#!/usr/bin/env python3
"""Is a "vanished" star still on the later sharp plates, merged with a neighbor?

For each star: fetch its light curve, split plates at the dossier's claimed last
detection, take cutouts of the deepest later plates from fine-scale series, and
compare light at the star's position with a ring at the same radius around the
nearest neighbor of similar or greater brightness (60 to 300 degrees away).
The plates viewed for lib are listed by hand. Public DASCH API through curl.
Needs numpy and astropy. Usage: python3 code/review_vanished_sharp_plates.py OUT.csv
"""
import base64, csv, glob, gzip, io, json, math, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'
FINE = {'mc', 'a', 'mf', 'b', 'i', 'ir', 'ma', 'md'}
STARS = {'lib_110': (230.25341, -15.53693), 'eri_148': (55.47740, -25.17789), 'for_006': (39.38280, -30.15250), 'for_032': (39.70697, -30.60365),
         'hya_149': (145.30155, -9.58663), 'hya_196': (144.52444, -9.57176), 'lep_067': (81.69618, -19.39274), 'lep_132': (82.07430, -19.52870),
         'lep_227': (82.63268, -19.66475), 'peg_373': (330.63967, 25.23464), 'peg_377': (329.53733, 25.57002)}
BY_HAND = {'lib_110': {58487: 'seen', 72149: 'seen', 60937: 'missed', 64278: 'missed', 67404: 'missed', 71484: 'missed', 72601: 'missed', 72879: 'missed', 73463: 'missed'}}

def post(ep, body):
    for _ in range(3):
        r = subprocess.run(['curl', '-sS', '-m', '150', '-w', '\n%{http_code}', '-H', 'content-type: application/json', '-d', json.dumps(body), API + ep], capture_output=True).stdout
        out, _, code = r.rpartition(b'\n')
        if code == b'200': return json.loads(out)
    raise SystemExit('request failed: %s %s' % (ep, body))
num = lambda s: float(s) if s not in ('', None) else float('nan')

def plates(name):
    ra, dec = STARS[name]
    cat = list(csv.DictReader(post('querycat', {'refcat': 'apass', 'ra_deg': ra, 'dec_deg': dec, 'radius_arcsec': 90})))
    sep = lambda c: math.hypot((float(c['ra_deg']) - ra) * math.cos(math.radians(dec)), float(c['dec_deg']) - dec)
    cat.sort(key=sep); me = cat[0]; mag = num(me['stdmag'])
    nb = next(c for c in cat[1:] if num(c['stdmag']) < mag + .2)
    lc = csv.DictReader(post('lightcurve', {'refcat': 'apass', 'ref_number': int(me['ref_number']), 'gsc_bin_index': int(me['gsc_bin_index'])}))
    dossier = open(glob.glob(os.path.join(ROOT, 'candidates', 'van_%s_dossier.md' % name))[0]).read()
    last = float(re.search(r'plates from ([\d.]+) to\s+([\d.]+) and', dossier)[2])
    rows = []
    for r in lc:
        m, lim = num(r['magcal_magdep']), num(r['limiting_mag_local'])
        if r['series'] in FINE and lim < 30:
            rows.append((r['series'], int(r['plate_number']), int(r['solution_number'] or 0), 2000 + (num(r['date_jd']) - 2451545) / 365.25, lim, 0 < m < 30))
    if name in BY_HAND: pick = [(x, BY_HAND[name][x[1]]) for x in rows if x[0] == 'b' and x[1] in BY_HAND[name]]
    else:
        rows = [x for x in rows if x[4] > mag + .7]
        deep = sorted(rows, key=lambda x: -x[4]); late = [x for x in deep if x[3] > last]
        pick = [(x, 'seen before') for x in [y for y in deep if y[5] and y[3] <= last][:1]] + [(x, 'seen after') for x in [y for y in late if y[5]][:2]] + [(x, 'missed') for x in [y for y in late if not y[5]][:3]]
    return [(name, x, s, (float(nb['ra_deg']), float(nb['dec_deg']))) for x, s in pick]

def ring(job):
    name, (ser, num_, sol, yr, lim, _), state, nb = job
    raw = post('cutout', {'plate_id': '%s%05d' % (ser, num_), 'solution_number': sol, 'center_ra_deg': STARS[name][0], 'center_dec_deg': STARS[name][1]})
    h = fits.open(io.BytesIO(gzip.decompress(base64.b64decode(raw))))[0]; im = h.data.astype(float); w = WCS(h.header)
    s, n = w.wcs_world2pix([STARS[name], nb], 0); r = np.hypot(*(s - n)); t0 = math.atan2(s[1] - n[1], s[0] - n[0]); yy, xx = np.mgrid[:im.shape[0], :im.shape[1]]
    v = np.array([np.nanmean(im[(xx - n[0] - r * math.cos(t0 + math.radians(q)))**2 + (yy - n[1] - r * math.sin(t0 + math.radians(q)))**2 <= 16]) for q in range(0, 360, 10)])
    bg = np.nanmedian(im); v = (v - bg) / (1.4826 * np.nanmedian(abs(im - bg))); far = v[6:31]
    return [name, '%s %d' % (ser, num_), round(yr, 1), state, round(r, 1), round(v[0], 2), round(float(np.nanmedian(far)), 2), round(float(np.nanmax(far)), 2), bool(v[0] > np.nanmax(far))]

if __name__ == '__main__':
    with ThreadPoolExecutor(3) as ex:
        jobs = [j for p in ex.map(plates, STARS) for j in p]; out = list(ex.map(ring, jobs))
    with open(sys.argv[1], 'w', newline='') as f:
        c = csv.writer(f); c.writerow(['star', 'plate', 'year', 'pipeline', 'separation_px', 'at_star_sigma', 'ring_median_sigma', 'ring_max_sigma', 'star_brightest']); c.writerows(out)
    m = [r for r in out if r[3] == 'missed']; print(len(out), 'plates;', len(m), 'missed;', sum(r[-1] for r in m), 'of those brightest at the star')
