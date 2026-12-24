"""Version 3 of the fade search (v3/design.md): a night on which the star was missed on a deep enough plate counts as 'at least this faint'.
Made-up pulsators, the periodic rule and constants come from version 2 (fade.py), which is unchanged."""
import ctypes, os, subprocess, tempfile
import numpy as np
import fade
H = os.path.dirname(os.path.abspath(__file__)); YR, MIND, MAXD = fade.YR, fade.MIND, fade.MAXD
MARGIN, G, TWO, MINDEPTH = .7, 10., 2, .7      # limit margin; level of the chance rule (set on stand-ins, see v3/design.md); plates of other cameras that must agree; shallowest fade (README, 'the last settings')
def given(e):
    """a depth that rests on missing nights is a lower bound (item 18)"""
    return ('at least ' if e['needs_missing'] else '') + f"{e['depth']:.2f}"
def _lib():
    so = os.path.join(tempfile.gettempdir(), f'fade3_{os.path.getmtime(H + "/fade3.c"):.0f}.so')
    if not os.path.exists(so): subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-o', so + str(os.getpid()), H + '/fade3.c', '-lm']); os.replace(so + str(os.getpid()), so)
    L = ctypes.CDLL(so); p = lambda t: np.ctypeslib.ndpointer(t, flags='C'); D, U, B, J = p(np.float64), p(np.uint64), p(np.int8), p(np.int32); d, i = ctypes.c_double, ctypes.c_int
    L.fade3.argtypes = [i, D, D, U, B, B, d, d, d, d, i, i, J, J, J, J, D, D]; L.shifts.argtypes = [i, D, D, J, i, d, D, J]; L.shifts.restype = None; return L
L = _lib()
def usable(t):
    """Rows kept: ok detections; rows where the star is missing (no magnitude listed, and none in any other row of the same plate); and rejected rows, which have a magnitude but aren't ok
    (wrong-date plates left out). Rejected rows are never searched: they only show on which nights a missing star was in fact there (design.md, item 13)."""
    ok = t.ok.astype(bool); wrong = t.wrong_date.astype(bool); key = t.series.astype(str) + '/' + t.plate.astype(str); seen = set(key[t.mag.notna()])
    miss = t.mag.isna() & t.limit.notna() & t.c14.astype(bool) & t.c15.astype(bool) & ~t.meteor.astype(bool) & ~wrong & ~key.isin(seen)
    miss &= ~key.where(miss).duplicated(); rej = t.mag.notna() & ~ok & ~wrong; return t.assign(rejected=rej)[ok | miss | rej]
class Star:
    """One star's usable rows. Everything takes a magnitude per row, NaN where the star is missing."""
    def __init__(s, t):
        s.t = t.sort_values('jd', kind='stable').reset_index(drop=True); s.name, c = np.unique(s.t.series.values.astype(str), return_inverse=True) if len(t) else ([], np.zeros(0, int))
        s.jd, s.mag, s.year = (s.t[k].values.astype(float) for k in ('jd', 'mag', 'year')); s.limit = np.where(s.t.limit.notna(), s.t.limit, -99.).astype(float); s.night = s.t.night.values; s.rej = s.t.rejected.values.astype(bool); s.u, s.nid = np.unique(s.night, return_inverse=True); s.cam = c.astype(np.int32); s.nc = len(s.name); s.bit = np.uint64(1) << (s.cam % 64).astype(np.uint64)
    def level(s, m, keep=None):
        """cameras with 20 or more detections, their shifts, the star's normal level, and which missing rows are deep enough"""
        have = np.isfinite(m); det = have & ~s.rej if keep is None else have & ~s.rej & keep; big = np.bincount(s.cam[det], minlength=s.nc) >= 20; det &= big[s.cam]
        if det.sum() < 20: return None
        sh, good = np.zeros(s.nc), np.zeros(s.nc, np.int32); L.shifts(int(det.sum()), s.jd[det], m[det], s.cam[det], s.nc, 200., sh, good); x = m - sh[s.cam]; lim = s.limit - sh[s.cam]; normal = np.median(x[det]); deep = lim >= normal + MARGIN
        miss = ~have & ~s.rej & big[s.cam] & deep
        near = s.rej & have; near[near] = x[near] < normal + MARGIN      # a rejected plate that shows the star less than 0.7 mag fainter than normal: that night's missing rows are dropped. Cameras with no shift have sh = 0
        if near.any(): miss &= ~(np.bincount(s.nid[near], minlength=len(s.u)) > 0)[s.nid]
        return det, miss if keep is None else miss & keep, x, lim, normal, deep, sh, good
    def nights(s, m, keep=None, missing=True):
        z = s.level(m, keep)
        if z is None: return None
        det, miss, x, lim, normal, deep, _, _ = z
        if not missing: miss = np.zeros(len(m), bool)
        i = np.flatnonzero(det | miss); u, k = np.unique(s.night[i], return_inverse=True); n = len(u); D = det[i]; seen = np.bincount(k, D, n) > 0; use = D | ~seen[k]; v = np.where(D, x[i], lim[i])
        iu, ku, vu, Du = i[use], k[use], v[use], D[use]; o = np.lexsort((vu, ku)); iu, vu, Du = iu[o], vu[o], Du[o]; c = np.bincount(ku, minlength=n); a = np.r_[0, np.cumsum(c)][:-1]
        q = np.flatnonzero(deep[i]); key = k[q] * s.nc + s.cam[i[q]]; tot = np.bincount(key, minlength=n * s.nc) > 0; got = np.bincount(key, D[q], n * s.nc) > 0
        run = lambda y: np.ascontiguousarray(np.concatenate([np.zeros((s.nc, 1), np.int32), np.cumsum(y.reshape(n, s.nc).T, 1, dtype=np.int32)], 1), np.int32)
        return dict(jd=np.add.reduceat(s.jd[iu], a) / c, m=.5 * (vu[a + (c - 1) // 2] + vu[a + c // 2]), ser=np.bitwise_or.reduceat(s.bit[iu], a), miss=(~seen).astype(np.int8), PN=run(tot), PK=run(tot & ~got), ps=np.r_[a, len(iu)].astype(np.int32), pc=s.cam[iu].astype(np.int32), pv=np.where(Du, vu, np.inf), normal=normal)
    def find(s, z, sign=1, mind=MIND, mindepth=MINDEPTH, g=None, most=40):
        """up to 40 runs that don't overlap, deepest first"""
        if z is None: return []
        mask = np.zeros(len(z['jd']), np.int8); o = np.zeros(12); r = []; m = np.ascontiguousarray(sign * z['m'], float); pv = np.ascontiguousarray(np.where(np.isfinite(z['pv']), sign * z['pv'], np.inf)); jd = z['jd']
        while len(r) < most and L.fade3(len(jd), jd, m, z['ser'], z['miss'], mask, mindepth, mind, MAXD, G if g is None else g, TWO, s.nc, z['PN'], z['PK'], z['ps'], z['pc'], pv, o):
            i, j = int(o[0]), int(o[1]); mask[i:j + 1] = 1
            r.append(dict(i=i, j=j, start=2000 + (jd[i] - 2451545) / YR, end=2000 + (jd[j] - 2451545) / YR, depth=o[2], nights=int(o[3]), base=o[4], scatter=o[5], quarter=o[6], missing_nights=int(z['miss'][i:j + 1].sum()), level=o[7], missed=int(o[8]), expected=o[9], needs_missing=int(o[10])))
        return r
    def fades(s, m, mind=MIND, **k): return s.find(s.nights(m), 1, mind, **k)
    def brightenings(s, m, mind=MIND, **k): return s.find(s.nights(m, missing=False), -1, mind, **k)
    def rates(s):
        """the star's own missing rate for each camera, floor 2%, for made-up curves"""
        z = s.level(s.mag); r = np.full(s.nc, .02)
        if z is None: return r
        det, miss, _, _, _, deep, _, _ = z; n, k = np.bincount(s.cam[deep & (det | miss)], minlength=s.nc), np.bincount(s.cam[miss], minlength=s.nc); a = k.sum() / max(n.sum(), 1); return np.maximum(np.where(n >= 20, k / np.maximum(n, 1), a), .02)
def remake(s, y, base, rate, r):
    """Made-up magnitudes on every usable plate: fainter than the limit, or missed at the camera's own rate, means missing. Rejected rows get one too, and say nothing if it is past their limit."""
    m = base + y + r.normal(0, np.clip(s.t.mag_rms.fillna(.15).values.astype(float), .1, .5)); return np.where((m > s.limit) & (s.limit > -99) | (r.random(len(m)) < rate[s.cam]) & ~s.rej, np.nan, m)
def plant(s, D, a, b):
    """A fade added to the star's own rows: what falls past its plate's limit becomes missing."""
    i = (s.year >= a) & (s.year <= b); m = s.mag + D * i; return np.where(i & (m > s.limit) & (s.limit > -99), np.nan, m)
