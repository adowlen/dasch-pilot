"""Stage 2 of the red giant survey (plan.md version 2): nights, fade search, made-up pulsators, planted fades, testability.
Written and tested before any survey star or check star was downloaded. Choices the plan left open are marked CHOICE."""
import ctypes, os, subprocess, sys, tempfile
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); YR = 365.25; MIND, MAXD = 180., 25 * YR
def _lib():
    so = os.path.join(tempfile.gettempdir(), f'fade_{os.path.getmtime(H + "/fade.c"):.0f}.so')
    if not os.path.exists(so): subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-o', so + str(os.getpid()), H + '/fade.c', '-lm']); os.replace(so + str(os.getpid()), so)
    L = ctypes.CDLL(so); D = np.ctypeslib.ndpointer(np.float64); U = np.ctypeslib.ndpointer(np.uint64); B = np.ctypeslib.ndpointer(np.int8); L.fade.argtypes = [ctypes.c_int, D, D, U, B, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_int, D]; J = np.ctypeslib.ndpointer(np.int32); L.shifts.argtypes = [ctypes.c_int, D, D, J, ctypes.c_int, ctypes.c_double, D, J]; L.shifts.restype = None; return L
L = _lib()
def zero(t, w=200, passes=5):
    """t: plates with jd, night, series, mag. Cameras with under 20 plates are left out. Zero points come from overlaps (README, 'Camera zero points, corrected again'):
    the camera with the most plates is the reference; the others, most plates first (ties alphabetical), are shifted by the median of plate minus the median of its neighbors
    (other cameras, within 200 days, at least 5; at least 20 such plates), using magnitudes as they stand, in 5 passes. Plain version; analyze.py uses the same rule in fade.c."""
    t = t[t.series.map(t.series.value_counts()) >= 20].sort_values('jd', kind='stable')
    if not len(t): return t
    j, m, s = t.jd.values, t.mag.values.astype(float), t.series.values.astype(str); a, b = np.searchsorted(j, j - w), np.searchsorted(j, j + w, 'right'); n = pd.Series(s).value_counts()
    for _ in range(passes):
        for c in sorted(n.index, key=lambda c: (-n[c], c))[1:]:
            q = []
            for i in np.flatnonzero(s == c):
                v = m[a[i]:b[i]][s[a[i]:b[i]] != c]
                if len(v) >= 5: q.append(m[i] - np.median(v))
            if len(q) >= 20: m = np.where(s == c, m - np.median(q), m)
    return t.assign(mag=m)
def second_camera(mag, cam, base, depth):
    """Plates inside a fade, without those of the most-used camera: their median must be fainter than normal by at least half the depth. If cameras tie for most used, it must hold with each left out in turn."""
    c, k = np.unique(cam, return_counts=True); return all((cam != x).any() and np.median(mag[cam != x]) - base >= .5 * depth for x in c[k == k.max()])
def nights(t):
    """CHOICE: a night's value is the median of its plates; it carries every camera used that night."""
    code = {s: np.uint64(1) << np.uint64(i % 64) for i, s in enumerate(sorted(t.series.unique()))}; g = t.assign(b=t.series.map(code)).sort_values('jd').groupby('night')
    return g.jd.mean().values, g.mag.median().values.astype(float), g.b.agg(lambda v: np.bitwise_or.reduce(v.values.astype(np.uint64))).values.astype(np.uint64)
def search(jd, m, ser, mindepth=.5, many=False, mind=MIND, agree=None, most=40):
    """Deepest fade, or with many=True up to 40 that don't overlap. Each: start, end, depth, nights, base, scatter, brightest-quarter depth.
    agree(fade) is the second-camera rule: a fade that fails is discarded, its nights are set aside, and the search goes on elsewhere."""
    mask = np.zeros(len(jd), np.int8); o = np.zeros(8); r = []; jd, m, ser = np.ascontiguousarray(jd, float), np.ascontiguousarray(m, float), np.ascontiguousarray(ser, np.uint64)
    for _ in range(100):
        if len(r) >= (most if many else 1) or not L.fade(len(jd), jd, m, ser, mask, mindepth, mind, MAXD, 0, o): break
        i, j = int(o[0]), int(o[1]); e = dict(i=i, j=j, start=2000 + (jd[i] - 2451545) / YR, end=2000 + (jd[j] - 2451545) / YR, depth=o[2], nights=int(o[3]), base=o[4], scatter=o[5], quarter=o[6]); mask[i:j + 1] = 1
        if agree is None or agree(e): r.append(e)
    return r
def periodic(ev):
    """three or more faint spells, every gap between neighbors equal within 10% (largest minus smallest gap, over the mean gap)"""
    g = np.diff(np.sort([(e['start'] + e['end']) / 2 for e in ev])); return bool(len(g) >= 2 and g.max() - g.min() <= .1 * g.mean())
def _phase(jd, P, coh, r):
    """phase of a cycle whose period wanders: a random walk of one radian every coh cycles"""
    g = np.arange(jd.min() - P, jd.max() + P, P / 4); w = np.cumsum(r.normal(0, np.sqrt(.25 / coh), len(g))); return 2 * np.pi * (jd / P + r.random()) + np.interp(jd, g, w)
def _amp(jd, tau, r):
    g = np.arange(jd.min() - tau, jd.max() + tau, tau); return np.interp(jd, g, np.exp(r.normal(0, .35, len(g))))
def pulsator(kind, jd, rmsG, r):
    """Blue magnitudes, median zero, no fades. CHOICE: blue scatter is 2 times the Gaia G scatter, itself spread by 25%; the type sets the shape and periods, the star's own scatter sets the size."""
    s = 2 * rmsG * np.exp(r.normal(0, .25))
    if kind == 'quiet': y = np.sin(_phase(jd, r.uniform(20, 80), 3, r)); s = min(s, .08)
    elif kind == 'semiregular': y = sum(a * _amp(jd, 8 * P, r) * np.sin(_phase(jd, P, r.uniform(3, 12), r)) for a, P in zip((1, .7, .4), np.exp(r.uniform(np.log(30), np.log(250), 3))))
    elif kind == 'long secondary':
        P = np.exp(r.uniform(np.log(250), np.log(1800))); f = (_phase(jd, P, 15, r) / (2 * np.pi)) % 1; w = r.uniform(.3, .5); dip = np.where(f < w, np.sin(np.pi * f / w), 0) * _amp(jd, 3 * P, r)
        y = dip / max(dip.std(), 1e-6) * r.uniform(.6, .9) + .5 * np.sin(_phase(jd, P / r.uniform(6, 11), 5, r))
    else: P = r.uniform(150, 500); f = _phase(jd, P, 60, r); y = (np.sin(f) + .2 * np.sin(2 * f)) * _amp(jd, P, r) ** .3
    y = y - np.median(y); return y / max(y.std(), 1e-6) * s
KINDS = ['quiet', 'semiregular', 'long secondary', 'mira']
def remake(t, y, base, r):
    """Put a made-up curve on a real star's plates: its dates, errors and plate limits. Points fainter than the limit are lost. CHOICE: error floor 0.1 mag; one shared error per night-camera pair is not modeled."""
    m = base + y + r.normal(0, np.clip(t.mag_rms.fillna(.15).values, .1, .5)); return t.assign(mag=m)[~(m > t.limit.values)]
def testable(t, a, b):
    """plan's count, magnitudes never looked at: >=5 nights on >=2 cameras between years a and b, >=5 nights on each side. Uses only cameras kept by zero()."""
    t = t[t.series.map(t.series.value_counts()) >= 20]; i = t.year.between(a, b); return bool(t[i].night.nunique() >= 5 and t[i].series.nunique() >= 2 and t[t.year < a].night.nunique() >= 5 and t[t.year > b].night.nunique() >= 5)
def run(t, sign=1, **k):
    z = zero(t)
    if len(z) < 20: return []
    jd, m, b = nights(z); u = np.unique(z.night.values)
    def agree(e): i = z.night.between(u[e['i']], u[e['j']]).values; return second_camera(sign * z.mag.values[i], z.series.values[i], e['base'], e['depth'])
    return search(jd, sign * m, b, agree=agree, **k)
