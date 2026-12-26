"""Retry the ESA async fetch of gaiadr3.astrophysical_parameters for the Indus star.

The first attempt's job did not finish inside a 5 minute poll; this one polls up to
about 20 minutes and writes gaia_astro_params.csv when the job completes.
"""
import csv, io, os, time, urllib.error, urllib.parse, urllib.request

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(H, 'data')
SID = '6509201371504803840'
GAIA_ASYNC = 'https://gea.esac.esa.int/tap-server/tap/async'
Q = f"SELECT * FROM gaiadr3.astrophysical_parameters WHERE source_id = {SID}"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = urllib.request.build_opener(NoRedirect)
body = urllib.parse.urlencode({'REQUEST': 'doQuery', 'LANG': 'ADQL',
                               'FORMAT': 'csv', 'QUERY': Q}).encode()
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
assert loc, 'no job location'
job = loc.rstrip('/')
print('job:', job, flush=True)
for i in range(240):
    phase = urllib.request.urlopen(job + '/phase', timeout=60).read().decode().strip()
    if phase == 'COMPLETED':
        t = urllib.request.urlopen(job + '/results/result', timeout=120).read().decode()
        rows = list(csv.DictReader(io.StringIO(t)))
        p = os.path.join(DATA, 'gaia_astro_params.csv')
        with open(p, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
        print('WROTE', p, len(rows), 'rows')
        for r in rows:
            for k, v in r.items():
                if v not in ('', None): print('  ', k, '=', v)
        break
    if phase in ('ERROR', 'ABORTED'):
        print('job', phase); break
    if i % 12 == 0: print('phase:', phase, flush=True)
    time.sleep(5)
else:
    print('still not complete after 20 minutes')
