"""Step 2 (SEALED: says how the fades are made). make(seed, sizes) returns key, tables, and the plates changed in trap stars' neighbors. Used with practice seeds for the odds in plan.md, then once with a secret seed for the real set.
Built on the earlier build/make.py. Changed: base tables follow the survey's row rules; depths 0.7 to 3 mag and lengths 0.5 to 15 years (design item 9); traps for blind plates, wrong dates, plate edges and catalog positions added; neighbors listed by design item 1."""
import pickle, json, sys, numpy as np, pandas as pd
sys.path.insert(0, 'WORK/giants/scripts'); sys.path.insert(0, 'WORK/giants/v4test/sealed/final')
from base import star
O = 'WORK/giants/v4test/sealed/work2/'
_p0 = pickle.load(open(O + 'base.pkl', 'rb')); BASE, NEAR = _p0['T'], _p0['N']; ST = pd.read_csv(O + 'stars.csv'); LC = pd.read_csv(O + 'loss_curve.csv'); PLACED = ST.offset_arcsec <= 5
_x = LC.margin.values; _p = np.maximum.accumulate(LC.seen.values); _s = LC.noise.values.copy(); _s[_x < .1] = _s[_x > .1][0]; _b = np.where(_x < .1, LC.bias[LC.margin > .1].iloc[0], LC.bias)
P = lambda x: np.where(x <= 0, 0., np.interp(x, _x, _p)); NOISE = lambda x: np.interp(x, _x, _s); BIAS = lambda x: np.interp(x, _x, _b)
_MG = [.12, .37, .62, .87, 1.25, 1.75, 2.5]; _RMS = [.227, .2, .182, .172, .147, .127, .127]; _OFF = [5.1, 3.96, 3.36, 3.06, 2.55, 1.99, 1.84]      # medians by margin, ordinary stars
DEC = 6
BLANK = ['mag', 'mag_rms', 'exposure', 'a2flags', 'bflags', 'b2flags', 'offset_arcsec']
def good(): return ST[PLACED & (ST.normal <= 13.3) & (ST.normal >= 10) & (ST.nights_ok >= 350) & (ST.cams >= 3) & (ST.missrate <= .06) & (ST.scatter <= .2) & (ST.slow <= .45) & ~(ST.near < 25)]
def dim(t, D, r, only=None, extra=None, dust=True):
    """Dims a real star by D (blue mag, one value a row). Dust: a plate of color term C sees D*(1+0.24C), i.e. A_V = A_B/1.32. Past its own plate's limit a point becomes a non-detection; near it, it survives with probability P(margin after)/P(margin before), measured on 1,413 ordinary stars; and it gets the extra noise and bias such faint images have."""
    S = star(t); z = S.level(S.mag); sh = dict(zip(S.name, z[6])); ref = z[4] + t.series.astype(str).map(sh).fillna(0).values      # ordinary brightness on this camera
    k = np.clip(1 + .24 * t.color_term.fillna(0).values, .4, 1.2) if dust else 1.; d = D * k * (1 if only is None else only); has = t.mag.notna().values; x = t.limit.values - ref; x = np.where(np.isfinite(x), x, 9.); y = x - d; on = np.abs(d) > .005
    keep = r.random(len(t)) < np.minimum(1, P(y) / np.maximum(P(x), .02)); m = t.mag.values + d + BIAS(y) * (y < 1) - BIAS(x) * (x < 1) + r.normal(size=len(t)) * np.sqrt(np.clip(NOISE(y) ** 2 - NOISE(x) ** 2, 0, None))
    was = has & (t.mag.values > t.limit.values); on = on & ~was      # rejected detections past the listed limit occur in real tables (0.3% of rows) and stay as they are
    gone = has & on & (~keep | (m > t.limit.values))
    if extra is not None: gone |= has & extra
    o = t.copy(); o['mag'] = np.where(on & has, np.round(m, 3), t.mag.values); v = on & has      # faint images have larger errors and offsets: scaled by the medians of ordinary stars at the new and old margins
    for col, f, n in (('mag_rms', _RMS, None), ('offset_arcsec', _OFF, 2)):
        w = t[col].values * np.maximum(1, np.interp(y, _MG, f) / np.interp(x, _MG, f)); w = np.minimum(w, np.where(t.pass_std, 15., np.inf)) if n else w; dec = n or DEC; o[col] = np.where(v, np.round(w, dec), t[col].values)
    o.loc[gone, BLANK] = np.nan; o.loc[gone, 'aflags'] = 0; o.loc[gone, ['pass_std', 'ok']] = False; return o
# ---- shapes: u in years since the start, L the length, A the depth
def rcb(u, L, A, r):
    f, h = r.uniform(.05, .17), r.uniform(0, .45) * L; tau = max((L - f - h) / np.log(max(A, 1.05) / .3), .08); return np.where(u < 0, 0, np.where(u < f, A * u / f, np.where(u < f + h, A, A * np.exp(-np.clip(u - f - h, 0, None) / tau))))
def flat(u, L, A, r): g = r.uniform(.08, .22) * L; e = r.uniform(.08, .22) * L; return np.clip(np.minimum(u / g, (L - u) / e), 0, 1) * A
def vee(u, L, A, r): c = r.uniform(.3, .7) * L; return np.clip(np.where(u < c, u / c, (L - u) / (L - c)), 0, 1) * A
def ragged(u, L, A, r):
    b = r.uniform(.45, .7) * A; y = np.clip(np.minimum(u / .12, (L - u) / (.2 * L)), 0, 1) * b
    for _ in range(r.integers(3, 9)): a = r.uniform(0, .85) * L; y = np.maximum(y, rcb(u - a, r.uniform(.3, 1.), r.uniform(.7, 1.) * A, r) * np.clip((L - u) / (.2 * L), 0, 1))
    for _ in range(r.integers(0, 3)): a, w = r.uniform(.15, .8) * L, r.uniform(.1, .3); y = y * (1 - r.uniform(.4, .9) * np.exp(-.5 * ((u - a) / w) ** 2))      # partial recoveries
    return y
SHAPE = dict(rcb=rcb, flat=flat, vee=vee, ragged=ragged)
DEPTH, LENGTH = (.7, 3.), (.5, 15.)      # design item 9: peak dimming in blue mag, and years
def fades(r, strong, rep=False):
    """one star's list of (length, depth); starts are laid out at random. rep: a star that fades again and again (4 to 8 times), like the R CrB stars that broke version 3"""
    u = lambda a, b: float(np.exp(r.uniform(np.log(a), np.log(b))))
    if rep: k = r.choice(['rcb', 'ragged'], p=[.75, .25]); return k, [(r.uniform(1., 4.5) if k == 'rcb' else r.uniform(2, 6), r.uniform(1.5, 3)) for _ in range(r.integers(4, 9))]
    if strong: k = r.choice(['flat', 'vee', 'ragged']); n = r.integers(1, 3); return k, [(u(3, 15), r.uniform(1.5, 3)) for _ in range(n)]
    k = r.choice(['rcb', 'flat', 'vee', 'ragged'], p=[.42, .2, .16, .22]); n = r.choice([1, 2, 3], p=[.45, .3, .25])
    L = dict(rcb=lambda: u(.5, 4), flat=lambda: u(.5, 15), vee=lambda: u(1, 15), ragged=lambda: u(1.5, 15))[k]; same = (L(), r.uniform(*DEPTH))
    return k, [same if k == 'flat' else (L(), r.uniform(*DEPTH)) for _ in range(n)]
def windows(year, D, lev):
    """dates between which D stays above lev; gaps under 0.15 yr are bridged"""
    i = np.flatnonzero(D >= lev); return [] if not len(i) else [(year[a[0]], year[a[-1]]) for a in np.split(i, np.flatnonzero(np.diff(year[i]) > .15) + 1)]
def informative(t, need=1.):
    """nights and cameras that could tell: ordinary detections, or misses on plates reaching `need` mag past the star. Counts only."""
    S = star(t); z = S.level(S.mag)
    if z is None: return None
    det, miss, x, lim, normal, deep, sh, g = z; q = det | (~np.isfinite(S.mag) & ~S.rej & (np.bincount(S.cam[det], minlength=S.nc) >= 20)[S.cam] & (lim >= normal + need)); return pd.DataFrame(dict(year=S.year[q], night=S.night[q], cam=S.cam[q]))
def testable(I, a, b, D):
    """at least 10 informative nights inside on 2 cameras with 3 nights each, and 8 nights within 6 years on each side while the star is within 0.25 mag of normal"""
    i = I[(I.year >= a) & (I.year <= b)]; c = i.groupby('cam').night.nunique(); ok = I[D(I.year.values) < .25]; return i.night.nunique() >= 10 and (c >= 3).sum() >= 2 and ok[(ok.year < a) & (ok.year > a - 6)].night.nunique() >= 8 and ok[(ok.year > b) & (ok.year < b + 6)].night.nunique() >= 8
def target(F, r):
    i = r.choice([i for i, f in enumerate(F) if f['testable']]); return [dict(f, target=bool(j == i)) for j, f in enumerate(F)]
def even(F):
    """three or more fades at nearly equal spacing: the published rule would set such a star aside as periodic, so it can't be used"""
    from itertools import combinations
    for G in (F, [f for f in F if f['testable']]):
        for n in ([len(G)] if G is F else range(3, len(G) + 1)):
            for c in combinations(sorted((f['start'] + f['end']) / 2 for f in G), n):
                g = np.diff(c)
                if n >= 3 and np.abs(g - g.mean()).max() <= .2 * g.mean(): return True
    return False
GRID = np.arange(1885, 1992, .01)
def planted(t, r, strong, amp, rep=False):
    for _ in range(400):
        k, L = fades(r, strong, rep); y0, y1 = t.year[t.ok].min(), t.year[t.ok].max(); a = np.sort(r.uniform(y0, min(y1, 1990), len(L))); G = np.zeros(len(GRID)); ok = True; seeds = r.integers(1 << 31, size=len(L))
        if any(a[i] + L[i][0] + (.8 if rep else 1.5) > a[i + 1] for i in range(len(L) - 1)): continue
        for (l, A), s, q in zip(L, a, seeds): G = np.maximum(G, SHAPE[k](GRID - s, l, A, np.random.default_rng(q)))
        D = lambda y: np.interp(y, GRID, G); W = windows(GRID, G, .5)
        if (D(t.year[t.ok].values) > .3).mean() > (.55 if rep else .35) or not W: continue
        o = dim(t, D(t.year.values) + (amp(t.jd.values) if amp else 0), r); I = informative(o)
        if I is None: continue
        if rep:      # as often missing as the real stars version 3 lost: SU Tau 24% of deep plates, UX Ant 12%, V Hya 28%
            z = star(o); z = z.level(z.mag)
            if z is None or not .14 <= z[1].sum() / max((z[5] & (z[0] | z[1])).sum(), 1) <= .42: continue
        core = [w for w in windows(GRID, G, .7 if not strong else 1.2) if w[1] - w[0] >= (.5 if not strong else 2.3)]; T = [w for w in core if testable(I, *w, D) and np.median(D(I.year[(I.year >= w[0]) & (I.year <= w[1])].values)) >= (.85 if not strong else 1.3)]
        if not T: continue
        F = [dict(start=round(x, 2), end=round(y, 2), depth=round(float(G[(GRID >= x) & (GRID <= y)].max()), 2), testable=any(x <= c[0] and c[1] <= y for c in T)) for x, y in W]
        if not even(F): return o, dict(shape=k, fades=F)
    return None
def pulsation(kind, r):
    """dimming below maximum light, blue mag, as a function of jd; returns it and the blue standard deviation"""
    g = np.arange(2409000, 2449000, 5.); w = lambda P, coh: np.sin(2 * np.pi * g / P + np.cumsum(r.normal(0, np.sqrt(5 / coh) , len(g))) + r.uniform(0, 6.3))
    if kind == 'mira': y = r.uniform(1.4, 2.4) * w(r.uniform(200, 480), 6e3) + .2 * w(r.uniform(2e3, 6e3), 1e4)
    elif kind == 'long': y = r.uniform(.35, .8) * w(r.uniform(300, 1500), 2e4); y = y + .3 * y ** 2 * np.sign(y) + r.uniform(.1, .2) * w(r.uniform(40, 150), 1e3)
    else: y = r.uniform(.12, .22) * w(r.uniform(50, 180), 1.5e3) + r.uniform(.05, .12) * w(r.uniform(50, 180), 1.5e3) + .06 * w(r.uniform(400, 1200), 1e4)
    y = y - np.percentile(y, 1); return (lambda jd: np.interp(jd, g, y).clip(0)), float(y.std())
def stretch(ok, r, lo, hi, a0=1892, a1=1948, nights=10):
    """a stretch of dates with enough nights on two cameras, or None"""
    a = r.uniform(a0, a1); b = a + r.uniform(lo, hi); i = ok[ok.year.between(a, b)]; c = i.groupby('series').night.nunique(); g = lambda v: ok[v].night.nunique()
    return (a, b) if i.night.nunique() >= nights and (c >= 3).sum() >= 2 and g(ok.year.between(a - 6, a)) >= 8 and g(ok.year.between(b, b + 6)) >= 8 else None
def plates(t): return t.series.astype(str) + '/' + t.plate.astype(str)
def blank(t, bad):
    """a plate that shows nothing of this part of the sky: every row on it becomes a non-detection"""
    g = (plates(t).isin(bad) & t.mag.notna()).values; o = t.copy(); o.loc[g, BLANK] = np.nan; o.loc[g, 'aflags'] = 0; o.loc[g, ['pass_std', 'ok']] = False; return o
def misdate(t, bad): g = plates(t).isin(bad).values; o = t.copy(); o.loc[g, 'wrong_date'] = True; o.loc[g, 'ok'] = False; return o
def trap(kind, r, pool):
    """returns table, star, note, blue scatter or None, and what is done to the neighbors: (change, plates) or None"""
    for _ in range(6000):
        q = pool.iloc[r.integers(len(pool))]; t = BASE[q.ref_text]; ok = t[t.ok]; none = np.zeros(len(t))
        if kind == 'camera':
            a = r.uniform(1892, 1948); b = a + r.uniform(1, 6); c = r.choice(ok.series.unique()); i = ok[ok.year.between(a, b)]; u, v = i[i.series == c].night.nunique(), i[i.series != c].night.nunique()
            if u < 10 or v < 10 or (ok.series == c).mean() > .7: continue
            w = (t.year.between(a, b) & (t.series == c)).values
            if r.random() < .5: s = r.uniform(.8, 2.2); return dim(t, s * w, r, dust=False), q, f'{c} {a:.1f}-{b:.1f} fainter by {s:.2f}', None, None
            return dim(t, none, r, extra=w & (r.random(len(t)) < .92)), q, f'{c} {a:.1f}-{b:.1f} misses it', None, None
        if kind == 'step':
            a, s, down = r.uniform(1902, 1942), r.uniform(.8, 2.), r.random() < .5
            if min((ok.year < a).mean(), (ok.year > a).mean()) < .12: continue
            return dim(t, s * ((t.year > a) if down else (t.year < a)).values, r, dust=False), q, f"{'faint after' if down else 'faint before'} {a:.1f} by {s:.2f}", None, None
        if kind == 'edge':
            p = r.uniform(.12, .3); e = pd.Series(np.exp(r.normal(0, .8, 220)), index=range(220)); s = np.floor((t.year - 1885) * 2).astype(int).map(e).values; return dim(t, none, r, extra=r.random(len(t)) < np.clip(p * s / 1.3, 0, .6)), q, f'missed at random, mean {p:.2f}', None, None
        if kind == 'drift':      # fast mover whose catalog place is wrong in early years: the match is lost more and more often going back
            y1, w = r.uniform(1905, 1935), r.uniform(8, 25)
            if (ok.year < y1).mean() < .1: continue
            return dim(t, none, r, extra=r.random(len(t)) < np.clip((y1 - t.year.values) / w, 0, .9)), q, f'match lost before {y1:.1f} over {w:.0f} years', None, None
        if kind in ('blind', 'wrongdate'):
            z = stretch(ok, r, 1, 6)
            if z is None: continue
            p = plates(t)[t.year.between(*z)].unique(); w = t.year.between(*z).values
            if kind == 'blind': return None, q, f'most plates of {z[0]:.1f}-{z[1]:.1f} blind here, not on the list of blind plates', None, ('blind', z, float(r.uniform(.8, 1)))
            s = r.uniform(1, 2.5); return misdate(dim(t, s * w, r, dust=False), set(p)), q, f'faint by {s:.2f} on plates of {z[0]:.1f}-{z[1]:.1f}, all flagged as wrongly dated', None, ('wrongdate', z, 1.)
        f, sd = pulsation(kind, r); return dim(t, f(t.jd.values), r), q, f'{kind} {sd:.2f}', sd, None
    raise RuntimeError(kind)
def make(seed, n_few, n_rep, n_puls, n_clean, n_trap):
    """key (one row a star), tables, and neighbor tables: {star: [(neighbor, table or None if unaltered), ...]}"""
    r = np.random.default_rng(seed); used, tried = set(), set(); K, T, H = [], {}, {}; G = good(); free = lambda p: p[~p.ref_text.isin(used | tried)]; calm = lambda: float(np.clip(np.exp(r.normal(np.log(.012), .5)), .003, .05))
    def add(q, t, **k): used.add(q.ref_text); T[q.ref_text] = t; K.append(dict(ref_text=q.ref_text, **k))
    W = (ST.nights_ok >= 200) & (ST.normal <= 13.8)
    real = dict(blend=ST[PLACED & W & (ST.near < 35) & (ST.near_mag.abs() < 1.2)], edge_real=ST[PLACED & W & (ST.missrate > .1) & ~(ST.near < 35)], position_real=ST[~PLACED & W & (ST.offset_arcsec >= 7)])
    for k, p in real.items():
        assert len(free(p)) >= n_trap[k]
        for q in free(p).sample(n_trap[k], random_state=int(r.integers(1 << 31))).itertuples(): add(q, BASE[q.ref_text], kind='trap', group=k, note='real star, unaltered', amp=calm())
    for k in [k for k in n_trap if k not in real]:
        for _ in range(n_trap[k]):
            t, q, note, sd, h = trap(k, r, free(G)); add(q, t, kind='trap', group=k, note=note, amp=sd / 1.6 * r.uniform(.9, 1.1) if sd else calm())
            if h: H[q.ref_text] = h
    for name, strong, n in (('few', False, n_few), ('repeat', False, n_rep), ('pulsating', True, n_puls)):
        while n:
            q = free(G).iloc[r.integers(len(free(G)))]; f, sd = pulsation('semi', r) if strong else (None, None)
            if strong and not .09 < sd / 1.6 < .142: continue
            x = planted(BASE[q.ref_text], r, strong, f, name == 'repeat')
            if x is None: tried.add(q.ref_text); continue
            add(q, x[0], kind='planted', group=name, note=x[1]['shape'], fades=json.dumps(target(x[1]['fades'], r)), amp=sd / 1.6 if strong else calm()); n -= 1
    C = ST[PLACED & (ST.normal <= 13.3) & (ST.normal >= 10) & (ST.nights_ok >= 300)]; C = C[~C.ref_text.isin(used)]      # stars that could not take a fade may still be clean stars
    for q in C.sample(n_clean, random_state=int(r.integers(1 << 31))).itertuples(): add(q, BASE[q.ref_text], kind='clean', group='clean', note='real star, unaltered', amp=calm())
    NB = {}
    for k in T:      # the ten best by design item 1 among finished stars; no star of the test serves as a neighbor
        L = [n for n in NEAR[k] if n not in T][:10]; NB[k] = [(n, None) for n in L]
        if k in H:
            how, z, share = H[k]; al = pd.concat([plates(BASE[n])[BASE[n].year.between(*z)] for n in [k] + L]).unique(); al = np.sort(al.astype(str)); bad = set(al[r.random(len(al)) < share]); ch = blank if how == 'blind' else misdate; NB[k] = [(n, ch(BASE[n], bad)) for n in L]
            if how == 'blind': T[k] = blank(BASE[k], bad)
    K = pd.DataFrame(K).merge(ST[['ref_text', 'src', 'field', 'ra_deg', 'dec_deg', 'stdmag', 'normal', 'missrate', 'nights_ok']], on='ref_text'); K['n_neighbors'] = [len(NB[k]) for k in K.ref_text]; return K, T, NB
