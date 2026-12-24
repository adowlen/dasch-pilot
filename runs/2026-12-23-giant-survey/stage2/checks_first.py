"""Test stars only: download, build tables, and count nights in and around their published fades. Prints no magnitudes."""
import json, os, sys, io, gzip
import pandas as pd, numpy as np
from concurrent.futures import ThreadPoolExecutor
import api, fetch, plate_colors, measure, fade
W = api.W; c = pd.read_csv(W + '/check_ids.csv'); T = [('CHK_' + r.star.replace(' ', '_'), r.ref_number, r.gsc_bin_index) for r in c.itertuples()]
with ThreadPoolExecutor(5) as ex: print('fetched', sum(ex.map(fetch.one, T)), 'of', len(T), 'requests so far', api.count())
t = plate_colors.table(); color = t.set_index([t.series, t.platenum.astype(int)]).medianColortermApass.to_dict(); R = measure.rules(); D = pd.read_csv(W + '/check_dates.csv'); cov = []; os.makedirs(W + '/tables', exist_ok=True); res = []
for r in c.itertuples():
    code = 'CHK_' + r.star.replace(' ', '_'); x = pd.read_csv(f'{W}/lc/{code}.csv.gz', usecols=measure.NEED, dtype={'series': str}); q = measure.table(x, r.ra, r.dec, color, R); q.to_csv(f'{W}/tables/{code}.csv.gz', index=False); cov.append(measure.cover(code, q)); g = q[q.ok]; z = g[g.series.map(g.series.value_counts()) >= 20]
    for d in D[D.star == r.star].itertuples():
        a, b = d.window_start, d.window_end
        if not np.isfinite(a): continue
        if r.star == 'J0736': a, b = 1935, 1950
        if r.star == 'V3795 Sgr' or r.star == 'Z UMi':
            if 'long enough' not in d.status: continue
            h = (b - a) / 4; m = (a + b) / 2; a, b = m - h, m + h      # window = minimum +/- half the duration
        i = z.year.between(a, b); res.append(dict(star=r.star, start=round(a, 2), end=round(b, 2), nights_in=z[i].night.nunique(), cameras_in=z[i].series.nunique(), nights_before=z[z.year < a].night.nunique(), nights_after=z[z.year > b].night.nunique(), testable=fade.testable(g, a, b)))
cov = pd.DataFrame(cov); print(cov[['code', 'rows', 'det_std', 'lost_c14', 'lost_c15_red', 'lost_no_color', 'lost_wrong_date', 'plates_ok', 'nights_ok', 'series20', 'first', 'last']].to_string()); res = pd.DataFrame(res); res.to_csv(W + '/check_testable.csv', index=False); print(res.to_string())
