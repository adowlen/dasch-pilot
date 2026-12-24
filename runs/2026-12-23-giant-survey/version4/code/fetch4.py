"""Spends the requests that 'analyze4.py neighbors SET' listed: catalog circles, then light curves. Repeat the two until nothing is needed (at most four rounds).
  fetch4.py survey|colors --project-used N [--project-cap 100000]     N: requests in the project's sync ledger at this moment, without this search's own that the ledger doesn't hold yet
'colors' asks for the exposure lists that 'colors4.py list' named and adds them to the plate color table.
Survey stars: only after a passing verdict. Curves that can't be had are listed in nb/failed.csv; a failed catalog circle stops the search until it is had."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import argparse, gzip, json
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import api, colors4, conf
from circles import CONE
from conf import C, NB
def save(f, r):
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with gzip.open(f + '.tmp', 'wt', 6) as g: g.write('\n'.join(r))
    os.replace(f + '.tmp', f)
def circle(q):
    r = api.post('querycat', dict(refcat='apass', ra_deg=q.ra, dec_deg=q.dec, radius_arcsec=CONE)); r and save(f'{NB}/circles/{q.ra:.4f}_{q.dec:.4f}.csv.gz', r); return bool(r)
def light(q):
    r = api.post('lightcurve', dict(refcat='apass', ref_number=int(q.ref_number), gsc_bin_index=int(q.gsc_bin_index))); r is not None and save(f'{NB}/lc/{int(q.ref_number)}.csv.gz', r); return r is not None
def plates(q):
    r = api.post('queryexps', dict(ra_deg=q.ra, dec_deg=q.dec)); r and save(f'{colors4.OUT}/exposures/{q.code}.csv.gz', r); return bool(r)
def colors(used, cap):
    A = pd.read_csv(colors4.OUT + '/need_positions.csv'); A = A[[not os.path.exists(f'{colors4.OUT}/exposures/{c}.csv.gz') for c in A.code]]; api.BUDGET = cap - used; os.makedirs(NB, exist_ok=True)
    if len(A) > api.BUDGET: conf.stop(f'{len(A)} requests needed, {api.BUDGET} left in the project')
    with ThreadPoolExecutor(4) as ex: a = list(ex.map(plates, A.itertuples()))
    d = colors4.OUT + '/exposures'; colors4.merge([f'{d}/{f}' for f in sorted(os.listdir(d)) if f.endswith('.csv.gz')]); print('exposure lists', sum(a), 'of', len(A), '| requests made', api.count(), '(enter these in the project ledger)')
def main(which, used, cap):
    if which == 'survey' and not (os.path.exists(C['verdict']) and json.load(open(C['verdict'])).get('passed') is True): conf.stop('no passing verdict; nothing is fetched for survey stars')
    api.BUDGET = cap - used; d = f'{NB}/{which}'; A, B = pd.read_csv(d + '/need_circles.csv'), pd.read_csv(d + '/need_curves.csv'); os.makedirs(NB, exist_ok=True)
    if len(A) + len(B) > api.BUDGET: conf.stop(f'{len(A) + len(B)} requests needed, {api.BUDGET} left in the project')
    with ThreadPoolExecutor(4) as ex: a, b = list(ex.map(circle, A.itertuples())), list(ex.map(light, B.itertuples()))
    bad = B[[not x for x in b]]; f = NB + '/failed.csv'
    if len(bad): bad.to_csv(f, mode='a', header=not os.path.exists(f), index=False)
    print('circles', sum(a), 'of', len(A), '| curves', sum(b), 'of', len(B), '| failed', list(bad.ref_text), '| requests made', api.count(), '(enter these in the project ledger)')
if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('set', choices=['survey', 'colors']); p.add_argument('--project-used', type=int, required=True); p.add_argument('--project-cap', type=int, default=100000); a = p.parse_args(); colors(a.project_used, a.project_cap) if a.set == 'colors' else main(a.set, a.project_used, a.project_cap)
