"""Scores version 4 on the final test, once. Usage: score.py EVENTS.csv  (columns code,start,end; decimal years; one row per fade the search would count in the survey, nothing it sets aside).
A star with no row counts as 'nothing reported'. The pass mark is fixed in plan.md and repeated here; hashes.json covers this file, the key and every table."""
import json, sys, hashlib, os, pandas as pd
PASS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pass_mark.json')))
def hit(events, fades):
    """The target fade is found if a reported fade shares 90 days or more with it, and at least half of the reported fade's length falls inside the star's planted fades, each widened by half a year."""
    w = [f for f in fades if f['target']][0]
    for a, b in events:
        n, m = 0, max(b - a, .01)
        for f in fades: n += max(0, min(b, f['end'] + .5) - max(a, f['start'] - .5))
        if min(b, w['end']) - max(a, w['start']) >= 90 / 365.25 and n / m >= .5: return True
    return False
def score(key, ev):
    E = {c: list(zip(g.start, g.end)) for c, g in ev.groupby('code')}; r = []
    for q in key.itertuples(): e = E.get(q.code, []); r.append(dict(code=q.code, kind=q.kind, group=q.group, reported=len(e), result=hit(e, json.loads(q.fades)) if q.kind == 'planted' else bool(e)))
    return pd.DataFrame(r)
def verdict(R):
    n = {k: int(R[R.kind == k].result.sum()) for k in ('planted', 'clean', 'trap')}; ok = n['planted'] >= PASS['planted_found_at_least'] and n['clean'] <= PASS['clean_reported_at_most'] and n['trap'] <= PASS['trap_reported_at_most']; return n, ok
if __name__ == '__main__':
    d = os.path.dirname(os.path.abspath(__file__)); H = json.load(open(d + '/hashes.json'))['files']; bad = [f for f, h in H.items() if hashlib.sha256(open(os.path.join(d, f), 'rb').read()).hexdigest() != h]
    if bad: sys.exit(f'changed since the hashes were made: {bad[:5]}')
    out = d + '/verdict.json'
    if os.path.exists(out): sys.exit('a verdict already exists: one try only')
    key = pd.read_csv(d + '/key.csv'); ev = pd.read_csv(sys.argv[1]); un = set(ev.code) - set(key.code)
    if un: sys.exit(f'unknown codes: {sorted(un)[:5]}')
    R = score(key, ev); n, ok = verdict(R); json.dump(dict(counts=n, of=key.kind.value_counts().to_dict(), pass_mark=PASS, passed=bool(ok), events_sha256=hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest()), open(out, 'w'), indent=1); R.to_csv(d + '/result.csv', index=False)
    print(R.groupby(['kind', 'group']).result.agg(['sum', 'size']).to_string()); print(n, 'PASS' if ok else 'FAIL')
