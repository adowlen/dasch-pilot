import os, pickle, sys, functools, numpy as np, pandas as pd
os.environ.setdefault('OMP_NUM_THREADS', '1')
sys.path.insert(0, 'WORK/giants/scripts'); import fade, fade3, neighbors4 as N, fade4
V = 'WORK/giants/v4'; T = pd.read_csv(V + '/work/targets.csv'); NBL = pickle.load(open(V + '/work/stand_nb.pkl', 'rb'))
def split(field): import zlib; return zlib.crc32(('v4' + field).encode()) % 2      # half the fields choose, half check
T['half'] = T.field.map(split); T['kind'] = np.where(T['median'] <= 13, 'bright', 'faint')
def raw(n): return pickle.load(open(f'{V}/work/stand/{n}.pkl', 'rb'))
_r = {}
def rec(n):
    if n not in _r:
        if len(_r) > 2500: _r.clear()
        _r[n] = raw(n)['rec']
    return _r[n]
def star(n, k=10):
    u = raw(n)['usable']; return fade3.Star(u), fade4.Star(u, [rec(x) for x in NBL[n][:k]])
