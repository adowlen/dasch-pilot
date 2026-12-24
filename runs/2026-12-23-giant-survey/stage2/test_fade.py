"""Tests on made-up curves placed at the plate dates of stars from earlier, finished searches (never survey stars)."""
import glob, gzip, io, json, os, sys, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fade, measure
YR = 365.25; r = np.random.default_rng(1)
def brute(jd, m, ser):
    n = len(jd); best = (-1, 0)
    for i in range(5, n - 9):
        for j in range(i + 4, n - 5):
            d = jd[j] - jd[i]
            if d > fade.MAXD: break
            I = m[i:j + 1]; O = np.r_[m[:i], m[j + 1:]]
            if d < fade.MIND or len(O) < 10 or bin(int(np.bitwise_or.reduce(ser[i:j + 1]))).count('1') < 2: continue
            B = np.median(O); q = np.median(np.sort(I)[:(len(I) + 3) // 4])
            if np.median(I) - B >= .5 and abs(np.median(m[i - 5:i]) - B) <= .25 and abs(np.median(m[j + 1:j + 6]) - B) <= .25 and q - B >= .25 and np.median(I) - B >= 3 * 1.4826 * np.median(abs(O - B)): best = max(best, (np.median(I) - B, len(I)))
    return best
bad = hit = 0
for k in range(150):
    n = 90; jd = np.sort(r.uniform(0, 60 * YR, n)) + 2415000; m = 12 + r.normal(0, r.uniform(.05, .3), n).round(2); a = r.uniform(5, 40) * YR + 2415000; w = (jd > a) & (jd < a + r.uniform(1, 20) * YR); m[w] += r.uniform(0, 2); ser = np.uint64(1) << r.integers(0, 3, n).astype(np.uint64)
    b = brute(jd, m, ser); e = fade.search(jd, m, ser); got = (e[0]['depth'], e[0]['nights']) if e else (-1, 0); hit += b[0] > 0; bad += abs(b[0] - got[0]) > 1e-9 or b[1] != got[1]
print(f'exact search against a plain slow version: {150 - bad} of 150 agree, {hit} had a fade'); assert bad == 0
fs = sorted(glob.glob(sys.argv[1] + '/*')); T = []; NE = measure.NEED
for f in r.permutation(fs):
    raw = json.load(gzip.open(f)); x = pd.read_csv(io.StringIO('\n'.join(raw)), usecols=NE, dtype={'series': str})
    if len(x) < 100: continue
    t = measure.table(x, x.ra_deg.median(), x.dec_deg.median(), {}, (set(), {}, {})); t = t[t.pass_std & t.c14]
    if len(t) > 100: T.append(t)
    if len(T) == 120: break
print('stand-in stars', len(T), 'median nights', int(np.median([t.night.nunique() for t in T])))
t0 = time.time(); N = 10; rows = []
for kind in fade.KINDS:
    for t in T:
        for _ in range(N // 2):
            g = np.exp(r.uniform(np.log(.01), np.log(.25))); e = fade.run(fade.remake(t, fade.pulsator(kind, t.jd.values, g, r), t.mag.median(), r)); rows.append((kind, g, e[0]['depth'] if e else 0))
s = pd.DataFrame(rows, columns=['kind', 'g', 'depth']); s['size'] = pd.cut(s.g, [0, .03, .08, .15, 1], labels=['<0.03', '0.03-0.08', '0.08-0.15', '>0.15'])
print('share of made-up pulsators with a false fade of 0.5 mag or more'); print(s.assign(f=s.depth >= .5).pivot_table(index='kind', columns='size', values='f', observed=False).round(3)); print('time per curve', round((time.time() - t0) / len(s), 4), 's')
rows = []
for d in (.5, 1, 2):
    for L in (.5, 1, 3, 8, 15):
        for t in T:
            a = r.uniform(1900, 1985 - L); y = fade.pulsator('semiregular', t.jd.values, .03, r) + np.where(t.year.between(a, a + L), d, 0); u = fade.remake(t, y, t.mag.median(), r); e = fade.run(u); rows.append((d, L, any(q['start'] < a + L and q['end'] > a for q in e)))
print('share of planted fades found, by depth (rows) and years (columns)'); print(pd.DataFrame(rows, columns=['depth', 'years', 'found']).pivot_table(index='depth', columns='years', values='found').round(2))
