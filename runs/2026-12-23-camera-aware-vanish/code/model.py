"""Loads the tables and builds, for any star, its similar stars and pooled listing curves."""
import numpy as np, pandas as pd, os
import camlib as L
S = pd.read_pickle('cache/stars.pkl').reset_index(drop=True); Z = np.load('cache/plates.npz'); P = {k: Z[k] for k in Z.files}; us = np.load('cache/series_names.npy'); NC = len(us)
badm = ~S.stdmag.between(5, 20); S['mag'] = np.where((S.n_use >= 5) | badm, S['median'], S.stdmag); S['mag'] = S.mag.fillna(S.stdmag).clip(5, 20)
S['ndm'] = S.ndm.clip(-10, 9); S['glare'] = S.glare.clip(-9, 6)
KD = 200
import re
src = open('daschlab_series.py').read(); SC = {x[1]: float(x[2]) for x in re.finditer(r'_add\(\s*"([\w-]+)",\s*SeriesKind\.\w+,\s*([\d.]+)', src)}; GRP = np.array([1 if SC.get(a, 600) >= 300 else 0 for a in us]); print('no scale for', [a for a in us if a not in SC]) if any(a not in SC for a in us) else None
fn = 'cache/hist.npz'
gb = np.digitize(S.glare, [-3, -1.5, -.5, .3])          # five glare classes, used only for the weak background curve
if os.path.exists(fn): h = np.load(fn); N, K, G = h['N'], h['K'], h['G']
else:
    st = P['star']; b = L.xbin(P['lim'] - S.mag.values[st]); f = (st.astype(np.int64) * NC + P['ser']) * L.NX + b; sh = (len(S), NC, L.NX)
    N = np.bincount(f, minlength=np.prod(sh)).reshape(sh).astype(np.float32); K = np.bincount(f[P['state'] == 3], minlength=np.prod(sh)).reshape(sh).astype(np.float32)
    d = (S.primary.values == 1); A = K[d].sum((0, 1)) / np.maximum(N[d].sum((0, 1)), 1); G = np.zeros((5, NC, L.NX))
    for q in range(5): s = d & (gb == q); a = (K[s].sum((0, 1)) + 5 * A) / (N[s].sum((0, 1)) + 5); G[q] = (K[s].sum(0) + 20 * a) / (N[s].sum(0) + 20)
    np.savez(fn, N=N, K=K, G=G)
pool = np.where((S.primary == 1) & ~S.offset_entry & S.stdmag.between(5, 20) & S.eligible)[0]      # similar stars are drawn from eligible stars only
late = np.array([a in ('dnb', 'dnr', 'dny', 'dsb', 'dsr', 'dsy', 'rh', 'mc') for a in us]); q = N[:, late][:, :, 5:].sum(2); q = q / np.maximum(q.sum(1, keepdims=True), 1)
fq = {f: q[g.index].mean(0) for f, g in S.groupby('field')}
sepc = lambda s: np.log10(np.clip(s, 5, 150)) / .12
feat = np.c_[S.mag / .5, sepc(S.nsep), np.where(S.nsep < 150, S.ndm.clip(-6, 1), 1) / 1., S.glare.clip(-3, 3) / .4]
def donors(i, k=KD):
    ov = {f: np.minimum(v, fq.get(S.field[i], q[i])).sum() for f, v in fq.items()}; w = pool[(S.field.values[pool] == S.field[i]) | (np.array([ov[f] for f in S.field.values[pool]]) >= .5)]; w = w[w != i]
    d = ((feat[w] - feat[i]) ** 2).sum(1); o = np.argsort(d)[:k]; return w[o], np.sqrt(d[o])
def curves(j, i):
    n, k = N[j].sum(0), K[j].sum(0); return (k + 5 * G[gb[i]]) / (n + 5)
def star(i, mag=None, j=None):
    a, b = S.plo[i], S.phi[i]; t, c, lim, u = P['t'][a:b], P['ser'][a:b].astype(np.int64), P['lim'][a:b], P['state'][a:b] == 3
    if j is None: j, _ = donors(i)
    C = curves(j, i); g = C[c, L.xbin(lim - (S.mag[i] if mag is None else mag))]; dE = (N[j] * C).sum(2).astype(np.float64); dk = K[j].sum(2).astype(np.float64)
    return t, c, g, u, dk, dE
