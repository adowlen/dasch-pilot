"""Version 4 of the fade search (v4/design.md): a night on which the star was missed counts as 'at least this faint' only if similar stars beside it on the same plate were seen.
Everything not named here is version 3 (fade3.py) or version 2 (fade.py), both unchanged."""
import ctypes, json, os, subprocess, tempfile
import numpy as np
import fade, fade3, neighbors4 as N
H = os.path.dirname(os.path.abspath(__file__)); YR, MIND, MAXD = fade.YR, fade.MIND, fade.MAXD; W = N.W
MARGIN, TWO, MINDEPTH = fade3.MARGIN, fade3.TWO, fade3.MINDEPTH
G, NEED, MOST = 10., 3, .8      # level of the chance rule; neighbors that must have been expected on a plate; share of them that must have been seen
usable, given, plant = fade3.usable, fade3.given, fade3.plant
MODEL = os.environ.get('MISSMODEL', W + '/v4/missmodel.json')      # how often a normal star is missed when its neighbors are seen, from stand-ins only
def _lib():
    so = os.path.join(tempfile.gettempdir(), f'fade4_{os.path.getmtime(H + "/fade4.c"):.0f}.so')
    if not os.path.exists(so): subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-o', so + str(os.getpid()), H + '/fade4.c', '-lm']); os.replace(so + str(os.getpid()), so)
    L = ctypes.CDLL(so); p = lambda t: np.ctypeslib.ndpointer(t, flags='C'); D, U, B, J = p(np.float64), p(np.uint64), p(np.int8), p(np.int32); d, i = ctypes.c_double, ctypes.c_int
    L.fade4.argtypes = [i, D, D, U, B, B, d, d, d, d, i, i, i, J, J, J, D, D, J, J, D, D]; L.quiet.argtypes = [i, J, J, D, D, i, i, i, D]; L.quiet.restype = None; return L
L = _lib()
class Model:
    """expected missing rate of a normal star: by margin (plate limit minus the star's normal level) and whether every expected neighbor was seen, times a factor for the camera; never under the floor"""
    def __init__(s, j): s.edges, s.all, s.some, s.cam, s.floor = np.array(j['margin_edges'], float), np.array(j['all_seen'], float), np.array(j['not_all_seen'], float), j['camera_factor'], j['floor']
    def __call__(s, margin, full, factor): k = np.clip(np.searchsorted(s.edges, margin, 'right') - 1, 0, len(s.all) - 1); return np.clip(np.where(full, s.all[k], s.some[k]) * factor, s.floor, .9)
_model = None
def model():
    global _model
    if _model is None: _model = Model(json.load(open(MODEL)))
    return _model
class Star(fade3.Star):
    """One star's usable rows, and what its neighbors say about each plate. recs: neighbor records (neighbors4.record). With recs=None no missing row counts."""
    def __init__(s, t, recs=None):
        super().__init__(t); n = len(s.t); s.ne, s.ng = N.votes(N.pid(s.t.series.values, s.t.plate.values), recs or []) if n else (np.zeros(0, int), np.zeros(0, int))
        s.vet = (s.ne >= NEED) & (s.ng >= MOST * s.ne - 1e-9); s.full = s.ng == s.ne; s.yr = np.floor(s.year).astype(np.int32); s.factor = np.array([model().cam.get(c, 1.) for c in s.name])[s.cam] if n else np.zeros(0)
    def level(s, m, keep=None):
        z = super().level(m, keep)
        if z is None: return None
        det, miss, *rest = z; return (det, miss & s.vet, *rest)
    def tally(s, z):
        """camera-nights on which a vetted, deep enough plate exists: row numbers sorted by night, their night, camera, year, missed or not, and the chance that a normal star is missed"""
        det, miss, x, lim, normal, deep, _, _ = z; q = np.flatnonzero((det | miss) & deep & s.vet)
        if not len(q): return (np.zeros(0, np.int64), np.zeros(0, np.int32), np.zeros(0, np.int32), np.zeros(0), np.zeros(0))
        key = s.nid.astype(np.int64) * s.nc + s.cam; u, k = np.unique(key[q], return_inverse=True); e = np.zeros(len(u)); np.maximum.at(e, k, model()(lim[q] - normal, s.full[q], s.factor[q])); yr = np.zeros(len(u), np.int32); yr[k] = s.yr[q]
        return u // s.nc, (u % s.nc).astype(np.int32), yr, (~np.isin(u, key[det])).astype(float), e
    def quiet(s, z, T=None):
        """the star's own missing rate for each camera on top of a normal star's (design.md, item 6), no stretch left out; the search leaves out the run it judges"""
        nid, cam, yr, k, e = T or s.tally(z); o = np.zeros(max(s.nc, 1))
        if len(nid): L.quiet(len(nid), cam, yr, k, e, s.nc, 0, 0, o)
        return o
    def nights(s, m, keep=None, missing=True):
        z = s.level(m, keep)
        if z is None: return None
        det, miss, x, lim, normal, deep, _, _ = z
        if not missing: miss = np.zeros(len(m), bool)
        i = np.flatnonzero(det | miss); u, k = np.unique(s.night[i], return_inverse=True); n = len(u); D = det[i]; seen = np.bincount(k, D, n) > 0; use = D | ~seen[k]; v = np.where(D, x[i], lim[i])
        iu, ku, vu, Du = i[use], k[use], v[use], D[use]; o = np.lexsort((vu, ku)); iu, vu, Du = iu[o], vu[o], Du[o]; c = np.bincount(ku, minlength=n); a = np.r_[0, np.cumsum(c)][:-1]
        nid, cam, yr, K, E = s.tally(z if missing else (det, miss, *z[2:])); op = np.searchsorted(s.u[nid], np.r_[u, u[-1] + 1]).astype(np.int32)
        return dict(jd=np.add.reduceat(s.jd[iu], a) / c, m=.5 * (vu[a + (c - 1) // 2] + vu[a + c // 2]), ser=np.bitwise_or.reduceat(s.bit[iu], a), miss=(~seen).astype(np.int8), op=op, tcam=cam, tyear=yr, tmiss=K, tq=E, ps=np.r_[a, len(iu)].astype(np.int32), pc=s.cam[iu].astype(np.int32), pv=np.where(Du, vu, np.inf), normal=normal)
    def find(s, z, sign=1, mind=MIND, mindepth=MINDEPTH, g=None, most=40):
        """up to 40 runs that don't overlap, deepest first"""
        if z is None: return []
        mask = np.zeros(len(z['jd']), np.int8); o = np.zeros(12); r = []; m = np.ascontiguousarray(sign * z['m'], float); pv = np.ascontiguousarray(np.where(np.isfinite(z['pv']), sign * z['pv'], np.inf)); jd = z['jd']
        while len(r) < most and L.fade4(len(jd), jd, m, z['ser'], z['miss'], mask, mindepth, mind, MAXD, G if g is None else g, TWO, s.nc, len(z['tcam']), z['op'], z['tcam'], z['tyear'], z['tmiss'], z['tq'], z['ps'], z['pc'], pv, o):
            i, j = int(o[0]), int(o[1]); mask[i:j + 1] = 1
            r.append(dict(i=i, j=j, start=2000 + (jd[i] - 2451545) / YR, end=2000 + (jd[j] - 2451545) / YR, depth=o[2], nights=int(o[3]), base=o[4], scatter=o[5], quarter=o[6], missing_nights=int(z['miss'][i:j + 1].sum()), level=o[7], missed=int(round(o[8])), expected=o[9], needs_missing=int(o[10])))
        return r
    def rowrate(s):
        """for made-up curves: the chance that each row is missed though the star is bright enough (normal star's rate plus this star's quiet rate); rows whose neighbors don't vouch for the plate get the 2% of version 3"""
        z = s.level(s.mag); r = np.full(len(s.mag), .02)
        if z is None: return r
        det, miss, x, lim, normal, deep, _, _ = z; q = s.quiet(z); return np.where(s.vet, np.minimum(model()(lim - normal, s.full, s.factor) + q[s.cam], .95), r)
def remake(s, y, base, rate, r):
    """Version 3's made-up magnitudes, with a missing rate for each row."""
    m = base + y + r.normal(0, np.clip(s.t.mag_rms.fillna(.15).values.astype(float), .1, .5)); return np.where((m > s.limit) & (s.limit > -99) | (r.random(len(m)) < rate) & ~s.rej, np.nan, m)
