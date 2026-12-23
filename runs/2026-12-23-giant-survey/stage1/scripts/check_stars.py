"""Check stars: published fade dates with sources (check_dates.csv) and DASCH catalog entries (check_ids.csv).
Catalog and plate-list endpoints only; no light curve is requested here."""
import csv, gzip, json, math, os, io, time
import api
W = api.W
jd2y = lambda jd: round(2000 + (jd - 2451545) / 365.25, 2)
P = [  # code name, ra, dec, position source
 ('TYC 2505-672-1', 148.291685, 33.897982, 'arXiv:1601.00135 sec 2'), ('J0754', 118.69125, 16.694722, 'arXiv:1001.1395 sec 2.2 (name J075445.9+164141)'),
 ('J0736', 114.027083, 21.236389, 'arXiv:1001.1395 sec 2.2 (name J073606.5+211411)'), ('J0830', 127.660417, 14.120278, 'arXiv:1001.1395 sec 2.2 (name J083038.5+140713)'),
 ('YZ Cep', 334.505083, 57.288111, 'arXiv:2612.10405; VSX agrees within 0.1 arcsec'), ('V3795 Sgr', 273.34825, -25.778, 'arXiv:1206.3448 table 1'),
 ('Z UMi', 225.505681, 83.063508, 'Wikipedia infobox, citing Gaia (secondary source)'), ('KIC 4644922', 288.80054, 39.71402, 'KIC V/133; thesis fig 7.43 agrees'),
 ('Indus', 330.18625, -54.38671, 'project repo')]
S = 'arXiv:2312.01843 table 5: JD of faintest point and duration only. Start and end are NOT published; window = minimum +/- duration'
D = [('TYC 2505-672-1', 1942.12, 1945.57, 'confirmed', 'arXiv:1601.00135 sec 4.2: mid-eclipse JD 2431033.91 +/- 4.86, duration ~3.45 yr; window = mid +/- 1.725 yr. Sec 3 says 1942-1945'),
 ('J0754', 1930, 1940, 'confirmed, to about a year', 'arXiv:1001.1395 sec 2.2-2.3: sharp drop around 1930, recovery in 10 years; main phase 1930-1940. An 1892 dip is unconstrained'),
 ('J0736', 1930, 1960, 'decades only: outer limits', 'arXiv:1001.1395 sec 2.2: 1 mag dip from 1930s to 1950s; no years given'),
 ('YZ Cep', 1924.55, 1941.97, 'confirmed', 'arXiv:2612.10405: first faint 1924 Jul 20, main recovery 1940 Oct 27 to Nov 25, tail to 1941.75-1941.97'),
 ('J0830', '', '', 'no dates: not scored', 'arXiv:1001.1395 sec 2.2: declined 1 mag in a century'),
 ('KIC 4644922', 1890, 1969, 'decades only: not scored', 'Tang 2012 thesis sec 7.3.2 and 7.5: 2.5 mag from the 1890s to the 1960s, ~60 years; thought to be a post-AGB star'),
 ('Indus', '', '', 'candidate: not scored', 'project repo dossier')]
V = [(2418457, '<', 640, 13.54), (2428395, '', 94, 13.83), (2431619, '', 385, 13.82), (2441153, '>', 410, 14.40), (2444023, '<', 140, 13.60)]
Z = [(2413364, '', 10, '13.63'), (2414826, '>', 5, '13.53'), (2415925, '>', 5, '>15.55'), (2419092, '<', 200, '13.52'), (2422376, '', 755, '>14.76'), (2424945, '<', 130, '13.58'), (2425681, '<', 400, '>14.15'), (2428016, '', 180, '>15.19'), (2428520, '', 240, '>15.15'), (2428931, '', 120, '>15.13'), (2429457, '', 184, '>13.72'), (2430076, '', 872, '16.25'), (2430070, '', 305, '>14.82'), (2431329, '', 230, '>14.82'), (2432646, '', 328, '15.60'), (2432040, '', 266, '>15.00'), (2433397, '<', 250, '14.53'), (2434120, '', 596, '>15.44'), (2442490, '', 598, '>15.44'), (2445208, '', 150, '>13.01')]
for n, T in (('V3795 Sgr', V), ('Z UMi', Z)):
    for jd, q, d, b in T:
        y = jd2y(jd); st = 'long enough (180 d+)' if d >= 180 and q != '<' else 'upper limit only' if q == '<' else 'too short for the fade definition'
        D.append((n, round(y - d / 365.25, 2), round(y + d / 365.25, 2), 'minimum confirmed, edges not published; ' + st, f'{S}. Minimum {jd} ({y}), duration {q}{d} d, B min {b}'))
with open(os.path.join(W, 'check_dates.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['star', 'window_start', 'window_end', 'status', 'source']); w.writerows(D)
out = []
for n, ra, dec, src in P:
    rows = list(csv.DictReader(io.StringIO('\n'.join(api.post('querycat', dict(refcat='apass', ra_deg=ra, dec_deg=dec, radius_arcsec=75))))))
    for r in rows:
        a, d = float(r['ra_deg']), float(r['dec_deg']); dra = (a - ra + 180) % 360 - 180; r['sep'] = math.hypot(dra * math.cos(math.radians(dec)), d - dec) * 3600; r['m'] = float(r['stdmag'] or 'nan')
    near = sorted([r for r in rows if r['sep'] < 5], key=lambda r: r['sep']); b = near[0] if near else None
    nb = [(round(r['sep'], 1), r['m']) for r in rows if b and r is not b and r['sep'] <= 62 and r['m'] < b['m'] + 2]
    out.append(dict(star=n, ra=ra, dec=dec, position_source=src, ref_text=b and b['ref_text'], ref_number=b and b['ref_number'], gsc_bin_index=b and b['gsc_bin_index'], sep_arcsec=b and round(b['sep'], 2), stdmag=b and b['m'], color=b and b['color'], n_within_5=len(near), others_within_5=';'.join(f"{r['ref_text']} {r['sep']:.1f} {r['m']}" for r in near[1:]), bright_neighbors_60=';'.join(map(str, nb))))
    q = api.post('queryexps', dict(ra_deg=ra, dec_deg=dec))
    with gzip.open(os.path.join(W, 'exp', 'chk_' + n.replace(' ', '_') + '.csv.gz'), 'wt') as f: f.write('\n'.join(q))
with open(os.path.join(W, 'check_ids.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, out[0].keys()); w.writeheader(); w.writerows(out)
