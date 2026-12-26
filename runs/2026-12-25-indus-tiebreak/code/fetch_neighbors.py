import urllib.request, urllib.parse, csv, io
RA, DEC = 330.18621, -54.38669
q = f"""SELECT designation AS design, ra, dec, w1mpro, w2mpro, w3mpro, w4mpro, w1snr, w2snr, w3snr, w4snr, ext_flg, cc_flags
FROM allwise_p3as_psd
WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {RA}, {DEC}, 0.025)) = 1"""
url = 'https://irsa.ipac.caltech.edu/TAP/sync?' + urllib.parse.urlencode({'QUERY': q, 'FORMAT': 'csv'})
rows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(url, timeout=180).read().decode())))
import math
for r in rows:
    dra = (float(r['ra']) - RA) * 3600 * math.cos(math.radians(DEC))
    ddec = (float(r['dec']) - DEC) * 3600
    r['sep_arcsec'] = round(math.hypot(dra, ddec), 1)
    r['pa_deg'] = round(math.degrees(math.atan2(dra, ddec)) % 360, 0)
rows.sort(key=lambda r: r['sep_arcsec'])
with open('runs/2026-12-25-indus-tiebreak/data/allwise_neighbors_90arcsec.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
for r in rows:
    print(r['sep_arcsec'], 'arcsec PA', r['pa_deg'], 'W1', r['w1mpro'], 'W2', r['w2mpro'], 'W3', r['w3mpro'], 'W4', r['w4mpro'], 'ext', r['ext_flg'], 'cc', r['cc_flags'], r['design'])
