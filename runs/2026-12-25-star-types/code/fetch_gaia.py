"""Get Gaia DR3 measurements for the 8,769 counted stars from NASA's infrared archive (IRSA).

Standard library only. No key, no DASCH requests. 57 small requests, one at a time.
Run from the repo root:  python3 runs/2026-12-25-star-types/code/fetch_gaia.py
Safe to stop and start again: finished fields are kept in parts/ and skipped.
Writes gaia_near_stars.csv.gz (every Gaia star within 10 arcsec of a counted star) and fetch_log.csv.
"""
import csv, gzip, io, math, os, sys, time, urllib.parse, urllib.request
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = os.environ.get('TAP_URL', 'https://irsa.ipac.caltech.edu/TAP/sync')
COLS = ('source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag,bp_rp,'
        'teff_gspphot,logg_gspphot,ag_gspphot').split(',')
stars = {}
for r in csv.DictReader(open(H + '/stars.csv')):
    stars.setdefault(r['field'], []).append((r['star'], float(r['ra']), float(r['dec'])))
fields = list(csv.DictReader(open(H + '/fields.csv')))
os.makedirs(H + '/parts', exist_ok=True)

def get(f):
    q = (f"select {','.join(COLS)} from gaia_dr3_source where phot_g_mean_mag<14.6 and "
         f"contains(point('ICRS',ra,dec),circle('ICRS',{f['ra']},{f['dec']},{f['r']}))=1")
    u = URL + '?' + urllib.parse.urlencode({'FORMAT': 'CSV', 'QUERY': q})
    for k in range(4):
        try:
            t = urllib.request.urlopen(u, timeout=180).read().decode()
            if not t.lstrip().startswith('source_id'):
                raise ValueError('not a table: ' + t[:300])
            return list(csv.DictReader(io.StringIO(t)))
        except Exception as e:
            print('  try', k + 1, 'failed:', e, flush=True); time.sleep(10 * (k + 1))
    return None

bad = []
for n, f in enumerate(fields, 1):
    out = f"{H}/parts/{f['f']}.csv"
    if os.path.exists(out): continue
    rows = get(f)
    if rows is None: bad.append(f['f']); continue
    pos = [(float(r['ra']), float(r['dec']), r) for r in rows]; pos.sort(key=lambda p: p[1])
    keep, have = [], 0
    import bisect
    decs = [p[1] for p in pos]
    for s, a, d in stars[f['f']]:
        hit = 0
        for ra, dec, r in pos[bisect.bisect_left(decs, d - 10/3600):bisect.bisect_right(decs, d + 10/3600)]:
            x = ((ra - a + 180) % 360 - 180) * math.cos(math.radians(d)) * 3600
            y = (dec - d) * 3600
            if x*x + y*y <= 100:
                keep.append([s, round(math.hypot(x, y), 3)] + [r[c] for c in COLS]); hit = 1
        have += hit
    with open(out + '.tmp', 'w', newline='') as h:
        w = csv.writer(h); w.writerow(['star', 'sep_arcsec'] + COLS); w.writerows(keep)
    os.replace(out + '.tmp', out)
    new = not os.path.exists(H + '/fetch_log.csv')
    with open(H + '/fetch_log.csv', 'a', newline='') as h:
        w = csv.writer(h)
        if new: w.writerow(['field', 'gaia_rows', 'our_stars', 'our_stars_with_a_gaia_star'])
        w.writerow([f['f'], len(rows), len(stars[f['f']]), have])
    print(f"{n}/{len(fields)} {f['f']}: {len(rows)} Gaia stars, {have} of {len(stars[f['f']])} of ours found", flush=True)
    time.sleep(1)
if bad: sys.exit('Fields still missing, run again: ' + ' '.join(bad))
with gzip.open(H + '/gaia_near_stars.csv.gz', 'wt', newline='') as g:
    w = csv.writer(g); w.writerow(['star', 'sep_arcsec'] + COLS); n = 0
    for f in fields:
        for r in list(csv.reader(open(f"{H}/parts/{f['f']}.csv")))[1:]: w.writerow(r); n += 1
print('DONE.', n, 'rows in gaia_near_stars.csv.gz')
