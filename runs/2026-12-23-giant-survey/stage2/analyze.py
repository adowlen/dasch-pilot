"""Analysis driver for the red giant survey (plan.md version 2, stage2/README.md). Order: ratio, threshold, threshold --lock, checks, inject, search, rates.
Everything lands in $GIANTS (default: the folder above this script). Each step resumes: per-star results are appended to work/*.csv, whose names
carry a hash of the inputs and settings, so results from different inputs never mix. Choices the plan left open are marked CHOICE."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import argparse, csv, hashlib, json, multiprocessing as mp, sys, time, zlib
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fade

W = os.environ.get('GIANTS', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEED, FLOOR, ALLOWED, LONG = 20261224, .7, .25, 10.
GROUPS = ['under 0.08', '0.08 to 0.15', 'over 0.15']; SAMPLES = ['dusty', 'plain']; MIN_RATIO, HIGH_RATIO = 1.6, 2.5
# each case: share of long secondary periods, and the blue-to-G scatter ratio. 'main' and the ratio rule were adopted 2026-12-24, before any survey data, from a literature check.
CASES = {'main': ('by sample', 'measured'), 'lsp30': ('equal 30%', 'measured'), 'lsp50': ('equal 50%', 'measured'), 'ratio25': ('by sample', 'high')}; MIXES = list(CASES); SIGNS = {'fade': 1, 'brightening': -1}
DEPTHS, YEARS = (.5, 1., 2.), (.5, 1., 3., 8., 15.); PRIMARY = 1.   # CHOICE: rates use the catch rate for 1 mag, averaged over the five durations
SPAN = (1900., 1985.)       # CHOICE: planted fades start at random so that they lie inside these years, as in test_fade.py
# populations reported. The threshold is set on 'dusty' and 'plain A+B'; the others are parts of them. Tests: dusty stars that have a partner against their own partners, once with tier A partners and once with both tiers.
POPS = ['dusty', 'dusty, scatter to 0.15', 'dusty with A partner', 'dusty with any partner', 'plain A', 'plain B', 'plain A+B']; SET_ON = ['dusty', 'plain A+B']; TESTS = {'tier A': ('dusty with A partner', 'plain A'), 'tiers A and B': ('dusty with any partner', 'plain A+B')}
COUNTED = ['counted_' + w for w in MIXES]; LOCK, CHECKS, TAB = W + '/threshold.json', W + '/checks.json', W + '/tables/'

def group(a): return 0 if a < .08 else 1 if a <= .15 else 2
def mix(amp, label, which):
    """Shares of pulsator types. By sample: 62% long secondary periods for dusty stars and 13% for plain ones, or 20% and 5% where Gaia scatter is under 0.03.
    Equal 30% is the README's mix (10% under 0.03). CHOICE for equal 50%: half in every star. The other types keep their relative shares."""
    lsp = CASES[which][0]; quiet = amp < .03; m = {'quiet': .5, 'semiregular': .5} if quiet else {'semiregular': 6 / 7, 'mira': 1 / 7}
    if lsp == 'equal 30%' and quiet: m = {'quiet': 5 / 9, 'semiregular': 4 / 9}
    p = {'by sample': {'dusty': (.62, .20), 'plain': (.13, .05)}[label], 'equal 30%': (.30, .10), 'equal 50%': (.50, .50)}[lsp][quiet]
    return {k: v * (1 - p) for k, v in m.items()} | {'long secondary': p}
def sha(b): return hashlib.sha256(b).hexdigest()
def fsha(f): return sha(open(f, 'rb').read())
def now(): return time.strftime('%FT%TZ', time.gmtime())
def stop(m): raise SystemExit('STOP: ' + m)
def put(d, f): d.to_csv(f + '.tmp', index=False); os.replace(f + '.tmp', f)

# ---------- one star ----------
class Star:
    """Fast copy of fade.zero + fade.nights + fade.run for repeated use on one star; `selftest` checks it against fade.run."""
    def __init__(s, t):
        s.t = t.sort_values('jd', kind='stable').reset_index(drop=True); s.name, s.cam = np.unique(s.t.series.values.astype(str), return_inverse=True) if len(t) else ([], np.zeros(0, int))
        s.jd, s.night, s.limit, s.mag = (s.t[c].values for c in ('jd', 'night', 'limit', 'mag')); s.bit = np.uint64(1) << (s.cam % 64).astype(np.uint64); s.cam = s.cam.astype(np.int32)
    def nights(s, idx, mag):
        cam = s.cam[idx]; k = np.bincount(cam, minlength=len(s.name))[cam] >= 20; idx, mag, cam = idx[k], mag[k], cam[k]
        if len(idx) < 20: return None
        s.shift, s.good = np.zeros(len(s.name)), np.zeros(len(s.name), np.int32); fade.L.shifts(len(idx), s.jd[idx], mag.astype(float), cam, len(s.name), 200., s.shift, s.good); m = mag - s.shift[cam]
        o = np.lexsort((m, s.night[idx])); idx, m = idx[o], m[o]; n = s.night[idx]; a = np.flatnonzero(np.r_[True, n[1:] != n[:-1]]); c = np.diff(np.r_[a, len(n)])
        return np.add.reduceat(s.jd[idx], a) / c, .5 * (m[a + (c - 1) // 2] + m[a + c // 2]), np.bitwise_or.reduceat(s.bit[idx], a), m, s.cam[idx], np.r_[a, len(n)]
    def events(s, idx, mag, sign=1, mind=fade.MIND): return find(s.nights(idx, mag), sign, mind)
def find(z, sign=1, mind=fade.MIND):
    if z is None: return []
    jd, m, b, p, cam, a = z
    def agree(e): i = slice(a[e['i']], a[e['j'] + 1]); return fade.second_camera(sign * p[i], cam[i], e['base'], e['depth'])
    return fade.search(jd, sign * m, b, mindepth=FLOOR, many=True, mind=mind, agree=agree)
def shortest(amp): return fade.MIND if amp < .08 else 2 * fade.YR      # README, fix 3
def load(code):
    t = pd.read_csv(TAB + code + '.csv.gz', dtype={'series': str}); return t, t[t.ok.astype(bool)]
def color_depth(near, a, b, mag=None, sign=1):
    """Depth of the same years using only plates with |color term| < 0.3, cameras re-leveled. CHOICE: same window, not a new search; at least 5 nights must be left inside."""
    idx = np.flatnonzero(near.t.color_term.abs().values < .3) if mag is None else mag[0][near.t.color_term.abs().values[mag[0]] < .3]
    z = near.nights(idx, near.mag[idx] if mag is None else mag[1][near.t.color_term.abs().values[mag[0]] < .3])
    if z is None: return np.nan, 0
    y = 2000 + (z[0] - 2451545) / fade.YR; i = (y >= a - .003) & (y <= b + .003); return (sign * (np.median(z[1][i]) - np.median(z[1][~i])) if i.any() and (~i).any() else np.nan), int(i.sum())
def color_ok(depth, d, n): return bool(n >= 5 and abs(d - depth) <= .2)
def overlaps(e, a, b):
    """CHOICE: an event is the planted or published fade if they share at least half of the shorter of the two."""
    return min(e['end'], b) - max(e['start'], a) >= .5 * min(e['end'] - e['start'], b - a)

# ---------- inputs, hashes, resuming ----------
def samples():
    z = W + '/freeze.json'
    if os.path.exists(z):
        for f, h in json.load(open(z))['sha256'].items():
            if fsha(f'{W}/{f}') != h: stop(f + ' changed since it was frozen')
    k = pd.read_csv(W + '/samples_key.csv'); s = pd.read_csv(W + '/samples.csv')[['code']].merge(k[['code', 'label', 'tier', 'set', 'amp']], on='code', validate='1:1')
    if s.code.str.startswith('CHK').any(): stop('a check star is in the samples')
    if not s.label.isin(SAMPLES).all() or not np.isfinite(s.amp).all(): stop('a star has no label or no Gaia scatter')
    if not (s.tier.isin(['D', 'A', 'B']) & ((s.tier == 'D') == (s.label == 'dusty'))).all(): stop('tiers and labels disagree')
    s['group'] = s.amp.map(group); has = s.code.map(lambda c: os.path.exists(TAB + c + '.csv.gz'))
    if (~has).any(): print(f'{(~has).sum()} of {len(s)} stars have no table and are left out')
    return s[has].reset_index(drop=True)
def members(s):
    a, b = set(s['set'][s.tier == 'A']), set(s['set'][s.tier != 'D']); D = s.tier == 'D'; return dict(zip(POPS, (D, D & (s.amp <= .15), D & s['set'].isin(a), D & s['set'].isin(b), s.tier == 'A', s.tier == 'B', ~D)))
def signature(s):
    h = hashlib.sha256(b''.join(open(os.path.join(fade.H, f), 'rb').read() for f in ('fade.c', 'fade.py')))
    for f in ['samples.csv', 'samples_key.csv'] + ['tables/' + c + '.csv.gz' for c in s.code]: h.update((f + fsha(f'{W}/{f}')).encode())
    return h.hexdigest()
def resume(name, tag, cols, fn, jobs, workers, key):
    """Run fn on each job not yet in work/name_tag.csv. fn returns a list of rows; a star's rows count only if its closing row arrived."""
    os.makedirs(W + '/work', exist_ok=True); f = f'{W}/work/{name}_{sha(tag.encode())[:12]}.csv'; done, keep = set(), []
    if os.path.exists(f):
        buf = []
        for r in csv.reader(open(f, newline='')):
            if len(r) == 2 and r[0] == '#done': done.add(r[1]); keep += buf + [r]; buf = []
            elif len(r) == len(cols) and r != cols: buf.append(r)
    with open(f + '.tmp', 'w', newline='') as h: csv.writer(h).writerows([cols] + keep)
    os.replace(f + '.tmp', f); todo = [j for j in jobs if key(j) not in done]; t0 = last = time.time()
    if todo: print(f'{name}: {len(jobs) - len(todo)} stars already done, {len(todo)} to do', flush=True)
    with open(f, 'a', newline='') as h, mp.Pool(workers) as pool:
        for i, (k, rows) in enumerate(pool.imap_unordered(fn, todo), 1):
            csv.writer(h).writerows(rows + [['#done', k]]); h.flush()
            if time.time() - last > 60: last = time.time(); print(f'  {i} of {len(todo)}, {(last - t0) / i * (len(todo) - i) / 60:.0f} min left', flush=True)
    d = [r for r in csv.reader(open(f, newline='')) if r[0] != '#done']; return pd.DataFrame(d[1:], columns=cols)
def rng(code, *more): return np.random.default_rng([SEED, zlib.crc32(code.encode()), *more])
def locked():
    if not os.path.exists(LOCK): stop('no threshold.json; run threshold, then threshold --lock')
    j = json.load(open(LOCK))
    if not j.get('locked'): stop('the threshold is not locked; run threshold --lock')
    if j['sha256'] != digest(j): stop('threshold.json was changed after it was made')
    return j
def digest(j): return sha(json.dumps({k: v for k, v in j.items() if k != 'sha256'}, sort_keys=True).encode())
def ready():
    j = locked(); s = samples()
    if signature(s) != j['inputs_sha256']: stop('samples, tables or fade code changed since the threshold was set')
    return j, s

# ---------- 0. blue-to-G scatter ratio ----------
def scatter(job):
    code, amp = job; t = load(code)[1]; S = Star(t); z = S.nights(np.arange(len(S.t)), S.mag)
    if z is None: return code, [[code, '', '', '']]
    raw = 1.4826 * np.median(abs(z[1] - np.median(z[1]))); off = [(n, round(d, 4)) for n, d, g in zip(S.name, S.shift, S.good) if g >= 20]; used = int((np.bincount(S.cam, minlength=len(S.name)) >= 20).sum()) - 1; return code, [[code, np.sqrt(max(raw ** 2 - np.nanmedian(np.r_[S.t.mag_rms.values, .15]) ** 2, 0)) / amp, ' '.join(f'{n}:{d}' for n, d in off), used - len(off)]]
def ratio(a):
    """Median over stars of (robust scatter of the blue nights, median plate error removed in quadrature) / Gaia G scatter, by scatter group. Only group medians are shown or kept apart from work/."""
    if os.path.exists(LOCK) and json.load(open(LOCK)).get('locked'): stop('the threshold is locked, and the ratio with it')
    s = samples(); sig = signature(s); d = resume('ratio', sig, ['code', 'ratio', 'offsets', 'unshifted'], scatter, [(q.code, q.amp) for q in s.itertuples()], a.jobs, lambda j: j[0]).merge(s[['code', 'group', 'amp']], on='code'); d['ratio'] = pd.to_numeric(d.ratio); d = d.dropna(subset='ratio'); rows = []
    o = pd.DataFrame([v.rsplit(':', 1) for q in d.offsets for v in q.split()], columns=['camera', 'offset']); o['offset'] = o.offset.astype(float); q = o.groupby('camera').offset.agg(stars='size', median='median', low='min', high='max', over_02=lambda v: (v.abs() > .2).mean(), over_03=lambda v: (v.abs() > .3).mean()).reset_index(); put(q.round(3), W + '/camera_offsets.csv')
    print(f"camera offsets: {len(o)} measured, {int(pd.to_numeric(d.unshifted).sum())} other cameras left unshifted (reference cameras not counted); median size {o.offset.abs().median():.3f} mag, {(o.offset.abs() > .2).mean():.1%} over 0.2, {(o.offset.abs() > .3).mean():.1%} over 0.3 (by camera: camera_offsets.csv)")
    # CHOICE: in the lowest group only stars with Gaia scatter of 0.03 or more set the ratio; below that, plate noise divided by a tiny Gaia scatter would. The calm stars are shown for comparison only.
    for name, g, i in [(GROUPS[g], g, (d.group == g) & (d.amp >= .03)) for g in range(3)] + [('under 0.03, not used', None, d.amp < .03), ('all under 0.08, not used', None, d.group == 0)]:
        v = d.ratio[i].values; m = float(np.median(v)) if len(v) else np.nan; b = np.median(np.random.default_rng(SEED).choice(v, (1000, len(v))), axis=1) if len(v) else [np.nan]
        rows.append(dict(group=name, stars=len(v), measured=round(m, 3), low95=round(float(np.quantile(b, .025)), 3), high95=round(float(np.quantile(b, .975)), 3), used=np.nan if g is None else round(max(m, MIN_RATIO), 3) if len(v) else MIN_RATIO))
    R = pd.DataFrame(rows); put(R, W + '/ratio.csv'); json.dump(dict(made_utc=now(), inputs_sha256=sig, used={r['group']: r['used'] for r in rows[:3]}), open(W + '/ratio.json', 'w'), indent=1); print(R.to_string(index=False))

# ---------- 1. threshold ----------
def simulate(job):
    code, amp, scale, counts = job; low = shortest(amp); amp = amp * scale / 2        # fade.pulsator makes the blue scatter 2 times what it is given
    t = load(code)[1]; S = Star(t); rows = []
    for ki, kind in enumerate(fade.KINDS):
        n = counts.get(kind, 0)
        if not n: continue
        if len(t) < 20: rows.append([code, kind, 0, 0, '', 0, '']); continue
        r = rng(code, 1, ki); out = {1: [], -1: []}; per = {1: 0, -1: 0}; base = t.mag.median()
        for _ in range(n):
            y = fade.pulsator(kind, S.jd, amp, r)
            u = fade.remake(S.t, y, base, r); z = S.nights(u.index.values, u.mag.values)
            for g in (1, -1):
                e = find(z, g, low)
                if e and fade.periodic(e): per[g] += 1
                elif e: out[g].append(f"{e[0]['depth']:.4f}:{e[0]['end'] - e[0]['start']:.2f}")
        rows.append([code, kind, n, per[1], ' '.join(out[1]), per[-1], ' '.join(out[-1])])
    return code, rows
def weighted_limits(w, wmax):
    """95% limits on a weighted sum of rare counts (Fay and Feuer 1997)"""
    E, v = w.sum(), (w ** 2).sum(); lo = v / (2 * E) * stats.chi2.ppf(.025, 2 * E * E / v) if E > 0 else 0.
    return lo, (v + wmax ** 2) / (2 * (E + wmax)) * stats.chi2.ppf(.975, 2 * (E + wmax) ** 2 / (v + wmax ** 2)) if wmax else 0.
def false_events(sims, s, which, sign):
    """one row per made-up curve with a false event: star, group, depth, years, and its weight in expected events; and the weight of one curve, star by star"""
    m = sims[sims.n > 0].merge(s[['code', 'amp', 'label', 'group']], on='code'); m['w'] = [mix(a, l, which).get(k, 0) / n for a, l, k, n in zip(m.amp, m.label, m.kind, m.n)]; m = m[m.w > 0]
    R = [(q.code, q.group, *map(float, v.split(':')), q.w) for q in m.itertuples() for v in (q.fades if sign == 1 else q.brightenings).split()]
    return pd.DataFrame(R, columns=['code', 'group', 'depth', 'years', 'w']), m.groupby('code').w.max()
def smallest(F, share, wmax=None):
    """smallest threshold on a 0.01 mag grid, from 0.5 up, whose expected false events (or their upper limit) stay within the share"""
    f = F[F.depth >= FLOOR]
    for T in np.round(np.arange(FLOOR, max(f.depth.max() if len(f) else 0, FLOOR) + .02, .01), 2):
        w = f.w[f.depth >= T]
        if (w.sum() if wmax is None else weighted_limits(w, wmax)[1]) <= share + 1e-12: return float(T)
    return None                                             # only for the upper limit: too few curves to show it
def threshold(a):
    if os.path.exists(LOCK) and json.load(open(LOCK)).get('locked'): stop('the threshold is locked and will not be changed')
    if a.lock: return lock()
    s = samples(); sig = signature(s); f = W + '/ratio.json'
    if not os.path.exists(f) or json.load(open(f))['inputs_sha256'] != sig: stop('run ratio first (it is missing or was made from other inputs)')
    used = json.load(open(f))['used']; jobs = []
    # every cell of sample, scatter group and type gets at least its number of curves, shared evenly among its stars; quiet stars exist in one group only and get at least 5,000 there in all
    low = s.amp < .03; cells = {(l, g): int(((s.label == l) & (s.group == g)).sum()) for l in SAMPLES for g in range(3)}; calm = {l: int((low & (s.label == l)).sum()) for l in SAMPLES}
    lsp = max(a.lsp_curves, a.curves, int(np.ceil(50000 / sum(v > 0 for v in cells.values()))) if a.lsp_curves >= 10000 else 0)
    for q in s.itertuples():
        n = cells[q.label, q.group]; c = {}
        for k in mix(q.amp, q.label, 'main'): c[k] = int(np.ceil({'quiet': max(a.curves, 5000 / sum(v > 0 for v in calm.values())), 'long secondary': lsp}.get(k, a.curves) / (calm[q.label] if k == 'quiet' else n - calm[q.label] if k == 'mira' and q.group == 0 else n)))
        jobs.append((q.code, q.amp, GROUPS[q.group], c))
    col = ['code', 'kind', 'n', 'periodic_fades', 'fades', 'periodic_brightenings', 'brightenings']; num = ['n', 'periodic_fades', 'periodic_brightenings']; made, SIM = {}, {}
    for run, scale in (('measured', used), ('high', {g: HIGH_RATIO for g in GROUPS})):
        x = resume('threshold_sims', f'{sig}{SEED}{a.curves},{a.lsp_curves}{sorted(scale.items())}', col, simulate, [(c, m, scale[g], n) for c, m, g, n in jobs], a.jobs, lambda j: j[0]); x[num] = x[num].astype(int); SIM[run] = x; made[run] = {k: int(v) for k, v in x.groupby('kind').n.sum().items()}
    sims = SIM['measured']
    live = s[s.code.isin(sims[sims.n > 0].code)].reset_index(drop=True); M = members(live); T, safe, rows = {}, {}, []
    for which in MIXES:
        for name, sign in SIGNS.items():
            F, one = false_events(SIM[CASES[which][1]], live, which, sign); one = live.code.map(one).values; cell, n, top = {}, {}, {}; N = {p: int(M[p].sum()) for p in POPS}
            for p in POPS:
                for g in range(3): i = (M[p] & (live.group == g)).values; cell[p, g] = F[F.code.isin(live.code[i])]; n[p, g] = int(i.sum()); top[p, g] = float(one[i].max()) if i.any() else 0.
            share = {k: ALLOWED * n[k] / N[k[0]] for k in cell if n[k]}
            # one threshold per scatter group for every sample: the higher of what the dusty and the plain stars need
            for g in range(3):
                t = [smallest(cell[k], share[k]) for k in share if k[1] == g and k[0] in SET_ON]; T.setdefault(which, {}).setdefault(name, {})[GROUPS[g]] = max(t) if t else FLOOR
                t = [smallest(cell[k], share[k], top[k]) for k in share if k[1] == g and k[0] in SET_ON]; safe.setdefault(which, {}).setdefault(name, {})[GROUPS[g]] = (None if None in t else max(t)) if t else FLOOR
            for l in POPS:
                P = []; before = 0.
                for g in range(3):
                    if not n[l, g]: continue
                    t = T[which][name][GROUPS[g]]; f = cell[l, g]; P.append(f[f.depth >= t]); lo, hi = weighted_limits(P[-1].w, top[l, g]); f0 = f.w[f.depth >= FLOOR].sum(); before += f0
                    rows.append((which, name, l, GROUPS[g], n[l, g], t, share[l, g], P[-1].w.sum(), lo, hi, P[-1].w[P[-1].years >= LONG].sum(), len(P[-1]), f0))
                if P: A = pd.concat(P); lo, hi = weighted_limits(A.w, max(top[l, g] for g in range(3))); rows.append((which, name, l, 'all', N[l], np.nan, ALLOWED, A.w.sum(), lo, hi, A.w[A.years >= LONG].sum(), len(A), before))
    E = pd.DataFrame(rows, columns=['mix', 'direction', 'sample', 'group', 'stars', 'threshold', 'allowed', 'expected', 'low95', 'high95', 'expected_10yr_plus', 'false_curves', 'expected_at_0.5']); put(E.round(5), W + '/threshold_expected.csv')
    q = pd.concat([x.assign(ratio=k) for k, x in SIM.items()]); q = q.assign(group=q.code.map(s.set_index('code').group).map(dict(enumerate(GROUPS)))); q['false_fades'] = q.fades.str.split().str.len(); q['false_brightenings'] = q.brightenings.str.split().str.len(); put(q.groupby(['ratio', 'group', 'kind'])[['n', 'false_fades', 'periodic_fades', 'false_brightenings', 'periodic_brightenings']].sum().reset_index(), W + '/threshold_types.csv')
    j = dict(made_utc=now(), locked=False, inputs_sha256=sig, code_sha256={f: fsha(os.path.join(fade.H, f)) for f in ('fade.c', 'fade.py', 'analyze.py')}, seed=SEED, curves=made, cases=CASES, blue_to_g_ratio=used, stars=N, thresholds=T, thresholds_if_upper_limit_must_fit=safe, allowed_per_sample=ALLOWED, expected=json.loads(E.to_json(orient='records', double_precision=6)))
    j['sha256'] = digest(j); json.dump(j, open(LOCK + '.tmp', 'w'), indent=1); os.replace(LOCK + '.tmp', LOCK); print('curves', made); print(E.round(4).to_string(index=False)); print('thresholds', json.dumps(T)); print('if the 95% upper limit had to fit', json.dumps(safe))
def lock():
    """CHOICE: a check star uses its own group's threshold if check_amp.csv (star,amp) exists at locking; otherwise the strictest of the three and the 2-year minimum."""
    if not os.path.exists(LOCK): stop('nothing to lock')
    j = json.load(open(LOCK))
    if j['sha256'] != digest(j): stop('threshold.json was edited by hand')
    if j['inputs_sha256'] != signature(samples()): stop('inputs changed since the threshold was made; run threshold again')
    if min(v for c in j['curves'].values() for v in c.values()) < 5000: stop(f"the plan wants at least 5,000 curves per type; made {j['curves']}")
    if j['curves']['measured'].get('long secondary', 0) < 50000: stop('fix 3 of the code review wants at least 50,000 long secondary curves')
    f = W + '/check_amp.csv'; j['check_amp'] = {r.star: float(r.amp) for r in pd.read_csv(f).itertuples() if np.isfinite(r.amp)} if os.path.exists(f) else {}
    j.update(locked=True, locked_utc=now()); j['sha256'] = digest(j); json.dump(j, open(LOCK + '.tmp', 'w'), indent=1); os.replace(LOCK + '.tmp', LOCK); os.chmod(LOCK, 0o444); print('locked', j['locked_utc'], j['sha256'])

# ---------- 2. checks ----------
def checks(a):
    j = locked(); T = j['thresholds']['main']['fade']; d = pd.read_csv(W + '/check_testable.csv'); unscored = ['J0830', 'KIC 4644922', 'Indus']; rows, ev = [], []
    for star in list(dict.fromkeys(list(d.star) + unscored)):
        f = 'CHK_' + star.replace(' ', '_')
        if not os.path.exists(TAB + f + '.csv.gz'): print('no table for', star); continue
        S = Star(load(f)[1]); amp = j['check_amp'].get(star); e = S.events(np.arange(len(S.t)), S.mag, 1, shortest(1. if amp is None else amp)); per = fade.periodic(e); t = T[GROUPS[group(amp)]] if amp is not None else max(T.values())
        ev += [dict(star=star, threshold=t, over=x['depth'] >= t, periodic=per, **{k: x[k] for k in ('start', 'end', 'depth', 'nights', 'base', 'scatter', 'quarter')}) for x in e]
        for q in d[d.star == star].itertuples():
            hit = [x['depth'] for x in e if overlaps(x, q.start, q.end)]; rows.append(dict(star=star, start=q.start, end=q.end, testable=bool(q.testable), scored=star not in unscored, threshold=t, depth_found=max(hit, default=np.nan), found=max(hit, default=0) >= t, periodic=per, found_at_half_mag=bool(hit)))
    R = pd.DataFrame(rows); put(R.round(3), W + '/checks.csv'); put(pd.DataFrame(ev, columns=['star', 'threshold', 'over', 'periodic', 'start', 'end', 'depth', 'nights', 'base', 'scatter', 'quarter']).round(3), W + '/checks_events.csv')
    # CHOICE: a star counts as found only if it is not set aside as periodic, because that is what the survey itself would count
    q = R[R.testable & R.scored]; g = q.assign(ok=q.found & ~q.periodic).groupby('star')[['ok', 'found']].any(); n, k = len(g), int(g.ok.sum()); good = bool(n >= 4 and k >= .75 * n)
    json.dump(dict(made_utc=now(), threshold_sha256=j['sha256'], testable=n, found=k, found_ignoring_periodic_rule=int(g.found.sum()), passed=good), open(CHECKS, 'w'), indent=1); print(R.round(2).to_string(index=False)); print(f'found {k} of {n} testable stars ({int(g.found.sum())} if the periodic rule is ignored):', 'PASS' if good else 'FAIL')

# ---------- 3. inject ----------
def plant(job):
    code, amp, reps = job; low = shortest(amp); t = load(code)[1]; S = Star(t); y = np.floor(t.night.drop_duplicates().map(lambda v: 2000 + (v - 2451545) / fade.YR)); watched = int((y.value_counts() >= 2).sum()); r = rng(code, 2); rows = []; yr = S.t.year.values
    for D in DEPTHS:
        for L in YEARS:
            for _ in range(reps):
                a = r.uniform(SPAN[0], SPAN[1] - L); b = a + L; i = (yr >= a) & (yr <= b); m = S.mag + D * i; idx = np.flatnonzero(~(i & (m > S.limit))); e = S.events(idx, m[idx], 1, low); hit = [x for x in e if overlaps(x, a, b)]
                if not hit: rows.append([code, D, L, round(a, 3), 0, 0, 0, watched]); continue
                x = max(hit, key=lambda x: x['depth']); rows.append([code, D, L, round(a, 3), round(x['depth'], 4), int(fade.periodic(e)), int(color_ok(x['depth'], *color_depth(S, x['start'], x['end'], (idx, m[idx])))), watched])
    return code, rows
PC = ['code', 'depth', 'years', 'start', 'found_depth', 'periodic', 'color_ok', 'watched']
def planted(j, s, a):
    d = resume('inject', f"{j['inputs_sha256']}{SEED}{a.reps}", PC, plant, [(c, m, a.reps) for c, m in zip(s.code, s.amp)], a.jobs, lambda q: q[0]); d[PC[1:]] = d[PC[1:]].astype(float); return d.merge(s[['code', 'group']], on='code')
def caught(d, T):
    """CHOICE: planted fades go through the same periodic, second-camera and color-term rules as real events, so the catch rate describes the events that are counted"""
    over = d.found_depth >= d.group.map(lambda g: T[GROUPS[g]]); return over & (d.periodic == 0), over & (d.periodic == 0) & (d.color_ok == 1)
def inject(a):
    j, s = ready(); d = planted(j, s, a); out = []; who = {p: set(s.code[i]) for p, i in members(s).items()}
    for which in MIXES:
        raw, full = caught(d, j['thresholds'][which]['fade']); q = d.assign(before_color=raw, catch=full)
        for l in POPS:
            for g in [0, 1, 2, None]:
                x = q[q.code.isin(who[l]) & ((q.group == g) | (g is None))]
                if not len(x): continue
                v = x.groupby(['depth', 'years']).agg(stars=('code', 'nunique'), tries=('catch', 'size'), catch=('catch', 'mean'), catch_before_color_rule=('before_color', 'mean')).reset_index(); v['summed_catch'] = v.catch * v.stars; v.insert(0, 'group', GROUPS[g] if g is not None else 'all'); v.insert(0, 'sample', l); v.insert(0, 'mix', which); out.append(v)
    o = pd.concat(out); put(o.round(4), W + '/catch.csv'); print('catch rate, main mix'); print(o[o.mix == 'main'].pivot_table(index=['sample', 'group', 'depth'], columns='years', values='catch').round(2).to_string())

# ---------- 4. search ----------
KEEP = ['start', 'end', 'depth', 'nights', 'base', 'scatter', 'quarter']; EC = ['code', 'what', 'periodic', *KEEP, 'depth_color03', 'nights_color03', 'color_ok']
def look(job):
    code, amp, floor, bright = job; mind = shortest(amp); raw, t = load(code); S = Star(t); every = np.arange(len(S.t)); rows = []
    def add(what, X, e, low, sign=1):
        p = int(fade.periodic(e))
        for x in e:
            if x['depth'] >= low: d, n = color_depth(X, x['start'], x['end'], sign=sign); rows.append([code, what, p, *[round(x[k], 4) for k in KEEP], round(d, 4), n, int(color_ok(x['depth'], d, n))])
    add('fade', S, S.events(every, S.mag, 1, mind), floor); add('brightening', S, S.events(every, S.mag, -1, mind), bright, -1)
    if not rows or not any(r[1] == 'fade' for r in rows):   # plan: fades seen only with flagged detections put back are listed, not counted
        F = Star(raw[raw.mag.notna() & ~raw.meteor.astype(bool) & (raw.offset_arcsec <= 15) & raw.c14.astype(bool) & raw.c15.astype(bool) & ~raw.wrong_date.astype(bool)]); add('flagged', F, F.events(np.arange(len(F.t)), F.mag, 1, mind), floor)
    return code, rows
def plot(name, S, x, path):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    z = S.nights(np.arange(len(S.t)), S.mag); y = 2000 + (z[0] - 2451545) / fade.YR; i = (y >= x.start - .003) & (y <= x.end + .003); fig, ax = plt.subplots(2, 1, figsize=(10, 7), constrained_layout=True)
    for k, p in enumerate(ax):
        p.axvspan(x.start, x.end, color='#e8e8e8', lw=0, zorder=0); p.axhline(x.base, color='#555555', lw=1); p.plot(y[~i], z[1][~i], '.', color='#777777', ms=5, label='other nights'); p.plot(y[i], z[1][i], 'o', color='#c0392b', ms=4, label='nights in the event'); p.invert_yaxis(); p.set_ylabel('blue magnitude'); p.spines[['top', 'right']].set_visible(False)
    pad = max(3, 1.5 * (x.end - x.start)); ax[1].set_xlim(x.start - pad, x.end + pad); near = S.limit < 90; ax[1].plot(S.t.year[near], S.limit[near], 'v', color='#9bbcd6', ms=3, label='plate limit', zorder=1); ax[0].set_title(name, loc='left'); ax[1].set_xlabel('year'); ax[1].legend(frameon=False, fontsize=8); fig.savefig(path, dpi=110); plt.close(fig)
def search(a):
    j, s = ready()
    if not os.path.exists(CHECKS): stop('run checks first')
    c = json.load(open(CHECKS))
    if c['threshold_sha256'] != j['sha256']: stop('the checks were run with another threshold')
    if not c['passed']: stop('the checks failed, so by the plan the method has failed; no search')
    T = {w: {n: [j['thresholds'][w][n][g] for g in GROUPS] for n in SIGNS} for w in MIXES}; low = {n: [min(T[w][n][g] for w in MIXES) for g in range(3)] for n in SIGNS}
    d = resume('search', j['sha256'], EC, look, [(q.code, q.amp, low['fade'][q.group], low['brightening'][q.group]) for q in s.itertuples()], a.jobs, lambda q: q[0]); d[EC[2:]] = d[EC[2:]].astype(float); d = d.merge(s, on='code'); d['years'] = d.end - d.start; d['long'] = d.years >= LONG
    for w in MIXES: d['counted_' + w] = (d.depth >= [T[w]['brightening' if q == 'brightening' else 'fade'][g] for q, g in zip(d.what, d.group)]) & (d.periodic == 0) & (d.color_ok == 1)
    d['group'] = d.group.map(dict(enumerate(GROUPS))); put(d[(d.periodic == 1) & (d.what == 'fade')].drop(columns='what'), W + '/set_aside_key.csv'); put(d[d.what == 'brightening'].drop(columns='what'), W + '/brightenings_key.csv'); put(d[d.what == 'flagged'].drop(columns=['what', *COUNTED]), W + '/flagged_key.csv')
    e = d[d.what == 'fade'].sort_values(['code', 'start']); e = e.iloc[np.random.default_rng(SEED).permutation(len(e))].reset_index(drop=True); e.insert(0, 'event', [f'E{i:04d}' for i in range(1, len(e) + 1)])
    os.makedirs(W + '/events', exist_ok=True); [os.remove(f'{W}/events/{f}') for f in os.listdir(W + '/events') if f.startswith('E') and f.endswith('.png')]; P = []
    for x in e.itertuples():
        S = Star(load(x.code)[1]); plot(x.event, S, x, f'{W}/events/{x.event}.png'); y = S.t; y = y[y.year.between(x.start - .003, x.end + .003)]; P.append(y[['jd', 'year', 'series', 'plate', 'color_term', 'mag', 'limit']].assign(event=x.event))
    blind = e[['event', *KEEP, 'years', 'long', 'periodic', 'depth_color03', 'nights_color03', 'color_ok']].round(3); put(blind, W + '/events.csv'); put(e[['event', 'code', 'label', 'tier', 'set', 'amp', 'group', *COUNTED]], W + '/events_key.csv')
    put(pd.concat(P)[['event', 'jd', 'year', 'series', 'plate', 'color_term', 'mag', 'limit']] if P else pd.DataFrame(columns=['event', 'jd', 'year', 'series', 'plate', 'color_term', 'mag', 'limit']), W + '/events_plates.csv')
    print(f"{len(s)} stars searched; {len(e)} events listed, {int(e.periodic.sum())} set aside as periodic, {int(((e.color_ok == 0) & (e.periodic == 0)).sum())} fail the color-term rerun, {int(e.counted_main.sum())} left on {e[e.counted_main].code.nunique()} stars. Sample labels are only in the *_key.csv files.")

# ---------- 5. rates ----------
def limits(k, C):
    """exact Poisson 95% limits on a rate: two-sided, and the one-sided upper limit"""
    if C <= 0: return np.nan, np.nan, np.nan
    return stats.chi2.ppf(.025, 2 * k) / 2 / C if k else 0., stats.chi2.ppf(.975, 2 * k + 2) / 2 / C, stats.chi2.ppf(.95, 2 * k + 2) / 2 / C
def tail(n, p, k):
    """chance that the dusty events, summed over groups with n[i] events and dusty share p[i], reach k"""
    d = np.ones(1)
    for a, b in zip(n, p): d = np.convolve(d, stats.binom.pmf(np.arange(a + 1), a, b))
    return float(min(1, d[max(k, 0):].sum()))
def reviewed(e, f):
    """CHOICE: reviews.csv has event,reviewer,verdict (real, unsure or artifact). An event is dropped if either reviewer says artifact; disagreements are written out."""
    r = pd.read_csv(f); r['verdict'] = r.verdict.str.strip().str.lower(); need = set(e.event[e[COUNTED].any(axis=1)]); w = r.pivot(index='event', columns='reviewer', values='verdict')
    if not set(r.verdict.dropna()) <= {'real', 'unsure', 'artifact'}: stop('verdicts must be real, unsure or artifact')
    if w.shape[1] < 2 or not need <= set(w.dropna().index): stop('every counted event needs a verdict from two reviewers')
    put(w[w.nunique(axis=1) > 1].reset_index(), W + '/review_disagreements.csv'); return e[~e.event.isin(w.index[(w == 'artifact').any(axis=1)])]
def rates(a):
    if bool(a.reviews) == a.unreviewed: stop('give --reviews FILE, or --unreviewed for a provisional result')
    j, s = ready()
    if not os.path.exists(W + '/events_key.csv'): stop('run search first')
    e = pd.read_csv(W + '/events_key.csv').merge(pd.read_csv(W + '/events.csv')[['event', 'depth', 'long']], on='event'); e = reviewed(e, a.reviews) if a.reviews else e
    d = planted(j, s, a); d['watched'] = d.watched.astype(int); X = pd.DataFrame(j['expected']); X = X[X.direction == 'fade'].set_index(['mix', 'sample', 'group']); R, B = [], []; watched = d.groupby('code').watched.first(); who = {p: set(s.code[i]) for p, i in members(s).items()}
    for w in MIXES:
        d['catch'] = caught(d, j['thresholds'][w]['fade'])[1].astype(float); ev = e[e['counted_' + w]].sort_values('depth', ascending=False)
        for kind, yrs in (('all', YEARS), ('under 10 years', [y for y in YEARS if y < LONG]), ('10 years or more', [y for y in YEARS if y >= LONG])):
            u = ev if kind == 'all' else ev[ev.long == (kind[0] == '1')]; u = u.drop_duplicates('code')                 # a star counts once
            for D in DEPTHS:
                per = d[(d.depth == D) & d.years.isin(yrs)].groupby(['group', 'code']).catch.agg(['mean', 'size']); per['var'] = per['mean'].groupby(level=0).transform('mean').pipe(lambda m: m * (1 - m)) / per['size']; per = per.reset_index()
                def cell(l, g):
                    q = per[per.code.isin(who[l]) & ((per.group == g) | (g is None))]; v = u[u.code.isin(who[l]) & ((u.group == (GROUPS[g] if g is not None else '')) | (g is None))]; key = (w, l, GROUPS[g] if g is not None else 'all'); f = 0. if key not in X.index else X.loc[key, 'expected'] if kind == 'all' else X.loc[key, 'expected_10yr_plus'] if kind[0] == '1' else X.loc[key, 'expected'] - X.loc[key, 'expected_10yr_plus']
                    return len(q), len(v), float(q['mean'].sum()), float(np.sqrt(q['var'].sum())), float(f), float((q['mean'] * q.code.map(watched)).sum())
                for l in POPS:
                    for g in [0, 1, 2, None]:
                        n, k, C, se, f, Y = cell(l, g)
                        if n: R.append((w, kind, D, l, GROUPS[g] if g is not None else 'all', n, k, C, se, f, k / C if C else np.nan, *limits(k, C), Y, *[1000 * v for v in ((k / Y if Y else np.nan), *limits(k, Y))]))
                # README fix 4: each dusty star that has a partner against its own partners. CHOICE: a star's catch rate from its few planted fades is steadied by 2 tries' worth of its scatter group's mean,
                # so that no star has a catch rate of exactly zero
                c = per.assign(m=per.groupby('group')['mean'].transform('mean').clip(lower=.005)); c = ((c['mean'] * c['size'] + 2 * c.m) / (c['size'] + 2)).set_axis(c.code); hitstars = set(u.code)
                for test, (one, two) in TESTS.items():
                    q = s[s.code.isin(who[one] | who[two])]
                    if not len(q): continue
                    q = q.assign(c=q.code.map(c), hit=q.code.isin(hitstars), dusty=q.tier == 'D'); g = pd.DataFrame(dict(n=q.groupby('set').hit.sum(), k=q[q.dusty].groupby('set').hit.sum(), p=q[q.dusty].groupby('set').c.sum() / q.groupby('set').c.sum())); n, p, k = g.n.tolist(), g.p.tolist(), int(g.k.sum()); left = g.k.tolist()
                    false = cell(one, None)[4]; cut = min(int(np.ceil(false - 1e-9)), k); p0 = tail(n, p, k); p1 = p0; n1 = list(n)
                    for x in range(1, cut + 1):         # false events are removed at their worst: expected number among these dusty stars, rounded up, each taken where it raises p most
                        p1, z = max((tail(n1[:z] + [n1[z] - 1] + n1[z + 1:], p, k - x), z) for z in range(len(n)) if left[z] > 0); n1[z] -= 1; left[z] -= 1
                    N = sum(n); B.append((test, w, kind, D, len(g), int(q.dusty.sum()), int((~q.dusty).sum()), k, N - k, float(np.dot(n, p)) / N if N else np.nan, p0, false, cut, p1))
    R = pd.DataFrame(R, columns=['mix', 'duration', 'planted_mag', 'sample', 'group', 'stars', 'stars_with_event', 'summed_catch', 'summed_catch_error', 'expected_false', 'rate', 'low95', 'high95', 'upper95_one_sided', 'star_years_watched', 'per_1000_star_years', 'low95_sy', 'high95_sy', 'upper95_sy']); B = pd.DataFrame(B, columns=['test', 'mix', 'duration', 'planted_mag', 'sets', 'dusty_stars', 'plain_stars', 'dusty', 'plain', 'dusty_share_expected', 'p', 'expected_false_dusty', 'false_removed', 'p_after_removal'])
    put(R.round(5), W + '/rates.csv'); put(B.round(6), W + '/test.csv'); main = lambda x: x[(x.mix == 'main') & (x.planted_mag == PRIMARY)].drop(columns=['mix', 'planted_mag'])
    print('REVIEWED' if a.reviews else 'PROVISIONAL, not reviewed', '| rates for the catch rate of 1 mag fades, main mix; the rest is in rates.csv and test.csv'); print(main(R).round(4).to_string(index=False)); print(main(B).round(4).to_string(index=False))
    m = members(s); share = m['dusty with A partner'].sum() / max(m['dusty'].sum(), 1); print(f"{share:.0%} of dusty stars have a tier A partner;", 'under 70%, so nothing in the test of tiers A and B together may be credited to dust' if share < .7 else 'at least 70%')
    for test in TESTS:
        q = B[(B.test == test) & (B.mix == 'main') & (B.planted_mag == PRIMARY) & (B.duration == 'all')]
        if not len(q): print(test, 'comparison: no stars, not tested'); continue
        q = q.iloc[0]; print(f'{test} comparison, "dusty giants fade more":', 'supported' if q.p < .01 and q.p_after_removal < .01 else 'not supported', f'({q.dusty} dusty and {q.plain} plain stars; p {q.p:.4g}, after removing expected false events {q.p_after_removal:.4g}; needs under 0.01 for both)')

def selftest(a):
    """fast night-making against fade.run, on made-up curves at the sample stars' dates; no real magnitudes are searched"""
    s = samples(); r = np.random.default_rng(1); bad = hit = 0; c = r.choice(s.code, min(100, len(s)), replace=False)
    for code in c:
        t = load(code)[1]
        if len(t) < 20: continue
        S = Star(t); u = fade.remake(S.t, fade.pulsator('semiregular', S.jd, .05, r) + np.where(S.t.year.between(1930, 1938), 1.2, 0), t.mag.median(), r); x = fade.run(u, many=True); y = S.events(u.index.values, u.mag.values); hit += bool(x); bad += len(x) != len(y) or any(abs(p[k] - q[k]) > 1e-6 for p, q in zip(x, y) for k in KEEP)
    print(f'fast copy against fade.run: {len(c) - bad} of {len(c)} agree, {hit} had an event'); assert not bad
if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__); q = p.add_subparsers(dest='cmd', required=True)
    for n, f in (('ratio', ratio), ('threshold', threshold), ('checks', checks), ('inject', inject), ('search', search), ('rates', rates), ('selftest', selftest)):
        c = q.add_parser(n); c.set_defaults(fn=f); c.add_argument('--jobs', type=int, default=1, help='processes, 1 or 2')
        if n == 'threshold': c.add_argument('--lock', action='store_true'); c.add_argument('--curves', type=int, default=2500, help='least curves per type in each sample and scatter group'); c.add_argument('--lsp-curves', type=int, default=10000, help='the same for the long secondary type, which makes nearly all false events')
        if n in ('inject', 'rates'): c.add_argument('--reps', type=int, default=10, help='planted fades per star, depth and duration; use the same for inject and rates')
        if n == 'rates': c.add_argument('--reviews'); c.add_argument('--unreviewed', action='store_true')
    a = p.parse_args(); a.fn(a)
