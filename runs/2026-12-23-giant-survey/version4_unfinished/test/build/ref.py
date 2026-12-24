"""Step 4. Reference searches used only to set the pass mark: my own plain neighbor search (a stand-in for 'a search that works'; written without seeing version 4), and versions 2 and 3 (known failures)."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, 'WORK/giants/scripts'); sys.path.insert(0, 'WORK/giants/v4test/sealed/build'); import fade, fade3; from stats import star
YR = 365.25
def limits(amp): return (180., .7) if amp < .08 else (2 * YR, .83) if amp < .15 else (2 * YR, 1.39)
def periodic(e):
    m = np.sort([(x['start'] + x['end']) / 2 for x in e]); g = np.diff(m); return len(m) >= 3 and (np.abs(g - g.mean()) <= .15 * g.mean()).all()
def old(t, amp, missing):
    S = star(t); d, D = limits(amp); e = S.fades(S.mag, d, mindepth=D) if missing else S.find(S.nights(S.mag, missing=False), 1, d, mindepth=D, g=0.); return [] if periodic(e) else [(x['start'], x['end'], x['depth']) for x in e]
class Field:
    """seen or missed, for every neighbor on every plate of a field"""
    def __init__(s, N):      # N: list of (normal mag, table)
        x = []
        for n, t in N:
            u = fade3.usable(t); u = u[~u.rejected]; x.append(pd.DataFrame(dict(p=u.series.astype(str) + '/' + u.plate.astype(str), n=n, seen=u.ok.values.astype(float))))
        x = pd.concat(x); s.id = {p: i for i, p in enumerate(x.p.unique())}; k = x.p.map(s.id).values; o = np.lexsort((x.n.values, k)); s.k, s.n, s.y = k[o], x.n.values[o], x.seen.values[o]; s.a = np.searchsorted(s.k, np.arange(len(s.id) + 1))
    def rate(s, plates, M, w=.45):
        """chance that a star of magnitude M is seen on each plate, from neighbors within about 0.45 mag (weight 3 on 'unknown = nan')"""
        r = np.full((len(plates), len(M)), np.nan); c = np.zeros((len(plates), len(M)))
        for i, p in enumerate(plates):
            j = s.id.get(p)
            if j is None: continue
            n, y = s.n[s.a[j]:s.a[j + 1]], s.y[s.a[j]:s.a[j + 1]]; W = np.exp(-.5 * ((n[:, None] - M) / w) ** 2); q = W.sum(0); c[i] = q; r[i] = np.where(q > .5, (W * y[:, None]).sum(0) / np.maximum(q, 1e-9), np.nan)
        return r, c
DD = np.array([.75, 1., 1.35, 1.75, 2.25, 3., 4.])
def neighbor_search(t, amp, F, loss, thr=20., second=4.):
    S = star(t); z = S.level(S.mag)
    if z is None: return []
    det, miss, x, lim, normal, deep, sh, good = z; mind, mdep = limits(amp); q = (det | (~np.isfinite(S.mag) & ~S.rej & (np.bincount(S.cam[det], minlength=S.nc) >= 20)[S.cam])); i = np.flatnonzero(q); seen = det[i]
    M = normal + np.r_[0, DD]; sd = 1.6 * amp if amp >= .08 else 0.; V = np.r_[-1.22, 0, 1.22] * sd if sd else np.zeros(1); pl = (S.t.series.astype(str) + '/' + S.t.plate.astype(str)).values[i]      # a pulsating star is averaged over its own swing
    R, c, own = 0, 0, 0
    for v_ in V: a_ = F.rate(pl, np.clip(M + v_, 10, 14.2)); R = R + a_[0] / len(V); c = c + a_[1] / len(V); own = own + np.interp((lim[i][:, None] - M - v_), loss.margin, loss.seen) / len(V)
    w = np.clip(c / 4, 0, 1) * np.isfinite(R); p = np.where(w > 0, w * np.nan_to_num(R) + (1 - w) * own, own)
    p = np.minimum(p, own + .1); hi = p[:, 0] > .8; yb = pd.Series(~seen[hi]).groupby((S.year[i][hi] / 2).astype(int)).agg(['mean', 'size']); yb = yb[yb['size'] >= 8]['mean']; base = float(np.clip(yb.median() if len(yb) else .05, .02, .4)); p = np.clip(p, .01, .98); p0 = np.minimum(p[:, :1], 1 - max(base, .02)); p1 = p[:, 1:]; e = (x[i] - normal)[:, None]; sg = float(np.hypot(.2, 1.6 * amp)); g = lambda v: .97 * np.exp(-.5 * (v / sg) ** 2) / sg / 2.507 + .03 / 8
    l = np.where(seen[:, None], np.log(g(np.nan_to_num(e) - DD)) + np.log(p1) * .3 - np.log(g(np.minimum(np.nan_to_num(e), 9))) - np.log(p0) * .3, np.log(1 - p1) - np.log(1 - p0)); l = np.clip(l, -4, 4)
    y = S.year[i]; nt = S.night[i]; cam = S.cam[i]; kk, inv = np.unique(nt.astype(np.int64) * 100 + cam, return_inverse=True); cnt = np.bincount(inv); l = np.stack([np.bincount(inv, l[:, d]) / cnt for d in range(len(DD))], 1); y = np.bincount(inv, y) / cnt; cam = kk % 100; o = np.argsort(y, kind='stable'); l, y, cam = l[o], y[o], cam[o]; n = len(y); free = np.ones(n, bool); out = []
    use = [d for d in range(len(DD)) if DD[d] >= max(mdep, 2.2 * 1.6 * amp)]
    def rules(a, b, d):
        L = l[a:b + 1, d]; up = l[:, 0]; tell = lambda v: (v[np.abs(v) > .3] < 0); before, after = tell(up[:a])[-10:], tell(up[b + 1:])[:10]      # nights that can tell, nearest ten on each side
        return L.sum() - np.bincount(cam[a:b + 1], L, minlength=100).max() >= second and (L[np.abs(L) > .3] > 0).mean() >= .6 and b - a + 1 >= 5 and before.sum() >= 5 and after.sum() >= 5
    for _ in range(20):
        C = []
        for d in use:
            v = np.where(free, l[:, d], -50.); c = np.r_[0, np.cumsum(v)]; lo = np.searchsorted(y, y - mind / YR, 'right') - 1; best = None      # lo: latest start that gives the shortest length
            for j in np.flatnonzero(lo >= 0):
                a = np.searchsorted(y, y[j] - 25); k = a + np.argmin(c[a:lo[j] + 1]) if lo[j] >= a else -1
                if k >= 0 and (best is None or c[j + 1] - c[k] > best[0]): best = (c[j + 1] - c[k], k, j, d)
            if best and best[0] >= thr: C.append(best)
        if not C: break
        C.sort(reverse=True); g = [q for q in C if rules(*q[1:])]; s_, a, b, d = (g or C)[0]
        if g: out.append(dict(start=y[a], end=y[b], depth=DD[d], score=s_))
        free[a:b + 1] = False
    return [] if periodic(out) else [(q['start'], q['end'], q['depth']) for q in out]
