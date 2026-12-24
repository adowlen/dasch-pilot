"""Step 3. Searches used only to work out the odds in plan.md. None of them is version 4, whose code was not read.
 design  my own reading of design.md items 2 to 7: what a search that works should manage
 plain   the earlier session's likelihood search, kept to the listed neighbors
 v3, v2  the versions that failed
 blindfold  the design's search with the neighbors ignored: every missing night counts, no quiet rate"""
import sys, os, ctypes, subprocess, json, numpy as np, pandas as pd
F_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, 'WORK/giants/scripts'); sys.path.insert(0, F_); import fade, fade3; from base import star
YR = 365.25; EDGE = np.array([.7, .8, .9, 1, 1.2, 1.5, 2, 3, 5.])
def _lib():
    so = '/tmp/ref4_%d.so' % os.path.getmtime(F_ + '/ref4.c')
    if not os.path.exists(so): subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-o', so, F_ + '/ref4.c', '-lm'])
    L = ctypes.CDLL(so); p = lambda t: np.ctypeslib.ndpointer(t, flags='C'); D, U, B, J = p(np.float64), p(np.uint64), p(np.int8), p(np.int32); d, i = ctypes.c_double, ctypes.c_int; L.fade4r.argtypes = [i, D, D, U, B, B, d, d, d, d, i, J, J, J, J, D, i, J, J, D, D]; return L
L4 = _lib()
def key(t): return (t.series.astype(str) + '/' + t.plate.astype(str)).values
def record(t):
    """design item 2: (plates expected, seen) or None"""
    S = star(t); z = S.level(S.mag)
    if z is None: return None
    det, miss, x, lim, normal, deep, sh, good = z; e = x[det] - normal
    if 1.4826 * np.median(np.abs(e - np.median(e))) > .3: return None
    have = np.isfinite(S.mag); big = np.bincount(S.cam[det], minlength=S.nc) >= 20; q = big[S.cam] & deep & (S.limit > 0) & S.t.c14.values & S.t.c15.values & ~S.t.meteor.values & ~S.t.wrong_date.values
    k = key(S.t); seen = set(k[have]); d = pd.DataFrame(dict(p=k[q], c=S.cam[q])).drop_duplicates('p'); d['s'] = d.p.isin(seen).values; g = d.groupby('c').s.agg(['size', 'mean']); al = 1 - d.s.mean(); bad = [c for c, r in g.iterrows() if (1 - r['mean'] if r['size'] >= 20 else al) > .1]; d = d[~d.c.isin(bad)]; return d.p.values, d.s.values
def vet(recs):
    r = [x for x in recs if x is not None]
    if not r: return pd.DataFrame(dict(n=[], s=[]))
    return pd.DataFrame(dict(p=np.concatenate([x[0] for x in r]), s=np.concatenate([x[1] for x in r]))).groupby('p').s.agg(['size', 'sum']).set_axis(['n', 's'], axis=1)
def limits(amp): return (180., .7) if amp < .08 else (2 * YR, .83) if amp < .15 else (2 * YR, 1.39)
def periodic(e): m = np.sort([(x['start'] + x['end']) / 2 for x in e]); g = np.diff(m); return len(m) >= 3 and (np.abs(g - g.mean()) <= .15 * g.mean()).all()
class Prep:
    def __init__(s, t, V=None):
        S = s.S = star(t); s.z = z = S.level(S.mag)
        if z is None: return
        det, miss, x, lim, normal, deep, sh, good = z; k = key(S.t)
        if V is None: s.vet, s.all = np.ones(len(k), bool), np.ones(len(k), bool)
        else: v = V.reindex(k); n, y = v.n.fillna(0).values.astype(float), v.s.fillna(0).values.astype(float); s.vet = (n >= 3) & (y >= .8 * n); s.all = s.vet & (y == n)
        s.margin = lim - normal; s.det, s.miss = det, miss & s.vet; s.x, s.lim, s.normal, s.deep = x, lim, normal, deep
def model(P):
    """design item 4 from a list of Prep"""
    rows = []
    for p in P:
        if p.z is None: continue
        q = p.vet & p.deep & (p.det | p.miss)
        if q.sum() < 20 or p.miss[q].mean() >= .1: continue
        rows.append(pd.DataFrame(dict(b=np.clip(np.digitize(p.margin[q], EDGE) - 1, 0, 7), a=p.all[q], c=p.S.name[p.S.cam[q]], m=p.miss[q])))
    d = pd.concat(rows); T = d.groupby(['b', 'a']).m.mean().unstack().reindex(columns=[False, True]).ffill().bfill().clip(lower=.01); d['e'] = T.values[d.b, d.a.astype(int)]; g = d.groupby('c').agg(m=('m', 'sum'), e=('e', 'sum'), n=('m', 'size')); f = ((g.m + 5) / (g.e + 5))[g.n >= 200].to_dict(); return T, f, d.m.mean()
def rate(p, M): T, f, _ = M; b = np.clip(np.digitize(p.margin, EDGE) - 1, 0, 7); return np.clip(T.values[b, p.all.astype(int)] * np.array([f.get(c, 1.) for c in p.S.name])[p.S.cam], .01, .9)
def search(p, amp, M, G=10., quiet=1, lim=None):
    if p.z is None: return []
    S, det, miss = p.S, p.det, p.miss; mind, mdep = lim or limits(amp); i = np.flatnonzero(det | miss); u, k = np.unique(S.night[i], return_inverse=True); n = len(u); D = det[i]; seen = np.bincount(k, D, n) > 0; use = D | ~seen[k]; v = np.where(D, p.x[i], p.lim[i]); iu, ku, vu = i[use], k[use], v[use]; o = np.lexsort((vu, ku)); iu, vu = iu[o], vu[o]; c = np.bincount(ku, minlength=n); a = np.r_[0, np.cumsum(c)][:-1]
    jd = np.add.reduceat(S.jd[iu], a) / c; m = .5 * (vu[a + (c - 1) // 2] + vu[a + c // 2]); q = np.flatnonzero(p.deep[i] & p.vet[i]); cn = pd.DataFrame(dict(n=k[q], c=S.cam[i[q]], d=D[q], e=rate(p, M)[i[q]], y=np.floor(S.year[i[q]]).astype(int))).groupby(['n', 'c'], as_index=False).agg(d=('d', 'max'), e=('e', 'max'), y=('y', 'first')); I = lambda x: np.ascontiguousarray(x, np.int32)
    co = np.searchsorted(cn.n.values, np.arange(n + 1)); args = (len(S.name), I(co), I(cn.c), I(~cn.d.astype(bool)), I(cn.y), np.ascontiguousarray(cn.e, float), quiet, I(np.r_[a, len(iu)]), I(S.cam[iu]), np.ascontiguousarray(vu, float)); ser = np.bitwise_or.reduceat(S.bit[iu], a); mask = np.zeros(n, np.int8); out = np.zeros(12); r = []; ms = (~seen).astype(np.int8)
    while len(r) < 40 and L4.fade4r(n, jd, m, ser, ms, mask, mdep, mind, fade3.MAXD, G, *args, out): x, y = int(out[0]), int(out[1]); mask[x:y + 1] = 1; r.append(dict(start=2000 + (jd[x] - 2451545) / YR, end=2000 + (jd[y] - 2451545) / YR, depth=out[2], S=out[7], need=int(out[10])))
    return [] if periodic(r) else r
