"""Version 4 of the fade search (version4 design.md): a night on which the star was missed counts as 'at least this faint' only if similar stars beside it on the same plate were seen.
Everything not named here is version 3 (fade3.py) or version 2 (fade.py), both unchanged. The level G of the chance rule has no default: whoever calls find() must name it."""
import ctypes, json, os
import numpy as np
import conf, fade, fade3, neighbors4 as N
YR, MIND, MAXD = fade.YR, fade.MIND, fade.MAXD
MARGIN, TWO, MINDEPTH = fade3.MARGIN, fade3.TWO, fade3.MINDEPTH
NEED, MOST = 3, .8      # neighbors that must have been expected on a plate; share of them that must have been seen (design, item 3)
usable, given = fade3.usable, fade3.given
def _lib():
    L = conf.lib('fade4.c'); p = lambda t: np.ctypeslib.ndpointer(t, flags='C'); D, U, B, J = p(np.float64), p(np.uint64), p(np.int8), p(np.int32); d, i = ctypes.c_double, ctypes.c_int
    L.fade4.argtypes = [i, D, D, U, B, B, d, d, d, d, i, i, i, J, J, J, D, D, J, J, D, D]; L.quiet.argtypes = [i, J, J, D, D, i, i, i, D]; L.quiet.restype = None; return L
L = _lib()
class Model:
    """expected missing rate of a normal star (item 4): by margin (plate limit minus the star's normal level) and whether every expected neighbor was seen, times a factor for the camera; never under the floor, never over 0.9"""
    def __init__(s, j): s.edges, s.all, s.some, s.cam, s.floor = np.array(j['margin_edges'], float), np.array(j['all_seen'], float), np.array(j['not_all_seen'], float), j['camera_factor'], j['floor']
    def bin(s, margin): return np.clip(np.searchsorted(s.edges, margin, 'right') - 1, 0, len(s.edges) - 1)
    def __call__(s, margin, full, factor): k = s.bin(margin); return np.clip(np.where(full, s.all[k], s.some[k]) * factor, s.floor, .9)
_model = None
def use_model(j):
    """j: the model as read from its file. analyze4.py checks the file's hash before this."""
    global _model; _model = Model(j)
def model():
    if _model is None: raise RuntimeError('no miss model loaded')
    return _model
class Star(fade3.Star):
    """One star's usable rows, and what its neighbors say about each plate. recs: neighbor records (neighbors4.record). Without records no missing row counts."""
    def __init__(s, t, recs=None):
        super().__init__(t); n = len(s.t); s.pid = N.pid(s.t.series.values, s.t.plate.values) if n else np.zeros(0, np.int64); s.ne, s.ng = N.votes(s.pid, recs or [])
        s.vet = (s.ne >= NEED) & (s.ng >= MOST * s.ne - 1e-9); s.full = s.ng == s.ne; s.yr = np.floor(s.year).astype(np.int32)
    def level(s, m, keep=None):
        z = super().level(m, keep)
        if z is None: return None
        det, miss, *rest = z; return (det, miss & s.vet, *rest)
    def factor(s): return np.array([model().cam.get(c, 1.) for c in s.name])
    def tally(s, z):
        """camera-nights on which a vetted, deep enough plate exists: row numbers sorted by night, their night, camera, year, missed or not, and the chance that a normal star is missed (its weakest plate's, item 5)"""
        det, miss, x, lim, normal, deep, _, _ = z; q = np.flatnonzero((det | miss) & deep & s.vet)
        if not len(q): return (np.zeros(0, np.int64), np.zeros(0, np.int32), np.zeros(0, np.int32), np.zeros(0), np.zeros(0))
        f = s.factor()[s.cam[q]]
        key = s.nid.astype(np.int64) * s.nc + s.cam; u, k = np.unique(key[q], return_inverse=True); e = np.zeros(len(u)); np.maximum.at(e, k, model()(lim[q] - normal, s.full[q], f)); yr = np.zeros(len(u), np.int32); yr[k] = s.yr[q]
        return u // s.nc, (u % s.nc).astype(np.int32), yr, (~np.isin(u, key[det])).astype(float), e
    def nights(s, m, keep=None):
        z = s.level(m, keep)
        if z is None: return None
        det, miss, x, lim, normal, deep, _, _ = z
        i = np.flatnonzero(det | miss); u, k = np.unique(s.night[i], return_inverse=True); n = len(u); D = det[i]; seen = np.bincount(k, D, n) > 0; use = D | ~seen[k]; v = np.where(D, x[i], lim[i])
        iu, ku, vu = i[use], k[use], v[use]; o = np.lexsort((vu, ku)); iu, vu = iu[o], vu[o]; c = np.bincount(ku, minlength=n); a = np.r_[0, np.cumsum(c)][:-1]
        nid, cam, yr, K, E = s.tally(z); op = np.searchsorted(s.u[nid], np.r_[u, u[-1] + 1]).astype(np.int32)
        # pv: each plate's magnitude; for a missing plate its own limit, the faintest it could have shown (item 7)
        return dict(jd=np.add.reduceat(s.jd[iu], a) / c, m=.5 * (vu[a + (c - 1) // 2] + vu[a + c // 2]), ser=np.bitwise_or.reduceat(s.bit[iu], a), miss=(~seen).astype(np.int8), op=op, tcam=cam, tyear=yr, tmiss=K, tq=E, ps=np.r_[a, len(iu)].astype(np.int32), pc=s.cam[iu].astype(np.int32), pv=np.ascontiguousarray(vu, float), normal=normal)
    def find(s, z, g, mind=MIND, mindepth=MINDEPTH, most=40):
        """up to 40 runs that don't overlap, deepest first. g: the level a run that needs its missing nights must reach. level and expected are None where the run doesn't need them (item 7): there they mean nothing."""
        if z is None: return []
        mask = np.zeros(len(z['jd']), np.int8); o = np.zeros(12); r = []; m = np.ascontiguousarray(z['m'], float); jd = z['jd']
        while len(r) < most and L.fade4(len(jd), jd, m, z['ser'], z['miss'], mask, mindepth, mind, MAXD, float(g), TWO, s.nc, len(z['tcam']), z['op'], z['tcam'], z['tyear'], z['tmiss'], z['tq'], z['ps'], z['pc'], z['pv'], o):
            i, j, need = int(o[0]), int(o[1]), int(o[10]); mask[i:j + 1] = 1
            r.append(dict(i=i, j=j, start=2000 + (jd[i] - 2451545) / YR, end=2000 + (jd[j] - 2451545) / YR, depth=o[2], nights=int(o[3]), base=o[4], scatter=o[5], quarter=o[6], missing_nights=int(z['miss'][i:j + 1].sum()), needs_missing=need, level=float(o[7]) if need else None, missed=int(round(o[8])) if need else None, expected=float(o[9]) if need else None))
        return r
    def rowrate(s):
        """for made-up curves: the chance that each row is missed though the star is bright enough: a normal star's rate plus this star's quiet rate; 2%, as in version 3, where the neighbors don't vouch for the plate"""
        z = s.level(s.mag); r = np.full(len(s.mag), .02)
        if z is None: return r
        nid, cam, yr, k, e = s.tally(z); o = np.zeros(max(s.nc, 1)); len(nid) and L.quiet(len(nid), cam, yr, k, e, s.nc, 0, 0, o); return np.where(s.vet, np.minimum(model()(z[3] - z[4], s.full, s.factor()[s.cam]) + o[s.cam], .95), r)
def counted(s, m):
    """which rows still count once magnitudes have been changed: as in fade3.usable(), a plate is missing only if none of its rows shows the star, and then it counts once"""
    lost = np.isnan(m); keep = ~lost; q = np.flatnonzero(lost & ~s.rej); q = q[~np.isin(s.pid[q], s.pid[~lost])]; keep[q[np.unique(s.pid[q], return_index=True)[1]]] = True; return keep
def remake(s, y, base, rate, r):
    """Version 3's made-up magnitudes on every usable plate, with a miss rate for each row: fainter than the limit, or missed by chance, means missing"""
    m = base + y + r.normal(0, np.clip(s.t.mag_rms.fillna(.15).values.astype(float), .1, .5)); return np.where((m > s.limit) & (s.limit > -99) | (r.random(len(m)) < rate) & ~s.rej, np.nan, m)
def plant(s, D, windows):
    """Fades of D mag added to the star's own rows in the given years. A point pushed past its plate's limit is lost. Returns the magnitudes, and which rows still count."""
    i = np.zeros(len(s.mag), bool)
    for a, b in windows: i |= (s.year >= a) & (s.year <= b)
    m = s.mag + D * i; m = np.where(i & (m > s.limit) & (s.limit > -99), np.nan, m)
    return m, counted(s, m)
