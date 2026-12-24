"""A slow, plain version of the search, written from design.md and the version 2 and 3 rules it keeps, for selftest.py only. No C, no shared code with fade4: it takes a measurement table and the neighbors' records
({plate: seen or not}, one per neighbor) and returns the events. Every candidate run is tried and judged on its own."""
import math
YR = 365.25
def median(v): v = sorted(v); n = len(v); return v[n // 2] if n % 2 else .5 * (v[n // 2 - 1] + v[n // 2])
def camera_shifts(det):
    """det: (jd, camera, mag) in date order. Overlap rule of stage2/README, 'corrected again'"""
    m = [d[2] for d in det]; cams = sorted({d[1] for d in det}); n = {c: sum(d[1] == c for d in det) for c in cams}; total = dict.fromkeys(cams, 0.)
    for _ in range(5):
        for c in sorted(cams, key=lambda c: (-n[c], c))[1:]:
            q = []
            for i, d in enumerate(det):
                if d[1] == c:
                    v = [m[k] for k, e in enumerate(det) if e[1] != c and abs(e[0] - d[0]) <= 200]
                    if len(v) >= 5: q.append(m[i] - median(v))
            if len(q) >= 20:
                s = median(q); total[c] += s; m = [x - s if d[1] == c else x for x, d in zip(m, det)]
    return total
def rate(model, margin, full, cam):
    e = model['margin_edges']; k = max([i for i in range(len(e)) if margin >= e[i]], default=0); return min(max((model['all_seen'] if full else model['not_all_seen'])[k] * model['camera_factor'].get(cam, 1.), model['floor']), .9)
def quiet_rate(cn, cam):
    """item 6. cn: two lists of camera-nights (camera, year, missed, expected), before and after the run"""
    def blocks(c):
        out, everything = [], []
        for side in cn:
            q = [x for x in side if c is None or x[0] == c]; everything += q; mine, cur = [], []
            for x in q:
                if cur and x[1] != cur[-1][1] and len(cur) >= 5: mine.append(cur); cur = []
                cur.append(x)
            if len(cur) >= 5: mine.append(cur)
            elif cur and mine: mine[-1] = mine[-1] + cur
            out += mine
        return out or ([everything] if everything else [])
    def middle(B):
        if not B: return 0.
        v = sorted((sum(x[2] - x[3] for x in b) / len(b), len(b)) for b in B); t = sum(w for _, w in v); s = 0
        for x, w in v:
            s += w
            if s > .5 * t + 1e-9: return max(x, 0.)
        return max(v[-1][0], 0.)
    B = blocks(cam); return middle(B) if len(B) >= 3 else middle(blocks(None))
def prepare(t, recs, model):
    """nights, camera-nights and the plates behind them"""
    rows = sorted(t.to_dict('records'), key=lambda r: r['jd']); shown = {(r['series'], r['plate']) for r in rows if not math.isnan(r['mag'])}; det, mis, rej, had = [], [], [], set()
    for r in rows:
        p = (r['series'], r['plate'])
        if r['ok']: det.append(r)
        elif not math.isnan(r['mag']):
            if not r['wrong_date']: rej.append(r)
        elif not math.isnan(r['limit']) and r['c14'] and r['c15'] and not r['meteor'] and not r['wrong_date'] and p not in shown and p not in had: had.add(p); mis.append(r)
    n = {}
    for r in det: n[r['series']] = n.get(r['series'], 0) + 1
    big = {c for c in n if n[c] >= 20}; det = [r for r in det if r['series'] in big]
    if len(det) < 20: return None
    sh = camera_shifts([(r['jd'], r['series'], r['mag']) for r in det]); val = lambda r: r['mag'] - sh.get(r['series'], 0.); lim = lambda r: r['limit'] - sh.get(r['series'], 0.); normal = median([val(r) for r in det])
    there = {r['night'] for r in rej if val(r) < normal + .7}
    def vouch(r):
        v = [x[(r['series'], r['plate'])] for x in recs if (r['series'], r['plate']) in x]; return len(v) >= 3 and sum(v) >= .8 * len(v) - 1e-9, sum(v) == len(v)
    deep = lambda r: not math.isnan(r['limit']) and lim(r) >= normal + .7
    mis = [r for r in mis if r['series'] in big and deep(r) and r['night'] not in there and vouch(r)[0]]; nights, cn = [], {}
    for k in sorted({r['night'] for r in det + mis}):
        a = [r for r in det if r['night'] == k]; b = a or [r for r in mis if r['night'] == k]; pl = [(r['series'], val(r) if a else lim(r)) for r in b]
        nights.append(dict(night=k, jd=sum(r['jd'] for r in b) / len(b), m=median([x for _, x in pl]), missing=not a, plates=pl))
    for r in det + mis:
        if deep(r) and vouch(r)[0]: c = cn.setdefault((r['night'], r['series']), [math.floor(r['year']), 0.]); c[1] = max(c[1], rate(model, lim(r) - normal, vouch(r)[1], r['series']))
    seen = {(r['night'], r['series']) for r in det}; return nights, [(k, c, y, k_ not in seen, e) for k_, (y, e) in sorted(cn.items()) for k, c in [k_]]
def judge(N, CN, i, j, G, mind=180):
    """the run of nights i to j, by every rule of items 5 to 7; None if it fails one"""
    inn, out = N[i:j + 1], N[:i] + N[j + 1:]; days = inn[-1]['jd'] - inn[0]['jd']
    if len(inn) < 5 or i < 5 or len(N) - 1 - j < 5 or not mind <= days <= 25 * YR or len({c for x in inn for c, _ in x['plates']}) < 2: return None
    B = median([x['m'] for x in out]); depth = median([x['m'] for x in inn]) - B
    if depth < .7 or abs(median([x['m'] for x in N[i - 5:i]]) - B) > .25 or abs(median([x['m'] for x in N[j + 1:j + 6]]) - B) > .25: return None
    if median(sorted(x['m'] for x in inn)[:math.ceil(len(inn) / 4)]) - B < .25 or depth < 3 * 1.4826 * median([abs(x['m'] - B) for x in out]): return None
    need = any(x['missing'] for x in inn) and 2 * sum(not x['missing'] and x['m'] - B >= .7 for x in inn) <= len(inn); pl = [p for x in inn for p in x['plates']]; n = {c: sum(q == c for q, _ in pl) for c, _ in pl}
    for c in n:
        if n[c] == max(n.values()):
            v = [m - B for q, m in pl if q != c]
            if not v or (need and sum(x >= .5 * depth for x in v) < 2) or median([m for q, m in pl if q != c]) - B < .5 * depth: return None
    level = None
    if need:
        a, b = inn[0]['night'], inn[-1]['night']; mine = [x for x in CN if a <= x[0] <= b]; rest = [[x[1:] for x in CN if x[0] < a], [x[1:] for x in CN if x[0] > b]]; K = sum(x[3] for x in mine); Q = {c: quiet_rate(rest, c) for c in {x[1] for x in mine}}; E = sum(min(x[4] + Q[x[1]], .95) for x in mine); level = K * math.log(K / E) - K + E if K > E else 0.
        if level < G: return None
    return dict(i=i, j=j, depth=depth, nights=len(inn), needs_missing=int(need), level=level)
def search(t, recs, model, G, mind=180):
    z = prepare(t, recs, model)
    if z is None: return []
    N, CN = z; R = [r for i in range(len(N)) for j in range(i + 4, len(N)) for r in [judge(N, CN, i, j, G, mind)] if r]; R.sort(key=lambda r: (-r['depth'], -r['nights'], r['i'])); out = []
    for r in R:
        if len(out) < 40 and all(r['j'] < x['i'] or r['i'] > x['j'] for x in out): out.append(dict(r, start=2000 + (N[r['i']]['jd'] - 2451545) / YR, end=2000 + (N[r['j']]['jd'] - 2451545) / YR))
    return out
