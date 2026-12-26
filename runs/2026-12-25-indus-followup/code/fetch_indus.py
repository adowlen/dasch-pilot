"""Fetch Gaia DR3 classification data and the WISE infrared record for the Indus star.

Public archive queries only (NASA IRSA TAP, ESA Gaia TAP async). No DASCH requests, no keys.
ESA's sync endpoint was returning 503s and dropped connections on 2026-12-25, so Gaia
source basics come from IRSA's copy of gaia_dr3_source (the route the cl-25 fetch used)
and the astrophysical parameters table comes through ESA's async service.
Run: python3 runs/2026-12-25-indus-followup/code/fetch_indus.py
Writes CSVs into ../data/.
"""
import csv, io, os, sys, time, urllib.error, urllib.parse, urllib.request

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(H, 'data')
os.makedirs(DATA, exist_ok=True)
SID = '6509201371504803840'
RA, DEC = 330.18625, -54.38671
IRSA = 'https://irsa.ipac.caltech.edu/TAP/sync'
GAIA_ASYNC = 'https://gea.esac.esa.int/tap-server/tap/async'

def get(url, data=None, tries=6):
    req = urllib.request.Request(url, data=data, headers={'User-Agent': 'dasch-pilot-indus-followup'})
    for k in range(tries):
        try:
            return urllib.request.urlopen(req, timeout=300).read().decode()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and k < tries - 1:
                print('  HTTP', e.code, '- retry in', 15 * (k + 1), 's', flush=True)
                time.sleep(15 * (k + 1)); continue
            raise ValueError('HTTP ' + str(e.code) + ': ' + e.read().decode()[:400])
        except Exception as e:
            if k < tries - 1:
                print('  ', type(e).__name__, '- retry in', 15 * (k + 1), 's', flush=True)
                time.sleep(15 * (k + 1)); continue
            raise
    raise ValueError('retries exhausted')

def irsa(query):
    u = IRSA + '?' + urllib.parse.urlencode({'FORMAT': 'CSV', 'QUERY': query})
    t = get(u)
    if not t.lstrip().startswith(('source_id', 'designation', 'mjd', 'ra')):
        raise ValueError('not a table: ' + t[:300])
    return list(csv.DictReader(io.StringIO(t)))

def gaia_async(query):
    body = urllib.parse.urlencode({'REQUEST': 'doQuery', 'LANG': 'ADQL',
                                   'FORMAT': 'csv', 'QUERY': query}).encode()

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None

    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(GAIA_ASYNC, data=body,
                                 headers={'User-Agent': 'dasch-pilot-indus-followup'})
    loc = None
    try:
        opener.open(req, timeout=120)
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 303, 307, 308):
            loc = e.headers['Location']
        else:
            raise
    if not loc:
        raise ValueError('no job location returned')
    job = loc.rstrip('/')
    for _ in range(60):
        phase = get(job + '/phase').strip()
        if phase == 'COMPLETED':
            t = get(job + '/results/result')
            return list(csv.DictReader(io.StringIO(t)))
        if phase in ('ERROR', 'ABORTED'):
            raise ValueError('async job ' + phase + ': ' + get(job + '/error')[:300])
        time.sleep(5)
    raise ValueError('async job did not complete in 5 minutes')

def save(name, rows, show=False):
    if not rows:
        print(name, ': NO ROWS'); return
    p = os.path.join(DATA, name)
    with open(p, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print(name, ':', len(rows), 'rows')
    if show:
        for r in rows:
            for k, v in r.items():
                if v not in ('', None): print('  ', k, '=', v)

# 1. Gaia source flags and GSP-Phot parameters, via IRSA's copy
rows = irsa(f"""SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec, ruwe,
phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag, bp_rp, has_xp_continuous, has_xp_sampled,
has_rvs, radial_velocity, radial_velocity_error, teff_gspphot, logg_gspphot, mh_gspphot,
ag_gspphot, ebpminrp_gspphot, distance_gspphot
FROM gaia_dr3_source WHERE source_id = {SID}""")
save('gaia_source.csv', rows, show=True)

# 2. Full astrophysical parameters (GSP-Spec, DSC, FLAME), via ESA async
try:
    rows = gaia_async(f"SELECT * FROM gaiadr3.astrophysical_parameters WHERE source_id = {SID}")
    save('gaia_astro_params.csv', rows, show=True)
except Exception as e:
    print('gaia_astro_params failed:', e)

# 3. AllWISE catalog photometry at the position
rows = irsa(f"""SELECT designation, ra, dec, w1mpro, w1sigmpro, w2mpro, w2sigmpro,
w3mpro, w3sigmpro, w4mpro, w4sigmpro, j_m_2mass, h_m_2mass, k_m_2mass, cc_flags
FROM allwise_p3as_psd WHERE CONTAINS(POINT('ICRS', ra, dec),
CIRCLE('ICRS', {RA}, {DEC}, 0.0006)) = 1""")
save('allwise_catalog.csv', rows, show=True)

# 4. NEOWISE-R single exposures (2013 onward)
rows = irsa(f"""SELECT mjd, w1mpro, w1sigmpro, w2mpro, w2sigmpro, qual_frame, saa_sep, moon_masked
FROM neowiser_p1bs_psd WHERE CONTAINS(POINT('ICRS', ra, dec),
CIRCLE('ICRS', {RA}, {DEC}, 0.0014)) = 1 ORDER BY mjd""")
save('neowise_singles.csv', rows)

# 5. AllWISE multiepoch photometry (2010 WISE epochs)
try:
    rows = irsa(f"""SELECT mjd, w1mpro_ep, w1sigmpro_ep, w2mpro_ep, w2sigmpro_ep
    FROM allwise_p3as_mep WHERE CONTAINS(POINT('ICRS', ra, dec),
    CIRCLE('ICRS', {RA}, {DEC}, 0.0014)) = 1 ORDER BY mjd""")
    save('allwise_mep.csv', rows)
except Exception as e:
    print('allwise_mep failed:', e)
print('DONE')
