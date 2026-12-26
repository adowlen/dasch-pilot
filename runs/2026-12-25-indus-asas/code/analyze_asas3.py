import json, numpy as np
d = json.load(open('data/asas3_varchive_lc.json'))
c = d['columns']
t = np.array(c['bjd_tdb']); m = np.array(c['mag']); e = np.array(c['mag_err'])
g = np.array([str(x) for x in c['grade']])
print('grades:', {x: int((g == x).sum()) for x in np.unique(g)})
print(f'span BJD {t.min():.1f} .. {t.max():.1f}  ({(t.min()-2451545)/365.25+2000:.2f} .. {(t.max()-2451545)/365.25+2000:.2f}), n={len(t)}, median mag {np.median(m):.3f}, median err {np.median(e):.3f}')

def fold_stats(P, t, m, label):
    ph = (t % P) / P
    bins = np.linspace(0, 1, 11)
    meds = []
    for i in range(10):
        sel = (ph >= bins[i]) & (ph < bins[i+1])
        meds.append(np.median(m[sel]) if sel.sum() >= 3 else np.nan)
    meds = np.array(meds)
    print(f'{label} P={P}: phase-bin medians {np.round(meds,3)}  peak-to-peak {np.nanmax(meds)-np.nanmin(meds):.3f} mag')
    return bins, meds

bins, meds = fold_stats(108.4, t, m, 'ASAS-3')
fold_stats(216.8, t, m, 'ASAS-3')
# alternation at 216.8: phase in second half vs first half level
ph2 = (t % 216.8) / 216.8
print(f'216.8 halves: first {np.median(m[ph2<0.5]):.3f} (n={(ph2<0.5).sum()}), second {np.median(m[ph2>=0.5]):.3f} (n={(ph2>=0.5).sum()}), diff {abs(np.median(m[ph2<0.5])-np.median(m[ph2>=0.5])):.3f}')

# seasonal medians, 200 d bins
edges = np.arange(t.min(), t.max()+200, 200)
print('seasonal (200 d) medians:')
levels = []
for a, b in zip(edges[:-1], edges[1:]):
    sel = (t >= a) & (t < b)
    if sel.sum() >= 10:
        levels.append(np.median(m[sel]))
        print(f'  BJD {a:.0f}-{b:.0f} (yr {(a-2451545)/365.25+2000:.1f}): median {np.median(m[sel]):.3f}, n={sel.sum()}')
levels = np.array(levels)
print(f'seasonal span {levels.max()-levels.min():.3f} mag over {len(levels)} seasons')

# fade search: residual vs folded 108.4 d model
ph = (t % 108.4) / 108.4
centers = (bins[:-1] + bins[1:]) / 2
model = np.interp(ph, np.concatenate([centers-1, centers, centers+1]), np.concatenate([meds, meds, meds]))
resid = m - model
faint = resid > 0.8
print(f'points >0.8 mag below pulsation model: {faint.sum()}')
for ti, mi, ri in zip(t[faint], m[faint], resid[faint]):
    near = np.abs(t - ti) < 20
    print(f'  BJD {ti:.1f} (yr {(ti-2451545)/365.25+2000:.2f}) mag {mi:.2f} resid +{ri:.2f}; neighbours within 20 d: {near.sum()-1}, their resid median {np.median(resid[near & ~faint]) if (near & ~faint).sum() else float("nan"):.2f}')
