#!/usr/bin/env python3
"""Are a flagged star's missing detections filed under a neighboring catalog entry?

For each flag in runs/2026-12-23-missing-plate-search/flags.csv, reads the light curve of
every catalog entry within 60 arcsec and, on each deep in-window plate where the star has
no detection, takes the detection nearest the star's position:
  filed_elsewhere_*       within 12 arcsec of the star and nearer to it than to the entry
                          it is listed under; normal_mag = within 0.5 mag of the median
  only_neighbor_detected  something within 60 arcsec, but nearer the neighbor
  nothing_within_60       no detection at all
still_flagged: whether the search flags the star once normal_mag detections count as normal.

Usage: check_neighbor_entries.py WORKDIR OUT.csv      (WORKDIR/lc from the search; resumable)
"""
import csv, glob, gzip, json, os, sys, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure_dimming_recovery as R
from prototype_missing_detector import find
from run_missing_plate_search import WRONG, slice_census
warnings.filterwarnings('ignore')
sep = lambda r, d, a, b: np.hypot((r - a) * np.cos(np.radians(b)), d - b) * 3600

def full(wd, n):
    r = json.load(gzip.open(os.path.join(wd, 'lc', n + '.json.gz'))); d = pd.DataFrame(list(csv.reader(r[1:])), columns=r[0].split(','))
    for c in ('ra_deg', 'dec_deg', 'magcal_magdep'): d[c] = pd.to_numeric(d[c], errors='coerce')
    return d.assign(key=d.series + d.plate_number + '_' + d.solution_number)

if __name__ == '__main__':
    wd, out = sys.argv[1:3]; F = pd.read_csv(os.path.join(R.ROOT, 'runs', '2026-12-23-missing-plate-search', 'flags.csv')); rows = []
    cat = {os.path.basename(d[:-1]): pd.DataFrame(json.load(open(d + 'census.json'))['sources'].values()) for d in glob.glob(os.path.join(R.ROOT, 'runs', '2026-12-22-dimming-batch[2-6]', '*', ''))}
    sc = slice_census(wd); cat.update({f: sc[sc.field == f] for f in sc.field.unique()})
    for q in F.itertuples():
        c = cat[q.field]; c = c.assign(s=sep(c.ra_deg.astype(float), c.dec_deg.astype(float), q.ra, q.dec)); c = c[(c.s < 60) & (c.ref_text != q.star)]
        with ThreadPoolExecutor(5) as ex: assert all(ex.map(R.fetch, [(wd, n.ref_text, n.ref_number, n.gsc_bin_index) for n in c.itertuples()]))
        t, ser, lim, m, use, nm = R.load(wd, q.star); a = full(wd, q.star); L = []
        for n in c.itertuples():
            b = full(wd, n.ref_text); b = b[b.ra_deg.notna()]; L.append(b.assign(st=sep(b.ra_deg, b.dec_deg, q.ra, q.dec), sn=sep(b.ra_deg, b.dec_deg, float(n.ra_deg), float(n.dec_deg))))
        j = pd.concat(L).sort_values('st').drop_duplicates('key').set_index('key').reindex(a.key) if L else None
        st, sn, bm = [j[x].values if L else np.full(len(a), np.nan) for x in ('st', 'sn', 'magcal_magdep')]
        g = nm & ~np.array([(x, int(y)) in WRONG for x, y in zip(a.series, a.plate_number)]); deep = g & np.isfinite(lim) & (lim >= q.median + .75) & (use | ~np.isfinite(m)); normal = g & use & (abs(m - q.median) < .5)
        w = deep & (t >= q.start) & (t < q.end); miss = w & ~np.isfinite(m); mis = (st < 12) & (st < sn); same = mis & (abs(bm - q.median) < .5)
        ev = find(t[g], ser[g], deep[g], (normal | (~np.isfinite(m) & same & g))[g])
        rows.append(dict(field=q.field, star=q.star, window=f'{q.start:.0f}-{q.end:.0f}', entries_within_60=len(c), deep=int(w.sum()), normal=int((w & normal).sum()), missing=int(miss.sum()), filed_elsewhere_normal_mag=int((miss & same).sum()), filed_elsewhere_other_mag=int((miss & mis & ~same).sum()),
                         only_neighbor_detected=int((miss & (st < 60) & ~mis).sum()), nothing_within_60=int((miss & ~(st < 60)).sum()), still_flagged=any(min(y, q.end) - max(x, q.start) > 0 for x, y in ev)))
    d = pd.DataFrame(rows); d.to_csv(out, index=False); print(d.iloc[:, 4:].sum().to_dict())
