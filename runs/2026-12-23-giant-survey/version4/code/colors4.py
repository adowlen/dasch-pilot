"""Plate color terms (review of Dec 24, point 4). The color term belongs to the plate, so one exposure list settles every plate that covers its position.
  colors4.py add FILE...   merge exposure lists already on disk (queryexps answers) into rule_data/plate_colors.csv.gz. A plate that has a value keeps it; a differing value stops the merge.
  colors4.py list          what the stand-ins still lack: colors/missing_plates.csv, and colors/need_positions.csv, the fewest positions to ask about (greedy). Counts requests, makes none; 'fetch4.py colors' spends them.
Only plates that DASCH solved are counted (solution 0): an unsolved plate fails C14 whatever its color. After a change, make the stand-in tables and the miss model again."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collections, io, json, multiprocessing as mp
import numpy as np, pandas as pd
import conf, measure as M, neighbors4 as N, standins as SI
from conf import C, STAND, V
USE = ['series', 'platenum', 'mosnum', 'expnum', 'solnum', 'limMagApass', 'medianColortermApass']; OUT = V + '/colors'
def state():
    """plates with a value, and plates that DASCH lists without one"""
    c = pd.read_csv(C['colors'], dtype={'series': str}); k = pd.Series(list(zip(c.series, c.platenum.astype(int)))); has = c.medianColortermApass.notna().values; return set(k[has]), set(k[~has])
def solved(p): x = SI.raw(p); x = x[x.solution_number == 0]; return set(zip(x.series, x.plate_number.astype(int)))
def lacks(a): return a[0], solved(a[1]) - HAS
def missing(files):
    """{star: its solved plates without a color value}"""
    global HAS
    HAS, null = state()
    with mp.get_context('fork').Pool(2) as P: return dict(P.map(lacks, list(files.items()), chunksize=40)), null
def merge(files):
    c = pd.read_csv(C['colors'], dtype={'series': str}); x = pd.concat([pd.read_csv(io.StringIO('\n'.join(json.load(open(f)))) if f.endswith('.json') else f, usecols=USE, dtype={'series': str})[USE] for f in files]); x = x[x.solnum == 0]; k = ['series', 'platenum']
    v = x.dropna(subset='medianColortermApass').groupby(k).medianColortermApass.agg(['min', 'max']); old = c.set_index(k).medianColortermApass.reindex(v.index)
    if (v['max'] != v['min']).any() or ((old != v['max']) & old.notna()).any(): conf.stop('a plate has two different color terms')
    t = pd.concat([c[USE], x]).sort_values('medianColortermApass', na_position='last', kind='stable').drop_duplicates(k); t.to_csv(C['colors'] + '.tmp', index=False, compression='gzip'); os.replace(C['colors'] + '.tmp', C['colors']); print('plates', len(c), '->', len(t), '| with a color', int(c.medianColortermApass.notna().sum()), '->', int(t.medianColortermApass.notna().sum()))
def listing():
    I = pd.read_csv(STAND + '/index.csv').set_index('name'); files = {n: p for n, p in SI.files().items() if n in I.index}; L, null = missing(files); n = collections.Counter(p for v in L.values() for p in v); ask = {s: v - null for s, v in L.items()}; ask = {s: v for s, v in ask.items() if v}; pick = []
    left = set().union(*ask.values()) if ask else set()
    while left:
        s = max(ask, key=lambda k: (len(ask[k]), k)); got = ask.pop(s); left -= got; pick.append((s, I.ra[s], I.dec[s], len(got))); ask = {k: v - got for k, v in ask.items() if v - got}
    os.makedirs(OUT, exist_ok=True); pd.DataFrame([(*p, k, 'listed by DASCH without a value' if p in null else 'never asked') for p, k in sorted(n.items())], columns=['series', 'plate', 'stand_ins', 'why']).to_csv(OUT + '/missing_plates.csv', index=False); pd.DataFrame(pick, columns=['code', 'ra', 'dec', 'plates']).to_csv(OUT + '/need_positions.csv', index=False)
    extra = {w: len(set(zip(b.series, b.plate.astype(int))) - HAS) for w in ('blind_plates', 'wrong_dates') for b in [pd.read_csv(C[w], dtype={'series': str})]}
    print(json.dumps(dict(solved_plates_without_color=len(n), of_them_listed_without_value=len(set(n) & null), never_asked=len(set(n) - null), requests_needed=len(pick), requests_made=0, on_plate_lists_without_color=extra)))
if __name__ == '__main__':
    if sys.argv[1:2] == ['add'] and len(sys.argv) > 2: merge(sys.argv[2:])
    elif sys.argv[1:] == ['list']: listing()
    else: conf.stop(__doc__)
