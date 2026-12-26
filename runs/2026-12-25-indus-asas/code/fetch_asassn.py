"""Fetch the ASAS-SN Sky Patrol V3 light curve for the Indus star.

Uses the official asassnV3 client, anonymous small download. Crossmatch by Gaia
source id first, cone search as fallback. Saves the raw curve to ../data/.
"""
import os, sys
sys.path.insert(0, os.path.expanduser('~/workspace/projects/dasch-pilot/venv/lib/python3.12/site-packages'))
from asassnV3 import Client

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(H, 'data'); os.makedirs(DATA, exist_ok=True)
SID = 6509201371504803840
RA, DEC = 330.18632727500, -54.38676070448

c = Client()
star_id = None
try:
    g = c.gaia(SID)
    print('gaia crossmatch:', g)
    if g:
        star_id = g[0].get('id') or g[0].get('star_id') or g[0].get('target_id')
except Exception as e:
    print('gaia crossmatch failed:', type(e).__name__, str(e)[:200])
if star_id is None:
    rows = c.cone(RA, DEC, radius_arcsec=36, limit=10)
    print('cone matches:', rows)
    if rows:
        star_id = rows[0].get('id') or rows[0].get('star_id') or rows[0].get('target_id')
print('star_id:', star_id)
assert star_id, 'no ASAS-SN counterpart found'
lc = c.star_lc(int(star_id))
print('columns:', list(lc.columns.keys()) if hasattr(lc, 'columns') else type(lc))
out = os.path.join(DATA, 'asassn_lc.csv')
lc.save(out)
print('saved', out)
