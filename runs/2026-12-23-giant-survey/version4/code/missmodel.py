"""How often a normal star is missed though its neighbors are seen (design item 4), from the finished stand-ins made by standins.py.  python3 missmodel.py [--rules]
The rules below were written, and saved to model/rules.txt with the time, before the model was built and before its effect on false alarms or catches was seen."""
import json, multiprocessing as mp, os, pickle, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import conf, fade4
from conf import STAND, MODEL
EDGES = [.7, .8, .9, 1, 1.2, 1.5, 2, 3, 5]
FLOOR, LEFT_OUT, THIN_MISSES, THIN_STARS, PULL = .01, .10, 100, 30, 20
RULES = f"""Rules for the miss model of version 4, settling review findings R6, R10 and R11.

Counting. One line per star and plate: a vetted plate whose limit is at least 0.7 mag fainter than the star's normal level. Missed means no row of the plate shows the star. If a plate has several rows, the smallest margin is used.
Stand-ins missed on {LEFT_OUT:.0%} or more of their vetted plates are left out (design item 4).

R6, floor. The floor stays at {FLOOR}, because design item 4 fixes it. It is not a measured rate of the deepest plates; it allows for what the counts can't show: misses of one star bunch in time and differ from star to star,
while the chance rule adds up nights as if they were independent. The model file publishes, for each bin, the measured rate and the rate that half a miss over the bin's plates would give, and the share of stand-ins whose own
rate on plates with a margin of 2 mag or more is above {FLOOR}, so that a reader can judge the choice.

R10, thin bins. Each column (all neighbors seen; not all seen) is read from the deepest margin to the shallowest. A bin is joined to the next shallower one until the group holds at least {THIN_MISSES} misses from at least {THIN_STARS} different
stars. A remainder at the shallow end joins the last full group. Every bin of a group gets the group's rate, misses over plates. A rate from {THIN_MISSES} misses is known to about 10%, so nothing further is smoothed, and a rise that remains
is taken as real.

R11, cameras. A camera's factor is (misses + {PULL}) / (expected + {PULL}), where expected adds up the table's rates over the camera's plates. This pulls a camera with few expected misses toward 1. A camera never seen in the stand-ins gets 1.
"""
def rows(n):
    d = pickle.load(open(f'{STAND}/{n}.pkl', 'rb')); s = fade4.Star(d['usable'], [REC(x) for x in NBL[n]]); z = s.level(s.mag)
    if z is None: return n, None
    det, miss, x, lim, normal, deep, _, _ = z; q = np.flatnonzero((det | miss) & deep & s.vet)
    if not len(q): return n, None
    u, k = np.unique(s.pid[q], return_inverse=True); seen = np.bincount(k, det[q], len(u)) > 0; mg = np.full(len(u), np.inf); np.minimum.at(mg, k, lim[q] - normal); f = np.zeros(len(u), bool); f[k] = s.full[q]; c = np.empty(len(u), object); c[k] = s.name[s.cam[q]]
    return n, (np.clip(np.searchsorted(EDGES, mg, 'right') - 1, 0, len(EDGES) - 1), f, c, ~seen, mg >= 2)
_r = {}
def REC(n):
    if n not in _r:
        if len(_r) > 3000: _r.clear()
        _r[n] = pickle.load(open(f'{STAND}/{n}.pkl', 'rb'))['rec']
    return _r[n]
def merge(plates, misses, stars):
    """R10. stars[b]: set of stars missed in bin b"""
    G, g = [], []
    for b in range(len(plates) - 1, -1, -1):
        g.append(b)
        if misses[g].sum() >= THIN_MISSES and len(set().union(*[stars[i] for i in g])) >= THIN_STARS: G.append(g); g = []
    if g: G = G[:-1] + [G[-1] + g] if G else [g]
    rate = np.zeros(len(plates))
    for g in G: rate[g] = misses[g].sum() / max(plates[g].sum(), 1)
    return rate, [sorted(g) for g in G[::-1]]
def build(D):
    """D: {star: rows()}. Returns the model as a dict."""
    out = {n for n, d in D.items() if d[3].mean() >= LEFT_OUT}; use = [n for n in D if n not in out]
    I = np.concatenate([np.full(len(D[n][0]), i) for i, n in enumerate(use)]); b, f, c, m, deep = (np.concatenate([D[n][k] for n in use]) for k in range(5)); c = c.astype(str); nb = len(EDGES); col = {}; rate = np.zeros(len(b))
    for name, sel in (('all_seen', f), ('not_all_seen', ~f)):
        pl, ms = np.bincount(b[sel], minlength=nb), np.bincount(b[sel & m], minlength=nb); st = [set(I[sel & m & (b == k)]) for k in range(nb)]; r, G = merge(pl, ms, st); rate[sel] = r[b[sel]]
        col[name] = dict(rate=r, plates=pl, misses=ms, stars=[len(x) for x in st], groups=[[EDGES[k] for k in g] for g in G], raw=np.round(ms / np.maximum(pl, 1), 6), half=np.round(.5 / np.maximum(pl, 1), 8))
    cam = {}
    for k in np.unique(c): i = c == k; K, E = int(m[i].sum()), float(rate[i].sum()); cam[k] = dict(plates=int(i.sum()), misses=K, expected=round(E, 2), raw=round(K / E, 3) if E else None, factor=round((K + PULL) / (E + PULL), 4))
    dn, dk = np.bincount(I[deep], minlength=len(use)), np.bincount(I[deep & m], minlength=len(use)); w = dn >= 50; L = lambda v: v.tolist() if isinstance(v, np.ndarray) else v
    return dict(note='from finished stand-ins only, under the survey\'s row rules; rules in model/rules.txt', stars=len(use), stars_left_out=len(out), plates=int(len(b)), misses=int(m.sum()), margin_edges=EDGES, all_seen=[round(x, 6) for x in col['all_seen']['rate']], not_all_seen=[round(x, 6) for x in col['not_all_seen']['rate']],
        camera_factor={k: v['factor'] for k, v in cam.items()}, floor=FLOOR, bins={n: {k: L(v) for k, v in d.items() if k != 'rate'} for n, d in col.items()}, cameras=cam,
        deep_margin_2=dict(stars_with_50_plates=int(w.sum()), share_of_stars_missed_more_than_floor=round(float((dk[w] > FLOOR * dn[w]).mean()), 4), rate=round(float(dk.sum() / max(dn.sum(), 1)), 6)))
if __name__ == '__main__':
    conf.write(os.path.dirname(MODEL) + '/rules.txt', f'Written {conf.now()}\n\n{RULES}') if '--rules' in sys.argv else None
    if '--rules' in sys.argv: raise SystemExit
    if RULES not in open(os.path.dirname(MODEL) + '/rules.txt').read(): conf.stop('the rules differ from model/rules.txt')
    NBL = json.load(open(STAND + '/neighbors.json')); T = pd.read_csv(STAND + '/targets.csv')
    with mp.get_context('fork').Pool(2) as P: D = {n: d for n, d in P.map(rows, list(T.name), chunksize=40) if d is not None}
    j = build(D); j.update(made_utc=conf.now(), code_sha256=conf.code_hashes(), stand_sha256=conf.many([f'{STAND}/{f}' for f in os.listdir(STAND)]), rule_data_sha256=conf.rule_data_hashes()); conf.write(MODEL, json.dumps(j, indent=1)); print(json.dumps({k: v for k, v in j.items() if 'sha256' not in k and k != 'cameras'})); print(pd.DataFrame(j['cameras']).T.to_string())
