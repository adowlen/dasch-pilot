"""First pass on the WISE infrared record of the Indus star.

Inputs: data/neowise_singles.csv (NEOWISE-R single exposures, 2013 onward),
data/allwise_mep.csv (2010 WISE multiepoch photometry), data/allwise_catalog.csv.
Quality filter for single exposures: qual_frame > 0, saa_sep > 5, moon_masked = 0,
photometric error present and < 0.25 mag. Exposures are binned into visits
(clusters separated by > 60 days); per visit we report the median W1 and W2.
Also a Lomb-Scargle style check is out of scope here; this pass reports epoch
medians, the overall scatter, a linear trend, and the largest visit-to-visit jumps.
"""
import csv, math, os, statistics as st

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(H, 'data')

def fnum(x):
    try: return float(x)
    except Exception: return None

pts = []  # (mjd, w1, w2, src)
for r in csv.DictReader(open(os.path.join(DATA, 'allwise_mep.csv'))):
    w1, w2 = fnum(r['w1mpro_ep']), fnum(r['w2mpro_ep'])
    if w1 and w2: pts.append((fnum(r['mjd']), w1, w2, 'wise2010'))
n_raw = 0
for r in csv.DictReader(open(os.path.join(DATA, 'neowise_singles.csv'))):
    n_raw += 1
    if int(float(r['qual_frame'])) <= 0: continue
    if fnum(r['saa_sep']) is not None and fnum(r['saa_sep']) <= 5: continue
    if int(float(r['moon_masked'])) != 0: continue
    w1, w2 = fnum(r['w1mpro']), fnum(r['w2mpro'])
    e1, e2 = fnum(r['w1sigmpro']), fnum(r['w2sigmpro'])
    if not w1 or not w2 or not e1 or not e2 or e1 > 0.25 or e2 > 0.25: continue
    pts.append((fnum(r['mjd']), w1, w2, 'neowise'))
pts.sort()
print(f'NEOWISE singles: {n_raw} raw, {sum(1 for p in pts if p[3]=="neowise")} after quality filter; '
      f'WISE 2010 epochs: {sum(1 for p in pts if p[3]=="wise2010")}')

visits = []
for p in pts:
    if visits and p[0] - visits[-1][-1][0] <= 60: visits[-1].append(p)
    else: visits.append([p])
print(f'{len(visits)} visits')
rows = []
for v in visits:
    mjd = st.median(p[0] for p in v)
    w1 = st.median(p[1] for p in v); w2 = st.median(p[2] for p in v)
    s1 = st.pstdev([p[1] for p in v]) if len(v) > 1 else 0.0
    year = 2010 + (mjd - 55200) / 365.25  # rough calendar year from MJD
    rows.append((mjd, year, w1, w2, s1, len(v), v[0][3]))
    print(f'  MJD {mjd:9.2f} (~{year:7.2f})  W1 {w1:6.3f}  W2 {w2:6.3f}  W1-W2 {w1-w2:+.3f}  '
          f'within-visit sd(W1) {s1:.3f}  n={len(v)}  {v[0][3]}')

w1s = [r[2] for r in rows]; w2s = [r[3] for r in rows]
print(f'Visit medians: W1 range {min(w1s):.3f}..{max(w1s):.3f} (span {max(w1s)-min(w1s):.3f} mag), '
      f'W2 range {min(w2s):.3f}..{max(w2s):.3f} (span {max(w2s)-min(w2s):.3f})')
# linear trend in W1 vs time (least squares on visit medians)
xs = [r[0] for r in rows]; ys = w1s
xm, ym = st.mean(xs), st.mean(ys)
slope = sum((x - xm) * (y - ym) for x, y in zip(xs, ys)) / sum((x - xm) ** 2 for x in xs)
print(f'Linear trend in visit-median W1: {slope * 365.25:+.4f} mag per year')
jumps = [(abs(rows[i+1][2] - rows[i][2]), rows[i][1], rows[i+1][1]) for i in range(len(rows) - 1)]
jumps.sort(reverse=True)
print('Largest visit-to-visit W1 jumps:', [(f'{j:.3f}', f'{a:.1f}->{b:.1f}') for j, a, b in jumps[:3]])
cat = list(csv.DictReader(open(os.path.join(DATA, 'allwise_catalog.csv'))))[0]
print(f"AllWISE catalog: W1 {cat['w1mpro']}, W2 {cat['w2mpro']}, W3 {cat['w3mpro']}, W4 {cat['w4mpro']}; "
      f"2MASS K {cat['k_m_2mass']}; K-W4 = {float(cat['k_m_2mass']) - float(cat['w4mpro']):.2f}; "
      f"W1-W2 = {float(cat['w1mpro']) - float(cat['w2mpro']):+.3f}; W2-W3 = {float(cat['w2mpro']) - float(cat['w3mpro']):.3f}")
