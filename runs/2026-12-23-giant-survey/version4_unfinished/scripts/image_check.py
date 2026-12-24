"""Is a fade in a star's light curve really on the plates? Checks each event on the plate images themselves.

  python3 image_check.py --events events.csv --samples samples.csv --tables tables --out DIR [--codes events_key.csv] [--cap 1500] [--only E001,E002] [--offline]

events.csv: code, start, end (decimal years), depth (mag, positive = fainter); an `event` column is used as the id if present.
samples.csv: code, ra, dec.  tables/CODE.csv.gz: year, night, series, plate, mag, limit, ok (others ignored).
Optional table column `state` (1 = inside, 0 = outside, blank = don't use) replaces the dates; it is for tests on periodic stars.

Writes to DIR:  sheets/XX.png (blind contact sheets: give only this folder to a viewer)   key/key.csv (what every tile is; keep apart)
                results/verdicts.csv, plates.csv, controls.csv (these reveal the answer)    cut/, cat/ (cache)    requests.jsonl (log; the cap counts it)

FIXED RULES
 plates    ok rows only, one per night. Cameras (series) with at least 2 nights inside and 2 outside; up to 3 of them, those with most usable
           nights first, then the deepest. Up to 8 inside, spread evenly over the fade, each paired with the outside plate of the same camera
           closest in limiting magnitude (tie-break: closest in time). Plates too shallow to show the faded star are used only if nothing else is left.
           The star's magnitude on a plate is never used to pick it.
 brightness  darkness summed in an aperture, local sky removed; turned into a magnitude by a curve fitted on that plate alone to isolated DASCH
           catalog stars around it. DASCH's calibrated plate magnitudes are not used. At least 6 fit stars, scatter at most 0.4 mag, or the plate is
           dropped. A star too faint to measure gets the magnitude of the faintest measurable star; one brighter than every
           fit star is extended in a straight line, which makes it too faint. Either way the measured fade is a lower limit.
           If the 20 arcmin cutout holds under 10 possible controls, or under 2 about as bright as the star, a second cutout beside it is fetched for each plate.
 change    in each camera, median inside minus median outside (at least 2 plates each side). Overall = mean over cameras weighted by plates.
 controls  6 to 12 isolated neighbors nearest in catalog magnitude (1.5 brighter to 3 fainter), measured the same way, each left out of its own fit.
           Entries whose magnitude is off by more than 0.6 over all plates (no star there, or a bad catalog value) are dropped.
 "shows the fade" = overall change >= half the claimed depth, and the same in each of at least 2 cameras.
 REAL         the star shows the fade and no control does
 NOT REAL     the star does not show it, although it would have been seen: typical control change <= a quarter of the depth, and fit stars as bright
              as the star on at least half the outside plates
 CANNOT TELL  anything else: too few plates, cameras or controls; controls too noisy; a control shows the fade too; or the overall change is there but
              not in 2 cameras. Never count this as a rejection or a confirmation."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import argparse, base64, csv, gzip, io, json, random, subprocess, threading, time, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd
warnings.filterwarnings('ignore')
URL = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'; PX = 1.44   # arcsec per pixel of every cutout
NIN, NCAM, MINCAL, MAXRMS, MINCON, MAXCON, FAINTER, HEAD, RMIN = 8, 3, 6, .4, 6, 12, 3., 2.5, 14.
VIEW = 240.   # half width of a contact-sheet tile, arcsec

# ---------- network: 2 at once, every attempt logged, hard cap ----------
class CapReached(Exception): pass
class Api:
    def __init__(s, log, cap, offline=False):
        s.log, s.cap, s.offline = log, cap, offline; s.lock, s.gate, s.until = threading.Lock(), threading.Semaphore(2), 0.; s.n = sum(1 for _ in open(log)) if os.path.exists(log) else 0
    def post(s, ep, body, tries=5):
        if s.offline: return None
        for k in range(tries):
            with s.gate:
                time.sleep(max(0, s.until - time.time()))
                with s.lock:
                    if s.n >= s.cap: raise CapReached(s.n)
                    s.n += 1
                t0 = time.time(); r = subprocess.run(['curl', '-sS', '-m', '90', '-w', '\n%{http_code}', '-H', 'content-type: application/json', '-d', json.dumps(body), URL + ep], capture_output=True).stdout
                out, _, code = r.rpartition(b'\n'); code = code.decode()
                with s.lock:
                    with open(s.log, 'a') as f: f.write(json.dumps(dict(t=time.strftime('%FT%TZ', time.gmtime()), ep=ep, code=code, s=round(time.time() - t0, 2), bytes=len(out))) + '\n')
                    if code == '429': s.until = time.time() + 30
            if code == '200': return json.loads(out)
            if code in ('400', '404'): return None
            if code != '429': time.sleep(4 * (k + 1))
        return None

# ---------- which plates ----------
def pick(t, start, end, depth, NIN=NIN):
    t = t[t.ok.astype(str).str.lower().isin(('true', '1', '1.0')) & t.mag.notna()].copy(); y = t.year
    if 'state' in t: t = t[t.state.notna()]; t['inside'] = t.state == 1
    else: g = .25; t['inside'] = y.between(start, end); t = t[t.inside | (y < start - g) | (y > end + g)]
    if not t.inside.any() or t.inside.all(): return t.iloc[:0]
    need = t.mag[~t.inside].median() + max(depth + .3, HEAD); t['deep'] = t.limit >= need
    t = t.sort_values(['deep', 'limit'], ascending=False).drop_duplicates(['series', 'plate']).drop_duplicates(['series', 'night']); C = []
    for s, g in t.groupby('series'):
        a, b = int(g.inside.sum()), int((~g.inside).sum())
        if min(a, b) < 2: continue
        d = g[g.deep]; k = min(NIN // 2, int(d.inside.sum()), int((~d.inside).sum())); C.append((k >= 2, k, g.limit.median(), s))
    C = [c[-1] for c in sorted(C, reverse=True)[:min(NCAM, NIN // 2)]]; left = {s: min(int((t.series == s).__and__(t.inside).sum()), int((t.series == s).__and__(~t.inside).sum())) for s in C}; q = dict.fromkeys(C, 0)
    while sum(q.values()) < NIN and any(q[s] < left[s] for s in C):
        for s in C:
            if q[s] < left[s] and sum(q.values()) < NIN: q[s] += 1
    out = []
    for s in C:
        g = t[t.series == s]; I, O = g[g.inside], g[~g.inside].copy(); d = I[I.deep]; I = (d if len(d) >= q[s] else I.head(q[s])).sort_values('year'); I = I.iloc[np.unique(np.linspace(0, len(I) - 1, q[s]).round().astype(int))]; out.append(I)
        for r in I.itertuples():
            if not len(O): break
            j = ((O.limit - r.limit).abs() + .005 * (O.year - r.year).abs() + 2 * (~O.deep & r.deep)).idxmin(); out.append(O.loc[[j]]); O = O.drop(j)
    return pd.concat(out) if out else t.iloc[:0]

# ---------- one plate ----------
def readcut(f):
    h = [x for x in fits.open(io.BytesIO(gzip.open(f).read())) if x.data is not None][0]; return h.data.astype(float), WCS(h.header)
def moved(c, yr): return c.ra + c.pmra / 3.6e6 * (yr - 2000) / np.cos(np.radians(c.dec)), c.dec + c.pmdec / 3.6e6 * (yr - 2000)
class Plate:
    def __init__(s, f, yr, c, base):
        """c: catalog around the star (row 0 is the star itself). base: usual catalog magnitude of the star"""
        d, w = readcut(f); s.bad = (d <= 0) | ~np.isfinite(d); med = np.median(d[~s.bad]); d[s.bad] = med; s.raw = d
        bg = nd.zoom(nd.median_filter(d[::8, ::8], 31), 8, order=1)[:d.shape[0], :d.shape[1]]; bg = np.pad(bg, ((0, d.shape[0] - bg.shape[0]), (0, d.shape[1] - bg.shape[1])), mode='edge'); s.d = d - bg
        s.sig = 1.4826 * np.median(abs(s.d - np.median(s.d))); ra, de = moved(c, yr); s.p = np.array(w.all_world2pix(ra, de, 0)).T; s.align(c, base); s.width(c, base)
    def box(s, p, k):
        i, j = int(round(p[1])), int(round(p[0])); return (i, j) if k <= i < s.d.shape[0] - k and k <= j < s.d.shape[1] - k else None
    def align(s, c, base):
        """remove the plate's own small position error: shift, then a linear map, from isolated catalog stars"""
        s.off = 0.; s.scat = np.nan; u = np.flatnonzero(c.iso.values & (c.mag.values < base + FAINTER))
        for step, b in enumerate((14, 8, 8)):
            P, D = [], []
            for i in u:
                ij = s.box(s.p[i], b + 5)
                if ij is None: continue
                q = nd.gaussian_filter(s.d[ij[0] - b - 4:ij[0] + b + 5, ij[1] - b - 4:ij[1] + b + 5], 1.5)[4:-4, 4:-4]
                if q.max() < 5 * s.sig: continue
                L, _ = nd.label(q > .5 * q.max()); k = L == L[np.unravel_index(q.argmax(), q.shape)]; yy, xx = np.where(k); v = q[k]; P.append(s.p[i]); D.append(((xx * v).sum() / v.sum() + ij[1] - b - s.p[i][0], (yy * v).sum() / v.sum() + ij[0] - b - s.p[i][1]))
            if len(D) < 3: return
            P, D = np.array(P), np.array(D); m = np.median(D, 0); r = np.hypot(*(D - m).T); s.scat = 1.4826 * np.median(r) * PX
            if step == 2 and len(D) >= 15:
                k = r < 3 * np.median(r) + .5; A = np.c_[np.ones(len(P)), (P - 417) / 400]; X = np.linalg.lstsq(A[k], D[k], rcond=None)[0]; s.p = s.p + np.c_[np.ones(len(s.p)), (s.p - 417) / 400] @ X
            else: s.p = s.p + m; s.off = s.off + m
    def width(s, c, base):
        w = []; k = 24
        for i in np.flatnonzero(c.iso.values & (c.mag.values > base - 1.5) & (c.mag.values < base + 2.5)):
            ij = s.box(s.p[i], k)
            if ij is None: continue
            z = nd.gaussian_filter(s.d[ij[0] - k:ij[0] + k + 1, ij[1] - k:ij[1] + k + 1], 1); pk = z[k - 2:k + 3, k - 2:k + 3].mean()
            if pk < 4 * s.sig: continue
            L, _ = nd.label(z > pk / 2)
            if L[k, k]: w.append(2 * np.sqrt((L == L[k, k]).sum() / np.pi) * PX)
        s.fw = float(np.median(w)) if w else np.nan
    def flux(s, p, r):
        """darkness above the local sky inside radius r (pixels); NaN too near the edge or on missing pixels"""
        R = int(np.ceil(4 * r)) + 1; ij = s.box(p, R)
        if ij is None: return np.nan
        i, j = ij; sl = (slice(i - R, i + R + 1), slice(j - R, j + R + 1)); yy, xx = np.mgrid[i - R:i + R + 1, j - R:j + R + 1]; q = np.hypot(yy - p[1], xx - p[0]); a = q <= r; k = (q > 2.2 * r) & (q <= 4 * r) & ~s.bad[sl]
        if s.bad[sl][a].any() or k.sum() < 50: return np.nan
        v = s.raw[sl]; z = v[k]; m = np.median(z); z = z[abs(z - m) < 2.5 * 1.4826 * np.median(abs(z - m)) + 1e-9]; return float((v[a] - np.median(z)).sum())
    def measure(s, c, base, depth, rng, other=None):
        """fitted magnitude of the star (row 0) and every control. Controls are left out of their own fit."""
        if other is not None and not np.isfinite(other.scat): other = None
        fw = s.fw if np.isfinite(s.fw) or other is None else other.fw; out = dict(fwhm=fw, position_scatter=s.scat, ncal=0, rms=np.nan)
        if not np.isfinite(fw) or not np.isfinite(s.scat): return out, {}
        r = max(RMIN, .75 * fw) / PX; F = np.array([s.flux(p, r) for p in s.p])   # the same aperture on both cutouts of a plate
        if other is not None: F = np.where(np.isfinite(F), F, [other.flux(p, r) for p in other.p])
        far = s.p[c.mag.values < 16.5]; B = []
        for _ in range(400):
            p = rng.uniform(4 * r + 2, len(s.d) - 4 * r - 3, 2)
            if np.hypot(*(far - p).T).min() > 2 * r: B.append(s.flux(p, r))
            if len(B) >= 60: break
        B = np.array(B, float); B = B[np.isfinite(B)]; B = np.median(B) - B if len(B) else B; n = 1.4826 * np.median(B[B >= 0]) if len(B) >= 10 else s.sig * np.sqrt(np.pi) * r * 2; floor = 4 * n; m = c.mag.values
        cal = c.iso.values & (np.arange(len(c)) > 0) & (m > base - 2.5) & (m < base + max(depth + 1.5, FAINTER)) & np.isfinite(F); cal &= np.where(np.isfinite(F), F, 0) > floor; out.update(ncal=int(cal.sum()), noise=n)
        if cal.sum() < MINCAL: return out, {}
        x = np.log10(np.where(F > floor, F, floor)); M = {}
        def fit(k):
            """log darkness as a smooth falling curve of catalog magnitude, thrown-out stars excluded; returned as a table to invert"""
            X, Y = m[k], x[k]; deg = 2 if k.sum() >= 12 else 1; a, b = np.triu_indices(len(X), 1); u = abs(X[a] - X[b]) > .3
            if not u.any(): return None
            z = Y - np.median((Y[a] - Y[b])[u] / (X[a] - X[b])[u]) * X; z = z - np.median(z); g = abs(z) < max(3 * 1.4826 * np.median(abs(z)), .15)   # median slope first: some catalog entries have no star on any plate
            for _ in range(5):
                if g.sum() < 5: return None
                p = np.polyfit(X[g], Y[g], deg); z = Y - np.polyval(p, X); g = abs(z) < 3 * (1.4826 * np.median(abs(z[g])) + .01)
            if g.sum() < 5: return None
            lo, hi = X[g].min(), X[g].max(); G = np.linspace(lo, hi, 200)
            if (np.diff(np.polyval(p, G)) >= 0).any(): p = np.polyfit(X[g], Y[g], 1)
            v = np.polyval(p, G)
            if v[0] <= v[-1]: return None
            sl = np.clip(np.polyval(np.polyder(p), lo), -.4, -.08); E = np.arange(-1.5, 0, .05); G = np.r_[lo + E, G]; v = np.r_[v[0] + sl * E, v]; r_ = np.interp(-Y[g], -v, G) - X[g]   # past the brightest fit star: straight line, at most 1.5 mag
            return G, v, lo, 1.4826 * np.median(abs(r_))
        full = fit(cal); out['rms'] = full[3] if full else np.nan
        if not full or full[3] > MAXRMS: return out, {}
        for i in np.r_[0, np.flatnonzero(c.control.values)]:
            if not np.isfinite(F[i]): continue
            k = cal.copy(); k[i] = False
            if k.sum() < MINCAL: continue
            z = fit(k) if cal[i] else full
            if not z: continue
            G, v, lo, _ = z; y = float(np.interp(-x[i], -v, G)); M[i] = (y, bool(F[i] <= floor or x[i] < v[-1]), bool(y < lo - .3))
        return out, M

# ---------- one event ----------
def catalog(api, f, ra, de, rad=850):
    if not os.path.exists(f):
        q = api.post('querycat', dict(refcat='apass', ra_deg=ra, dec_deg=de, radius_arcsec=rad))
        if q is None: return None
        with gzip.open(f, 'wt') as g: g.write('\n'.join(q))
    c = pd.read_csv(f); n = lambda k: pd.to_numeric(c[k], errors='coerce') if k in c else pd.Series(np.nan, c.index)
    pa, pd_ = [n(next((k for k in a if k in c), a[0])).fillna(0).clip(-3000, 3000) for a in (('pm_ra_masyr', 'pmra', 'pm_ra'), ('pm_dec_masyr', 'pmdec', 'pm_dec'))]
    c = pd.DataFrame(dict(ra=n('ra_deg'), dec=n('dec_deg'), mag=n('stdmag'), pmra=pa, pmdec=pd_)).dropna().sort_values('mag').reset_index(drop=True); x = c.ra.values * np.cos(np.radians(de)) * 3600; y = c.dec.values * 3600
    return c[[not (np.hypot(x[:i] - x[i], y[:i] - y[i]) < 5).any() for i in range(len(c))]].reset_index(drop=True)   # one star listed twice: keep the brighter entry
def prepare(c, ra, de, base, second=None):
    """star first, then neighbors; mark isolated ones and the controls. second: (east, north) arcsec of the extra cutout"""
    x = ((c.ra - ra + 180) % 360 - 180) * np.cos(np.radians(de)) * 3600; y = (c.dec - de) * 3600; r = np.hypot(x, y)
    if (r < 5).any(): i = r.idxmin(); me = c.loc[[i]]
    else: i = None; me = pd.DataFrame(dict(ra=[ra], dec=[de], mag=[base], pmra=[0.], pmdec=[0.]))
    if not np.isfinite(base): base = float(me.mag.iloc[0])
    near = lambda x, y, h: ((abs(x) < h) & (abs(y) < h)) | (((abs(x - second[0]) < h) & (abs(y - second[1]) < h)) if second else False); rest = r[(r >= 5) & near(x, y, 700)].index; c = pd.concat([me, c.loc[rest]]).reset_index(drop=True); x = ((c.ra - ra + 180) % 360 - 180) * np.cos(np.radians(de)) * 3600; y = (c.dec - de) * 3600; m = c.mag.values; iso = []
    for i in range(len(c)):
        q = np.hypot(x - x[i], y - y[i]).values; w = np.arange(len(c)) != i; iso.append(bool((10 ** (-.4 * (m[(q < 40) & w] - m[i]))).sum() < .2 and not (((q < 90) & w & (m < m[i] - 2)).any() or ((q < 150) & w & (m < m[i] - 5)).any())))
    c['iso'] = iso; e = c.iso & (np.arange(len(c)) > 0) & near(x, y, 520); c['control'] = False; near = abs(c.mag - base)
    k = c.index[e & (c.mag > base - 1.5) & (c.mag < base + FAINTER)]; c.loc[near[k].sort_values().index[:2 * MAXCON], 'control'] = True   # nearest in magnitude first
    return c, base
def extra(c, ra, de, base):
    """where to center a second cutout: the 20 arcmin square beside the first with the most isolated stars like the target"""
    x = (((c.ra - ra + 180) % 360 - 180) * np.cos(np.radians(de)) * 3600).values; y = ((c.dec - de) * 3600).values; m = c.mag.values; k = np.flatnonzero((m > base - 1.5) & (m < base + 2.5)); k = [i for i in k if not ((np.hypot(x - x[i], y - y[i]) < 40) & (m < m[i] + 2) & (np.arange(len(m)) != i)).any()]
    g = np.where(m[k] < base + .5, 1., .3); inside = (abs(x[k]) < 520) & (abs(y[k]) < 520); best = (0, None)
    for a in np.arange(-1200, 1201, 100):
        for b in np.arange(-1200, 1201, 100):
            if max(abs(a), abs(b)) < 600 or np.hypot(a, b) > 1300: continue
            n = g[(abs(x[k] - a) < 520) & (abs(y[k] - b) < 520) & ~inside].sum() - np.hypot(a, b) / 1e4
            if n > best[0]: best = (n, (float(a), float(b)))
    return best[1]
def change(v):
    """v: rows (series, inside, mag) -> overall change, {series: change}"""
    D, W = {}, {}
    for s in sorted({a[0] for a in v}):
        a, b = ([z[2] for z in v if z[0] == s and z[1] == k] for k in (True, False))
        if min(len(a), len(b)) >= 2: D[s] = float(np.median(a) - np.median(b)); W[s] = min(len(a), len(b))
    return (sum(D[s] * W[s] for s in D) / sum(W.values()) if D else np.nan), D
def shows(o, D, depth): return bool(np.isfinite(o) and o >= depth / 2 and sum(d >= depth / 2 for d in D.values()) >= 2)
def judge(star, con, depth, over):
    o, D = star; con = [z for z in con if len(z[1]) >= 2]; n = len(con); typ = float(1.4826 * np.median([abs(z[0]) for z in con])) if n else np.nan; same = sum(shows(*z, depth) for z in con); s = shows(o, D, depth)
    if len(D) < 2: v, w = 'CANNOT TELL', 'fewer than 2 cameras with 2 measured plates on each side'
    elif n < MINCON: v, w = 'CANNOT TELL', f'only {n} controls'
    elif s and not same: v, w = 'REAL', 'star is fainter inside, in at least 2 cameras; no control is'
    elif s: v, w = 'CANNOT TELL', f'star is fainter inside, but so are {same} controls'
    elif typ > depth / 4: v, w = 'CANNOT TELL', 'controls too noisy to rule a fade of this depth out'
    elif over > .5: v, w = 'CANNOT TELL', 'no neighbor as bright as the star, so a fade could be measured too small'
    elif o >= depth / 2: v, w = 'CANNOT TELL', 'fainter overall, but not in 2 cameras'
    else: v, w = 'NOT REAL', 'star is not fainter inside by half the claimed depth'
    return v, w, n, typ, same
def sheet(path, tiles, name):
    n = max(1, int(np.ceil(len(tiles) / 4))); fig, ax = plt.subplots(n, 4, figsize=(13.2, 3.45 * n + .5), squeeze=False); h = VIEW / PX
    for a in ax.ravel(): a.axis('off')
    for a, (code, q) in zip(ax.ravel(), tiles):
        a.set_title(code, fontsize=12, pad=3)
        if q is None: a.text(.5, .5, 'no image', ha='center', transform=a.transAxes); continue
        x, y = q.p[0]; i, j = int(round(y)), int(round(x)); v = q.raw[max(0, i - int(h)):i + int(h), max(0, j - int(h)):j + int(h)]; b = max(36., 1.3 * (q.fw if np.isfinite(q.fw) else 0)) / PX; t = 12 / PX
        a.imshow(q.raw, cmap='gray_r', origin='lower', vmin=np.percentile(v, 3), vmax=np.percentile(v, 99.7), interpolation='nearest')
        for u in (-1, 1):
            for w in (-1, 1): a.plot([x + u * b, x + u * b, x + u * (b + t)], [y + w * (b + t), y + w * b, y + w * b], color='#d62728', lw=1.5)
        X, Y = x - h + 8, y - h + 9; a.plot([X, X + 120 / PX], [Y, Y], color='#1f5fbf', lw=2.5); a.text(X + 60 / PX, Y + 5, "2 arcmin", color='#1f5fbf', ha='center', fontsize=9, bbox=dict(fc='white', ec='none', alpha=.8, pad=1)); a.set_xlim(x - h, x + h); a.set_ylim(y - h, y + h)
    fig.suptitle(f'Sheet {name}. North up, east left. The star is midway between the four red corners.', fontsize=11, y=1 - .08 / (3.45 * n + .5)); fig.tight_layout(rect=(0, 0, 1, 1 - .25 / (3.45 * n + .5)), h_pad=1.2, w_pad=.4); fig.savefig(path, dpi=95, metadata={'Software': None}); plt.close(fig)
def run(e, S, a, api, name, rnd):
    f = f'{a.tables}/{e.code}.csv.gz'; t = pd.read_csv(f, dtype={'series': str}); ra, de = S.loc[e.code, ['ra', 'dec']].astype(float); P = pick(t, e.start, e.end, e.depth, a.plates); res = dict(event=e.event, code=e.code, sheet=name, claimed=e.depth)
    c = catalog(api, f'{a.out}/cat/{e.code}.csv.gz', ra, de)
    if not len(P) or c is None or not len(c): return dict(res, verdict='CANNOT TELL', why='no camera has 2 plates on each side' if not len(P) else 'no catalog'), [], [], []
    ok = t[t.ok.astype(str).str.lower().isin(('true', '1', '1.0'))]; out = (ok.state == 0) if 'state' in ok else ~ok.year.between(e.start, e.end); base = float(ok.mag[out].median())   # only says which neighbors are alike
    c, base = prepare(c, ra, de, base); c.loc[0, 'mag'] = base
    two = None
    if c.control.sum() < MINCON + 4 or (c.control & (c.mag < base + .5)).sum() < 2:   # too few neighbors, or none as bright: a second cutout per plate, beside the first
        w = catalog(api, f'{a.out}/cat/{e.code}_wide.csv.gz', ra, de, 2600); two = extra(w, ra, de, base) if w is not None else None
        if two: c, _ = prepare(w, ra, de, base, two); c.loc[0, 'mag'] = base
    def get(z):
        r, k = z; g = f'{a.out}/cut/{e.code}_{r.series}{int(r.plate):05d}{"_B%+d%+d" % two if k else ""}.fits.gz'; p = (ra + two[0] / 3600 / np.cos(np.radians(de)), de + two[1] / 3600) if k else (ra, de)
        if not os.path.exists(g):
            b = api.post('cutout', dict(plate_id='%s%05d' % (r.series, r.plate), solution_number=0, center_ra_deg=p[0], center_dec_deg=p[1]))
            if not b: return None
            with open(g + '.tmp', 'wb') as h: h.write(base64.b64decode(b))
            os.replace(g + '.tmp', g)
        return g
    R = list(P.itertuples())
    with ThreadPoolExecutor(2) as ex: G = list(ex.map(get, [(r, 0) for r in R])); H = list(ex.map(get, [(r, 1) for r in R])) if two else [None] * len(R)
    rng = np.random.default_rng(1); T, V, rows = [], {}, []
    for r, g, h in zip(R, G, H):
        q, o, M = None, {}, {}
        if g:
            try: q = Plate(g, r.year, c, base); o, M = q.measure(c, base, e.depth, rng, Plate(h, r.year, c, base) if h else None)
            except Exception as x: o = dict(error=repr(x)[:80])
        for i, (m, lim, _) in M.items():
            if not (i and lim): V.setdefault(i, []).append((r.series, bool(r.inside), m))   # a control too faint for the plate would look falsely steady, so it is left out
        rows.append(dict(event=e.event, plate=f'{r.series}{int(r.plate):05d}', series=r.series, year=round(r.year, 2), inside=bool(r.inside), limit=r.limit, dasch_mag=r.mag, image_mag=round(M[0][0], 3) if 0 in M else np.nan, lower_limit=M[0][1] if 0 in M else '', over_bright=M[0][2] if 0 in M else '', **{k: round(v, 2) if isinstance(v, float) else v for k, v in o.items()})); T.append(q)
    star = change(V.get(0, [])); good = [i for i in np.flatnonzero(c.control) if len(V.get(i, [])) and abs(np.median([z[2] for z in V[i]]) - c.mag[i]) < .6 and len(change(V[i])[1]) >= 2]   # drops entries with no star or a wrong magnitude
    con = {i: change(V[i]) for i in sorted(good, key=lambda i: abs(c.mag[i] - base))[:MAXCON]}; v, why, n, typ, same = judge(star, list(con.values()), e.depth, np.mean([x['over_bright'] for x in rows if not x['inside'] and x['over_bright'] != ''] or [0])); D = [z[0] for z in con.values() if len(z[1]) >= 2]
    order = list(range(len(R))); rnd.shuffle(order); tiles, key = [], []
    for k, i in enumerate(order): tile = f'{name}-{k + 1:02d}'; tiles.append((tile, T[i])); key.append(dict(sheet=name, tile=tile, event=e.event, code=e.code, plate=rows[i]['plate'], year=rows[i]['year'], inside=rows[i]['inside'], image=T[i] is not None))
    sheet(f'{a.out}/sheets/{name}.png', tiles, name)
    used = [x for x in rows if np.isfinite(x['image_mag'])]
    res.update(verdict=v, why=why, change=round(star[0], 3), by_camera=' '.join(f'{s}:{d:+.2f}' for s, d in star[1].items()), inside_plates=sum(x['inside'] for x in used), outside_plates=sum(not x['inside'] for x in used), plates_asked=len(R), controls=n, control_typical=round(typ, 3), control_max=round(max(D), 3) if D else np.nan, controls_same=same, lower_limits=sum(x['lower_limit'] is True for x in used), star_isolated=bool(c.iso[0]), second_cutout=bool(two), over_bright=sum(x['over_bright'] is True for x in used))
    return res, rows, [dict(event=e.event, control=i, mag=c.mag[i], change=round(o, 3), by_camera=' '.join(f'{s}:{d:+.2f}' for s, d in d_.items()), shows_fade=shows(o, d_, e.depth)) for i, (o, d_) in con.items()], key
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('--events', required=True); p.add_argument('--samples', required=True); p.add_argument('--tables', required=True); p.add_argument('--out', required=True); p.add_argument('--cap', type=int, default=1500, help='most requests ever, counted over all runs in --out'); p.add_argument('--codes', help='file with event and code, if events.csv has no code (only those two columns are read)'); p.add_argument('--plates', type=int, default=NIN, help='most plates on each side'); p.add_argument('--only'); p.add_argument('--offline', action='store_true', help='cached files only'); p.add_argument('--seed', type=int, default=None, help='fix the sheet and tile order (default: new each run)'); a = p.parse_args()
    for d in ('sheets', 'key', 'results', 'cut', 'cat'): os.makedirs(f'{a.out}/{d}', exist_ok=True)
    E = pd.read_csv(a.events); S = pd.read_csv(a.samples).set_index('code')
    if 'code' not in E: assert a.codes, 'events.csv has no code column: give --codes FILE with event and code'; E = E.merge(pd.read_csv(a.codes, usecols=['event', 'code']), on='event')
    if 'event' not in E: E.insert(0, 'event', [f'E{i + 1:03d}' for i in range(len(E))])
    if a.only: E = E[E.event.astype(str).isin(a.only.split(','))]
    rnd = random.Random(a.seed) if a.seed is not None else random.SystemRandom(); L = [x + y for x in 'ABCDEFGHJKLMNPQRSTUVWXYZ' for y in 'ABCDEFGHJKLMNPQRSTUVWXYZ' for _ in (0,)]; rnd.shuffle(L); assert len(E) <= len(L)
    for f in os.listdir(a.out + '/sheets'): os.remove(f'{a.out}/sheets/{f}')
    api = Api(a.out + '/requests.jsonl', a.cap, a.offline); O = [[], [], [], []]
    for e, name in zip(E.itertuples(index=False), L):
        try: r = run(e, S, a, api, name, rnd)
        except CapReached: print('STOP: request cap reached; raise --cap and run again (finished downloads are kept)'); break
        except Exception as x: r = (dict(event=e.event, code=e.code, sheet=name, claimed=e.depth, verdict='CANNOT TELL', why='error: ' + repr(x)[:120]), [], [], [])
        O[0].append(r[0]); [O[k].extend(r[k]) for k in (1, 2, 3)]
        for x, f in zip(O, ('results/verdicts', 'results/plates', 'results/controls', 'key/key')): (pd.DataFrame(x).sort_values(['sheet', 'tile']) if f == 'key/key' and x else pd.DataFrame(x)).to_csv(f'{a.out}/{f}.csv', index=False)
        z = r[0]; print(f"{z['event']}: {z['verdict']} ({z['why']}). Claimed {z['claimed']:.2f}, measured {z.get('change', np.nan):+.2f} [{z.get('by_camera', '')}]; controls {z.get('controls', 0)}, typical {z.get('control_typical', np.nan):.2f}, largest {z.get('control_max', np.nan):+.2f}; plates {z.get('inside_plates', 0)} in, {z.get('outside_plates', 0)} out; requests {api.n}", flush=True)
if __name__ == '__main__': main()
