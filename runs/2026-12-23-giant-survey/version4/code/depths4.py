"""Rules for variable stars (design item 7 as amended Dec 24): how long a fade must last and how deep it must be, by the star's Gaia scatter. Version 3's procedure (analyze3.py threshold) with version 4's search:
made-up pulsators on the plates and neighbor records of finished stand-ins that match each survey star in catalog magnitude. From the survey only catalog values are used: magnitude, scatter, sample."""
import json, os, pickle, zlib
import numpy as np, pandas as pd
from scipy import stats
import conf, fade, fade4
from conf import C, STAND
GROUPS4, SAMPLES = ('under 0.08', '0.08 to 0.15', 'over 0.15'), ('dusty', 'plain'); ALLOWED, FLOOR, SEED = .25, fade4.MINDEPTH, 20261225
# each case: share of long secondary periods, and the blue-to-G scatter ratio. 'main' sets the depths; the others are reported beside it
CASES = {'main': ('by sample', 'measured'), 'lsp30': ('equal 30%', 'measured'), 'lsp50': ('equal 50%', 'measured'), 'ratio25': ('by sample', 'high')}; HIGH_RATIO = 2.5
CURVES, LSP_CURVES, LEAST_CURVES, LEAST_LSP = 2500, 10000, 5000, 50000       # version 3's numbers: per type in each sample and group; and what the lock asks for in all
def group(a): return 0 if a < .08 else 1 if a <= .15 else 2
def shortest(a): return fade.MIND if a < .08 else 2 * fade.YR
def mix(amp, label, which):
    """shares of pulsator types, as in analyze3.py: 62% long secondary periods for dusty stars and 13% for plain ones, or 20% and 5% where the scatter is under 0.03; the other types keep their relative shares"""
    lsp = CASES[which][0]; quiet = amp < .03; m = {'quiet': .5, 'semiregular': .5} if quiet else {'semiregular': 6 / 7, 'mira': 1 / 7}
    if lsp == 'equal 30%' and quiet: m = {'quiet': 5 / 9, 'semiregular': 4 / 9}
    p = {'by sample': {'dusty': (.62, .20), 'plain': (.13, .05)}[label], 'equal 30%': (.30, .10), 'equal 50%': (.50, .50)}[lsp][quiet]; return {k: v * (1 - p) for k, v in m.items()} | {'long secondary': p}
def survey():
    """the survey's catalog values, hash-checked against the freeze; no table or light curve"""
    h = json.load(open(C['survey_freeze']))['sha256']
    for f in ('survey_stars', 'survey_key'):
        if conf.fsha(C[f]) != h[os.path.basename(C[f])]: conf.stop(os.path.basename(C[f]) + ' changed since it was frozen')
    s = pd.read_csv(C['survey_stars'])[['code', 'ra', 'dec', 'stdmag']].merge(pd.read_csv(C['survey_key'])[['code', 'label', 'amp']], on='code', validate='1:1')
    if not s.label.isin(SAMPLES).all() or not np.isfinite(s.amp).all(): conf.stop('a survey star has no sample or no Gaia scatter')
    s['group'] = s.amp.map(group); return s
def inputs(): return {k: conf.fsha(C[k]) for k in ('survey_stars', 'survey_key', 'ratio')}

# ---------- stand-ins ----------
NBL, _rec = {}, {}
def load():
    NBL.update(json.load(open(STAND + '/neighbors.json'))); fade4.use_model(json.load(open(conf.MODEL)))
def rec(n):
    if n not in _rec:
        if len(_rec) > 3000: _rec.clear()
        _rec[n] = pickle.load(open(f'{STAND}/{n}.pkl', 'rb'))['rec']
    return _rec[n]
def standin(n): return fade4.Star(pickle.load(open(f'{STAND}/{n}.pkl', 'rb'))['usable'], [rec(x) for x in NBL[n]])
def in_range(T, s): return T[T.stdmag.between(s.stdmag.min(), s.stdmag.max())]
def ground(S):
    """what a made-up curve needs of its star: middle magnitude, and each row's chance of a miss. None if there are too few detections"""
    d = np.isfinite(S.mag) & ~S.rej; return (np.median(S.mag[d]), S.rowrate()) if d.sum() >= 20 else None

# ---------- made-up pulsators ----------
def ratios(): u = json.load(open(C['ratio']))['used']; return {'measured': u, 'high': dict.fromkeys(u, HIGH_RATIO)}
def jobs(s, T, G, curves=CURVES, lsp=LSP_CURVES):
    """curves per survey star, as analyze3.py shares them out, and the stand-ins they are drawn on: those nearest in catalog magnitude"""
    low = s.amp < .03; cells = {(l, g): int(((s.label == l) & (s.group == g)).sum()) for l in SAMPLES for g in range(3)}; calm = {l: int((low & (s.label == l)).sum()) for l in SAMPLES}; full = curves >= CURVES; live = sum(v > 0 for v in cells.values())
    lsp = max(lsp, int(np.ceil(LEAST_LSP / live))) if full else lsp; quiet = max(curves, LEAST_CURVES / max(sum(v > 0 for v in calm.values()), 1)) if full else curves; T = in_range(T, s); mag, names = T.stdmag.values, T.name.values; out = []
    for run, scale in ratios().items():
        for q in s.itertuples():
            n = cells[q.label, q.group]; c = {k: int(np.ceil({'quiet': quiet, 'long secondary': lsp}.get(k, curves) / (calm[q.label] if k == 'quiet' else n - calm[q.label] if k == 'mira' and q.group == 0 else n))) for k in mix(q.amp, q.label, 'main')}
            near = names[np.argsort(np.abs(mag - q.stdmag), kind='stable')[:int(np.clip(sum(c.values()) // 8, 3, 40))]]; out.append((q.code, q.amp, scale[GROUPS4[q.group]], run, c, list(near), G))
    return out
def simulate(job):
    code, amp, scale, run, counts, near, G = job; r = np.random.default_rng([SEED, zlib.crc32((code + run).encode())]); X = [(S, g) for S in map(standin, near) for g in [ground(S)] if g]; rows = []
    for ki, kind in enumerate(fade.KINDS):
        n = counts.get(kind, 0); per, ev = 0, []
        if not n: continue
        for i in range(n if X else 0):
            S, (base, rate) = X[(i + ki) % len(X)]; m = fade4.remake(S, fade.pulsator(kind, S.jd, amp * scale / 2, r), base, rate, r); e = S.find(S.nights(m, fade4.counted(S, m)), G, shortest(amp))      # fade.pulsator makes the blue scatter 2 times what it is given
            if e and fade.periodic(e): per += 1
            elif e: ev.append(f"{e[0]['depth']:.4f}:{e[0]['end'] - e[0]['start']:.2f}")
        rows.append((code, run, kind, n if X else 0, per, ' '.join(ev)))
    return rows
SIM = ['code', 'ratio', 'kind', 'n', 'set_aside', 'false_fades']
def limits(w, wmax):
    """95% limits on a weighted sum of rare counts (Fay and Feuer 1997)"""
    E, v = w.sum(), (w ** 2).sum(); lo = v / (2 * E) * stats.chi2.ppf(.025, 2 * E * E / v) if E > 0 else 0.
    return lo, (v + wmax ** 2) / (2 * (E + wmax)) * stats.chi2.ppf(.975, 2 * (E + wmax) ** 2 / (v + wmax ** 2)) if wmax else 0.
def false_events(sims, s, which):
    """one row per made-up curve with a false fade, with its weight in expected fades; and the weight of one curve, star by star"""
    m = sims[(sims.n > 0) & (sims.ratio == CASES[which][1])].merge(s[['code', 'amp', 'label', 'group']], on='code'); m['w'] = [mix(a, l, which).get(k, 0) / n for a, l, k, n in zip(m.amp, m.label, m.kind, m.n)]; m = m[m.w > 0]
    R = [(q.label, q.group, float(v.split(':')[0]), q.w) for q in m.itertuples() for v in str(q.false_fades).split() if v != 'nan']; return pd.DataFrame(R, columns=['label', 'group', 'depth', 'w']), m.groupby(['label', 'group']).w.max()
def choose(sims, s):
    """For each case, the smallest depth on a 0.01 mag grid from 0.7 at which each sample expects no more than its share of 0.25 false fades (shared in proportion to stars); one depth per scatter group, the higher of what the samples need.
    Returns the depths of every case and a table of what is expected from simulation."""
    out, rows = {}, []; N = s.label.value_counts()
    for which in CASES:
        F, top = false_events(sims, s, which); D = []
        for g in range(3):
            t = FLOOR
            for l in SAMPLES:
                share = ALLOWED * ((s.label == l) & (s.group == g)).sum() / N[l]; f = F[(F.label == l) & (F.group == g)]
                while f.w[f.depth >= t - 1e-9].sum() > share + 1e-12: t = round(t + .01, 2)
            D.append(float(t))
        out[which] = D
        for l in SAMPLES:
            keep = []
            for g in (0, 1, 2, None):
                n = int(((s.label == l) & ((s.group == g) | (g is None))).sum()); f = F[(F.label == l) & (F.group == g) & (F.depth >= D[g] - 1e-9)] if g is not None else pd.concat(keep)
                if g is not None: keep.append(f)
                if n: w1 = max([v for (a, b), v in top.items() if a == l and (b == g or g is None)], default=0.); lo, hi = limits(f.w, w1); rows.append(dict(mix=which, sample=l, group='all' if g is None else GROUPS4[g], stars=n, min_depth=None if g is None else D[g], allowed=round(ALLOWED * n / N[l], 4), simulated=f.w.sum(), simulated_low95=lo, simulated_high95=hi, false_curves=len(f)))
    return out, pd.DataFrame(rows)
def unaltered(E, L, S, s, D):
    """false fades that real, unaltered stand-ins would lead one to expect, by the same rules. E: their events by the short rule, L: by the 2-year rule, both at the chosen G. Kept apart from the simulation, never added to it."""
    A = in_range(S[S.searched == 1], s); hit = [x.name[(x.depth >= D[g] - 1e-9) & (x.set_aside == 0) & x.name.isin(A.name)].nunique() for g, x in enumerate((E, L, L))]; n = len(A); rows = []
    for l in SAMPLES:
        c = [int(((s.label == l) & (s.group == g)).sum()) for g in range(3)]; W = [np.full(hit[g] if c[g] else 0, c[g] / n) for g in range(3)]
        for g in (0, 1, 2, None):
            if g is not None and not c[g]: continue
            w = W[g] if g is not None else np.concatenate(W); lo, hi = limits(w, (c[g] if g is not None else max(c)) / n); rows.append(dict(sample=l, group='all' if g is None else GROUPS4[g], unaltered_stand_ins=n, of_them_with_event=None if g is None else hit[g], from_unaltered=w.sum(), from_unaltered_low95=lo, from_unaltered_high95=hi))
    return pd.DataFrame(rows)
