"""Analysis of the ASAS-SN light curve of the Indus star against the
pre-registered outcome rows in plan.md.

Reads data/asassn_lc.csv (Sky Patrol V3, star 154907731): g band 2017 on,
V band 2014-2018 era. Robust statistics throughout: medians, percentile
ranges, phase bin medians.
"""
import os
import numpy as np
import pandas as pd

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(H, 'data', 'asassn_lc.csv'), comment='#')
df = df[(df['detected'] == 1) & (df['mag_err'] < 0.15) & (df['mag'] < 90)]
print('usable points:', len(df))
for band, d in df.groupby('band'):
    yrs = (d['bjd'] - 2451545.0) / 365.25 + 2000.0
    print(f"{band}: n={len(d)}  BJD {d['bjd'].min():.0f}..{d['bjd'].max():.0f} "
          f"(~{yrs.min():.1f}..{yrs.max():.1f})  median mag {d['mag'].median():.3f}  "
          f"p5 {d['mag'].quantile(0.05):.3f}  p95 {d['mag'].quantile(0.95):.3f}")

P1 = 108.4   # ASAS-SN / Gaia LPV period
P2 = 216.8   # twice it: alternating minima would appear here

def folded(d, period, nbins=20):
    ph = ((d['bjd'] - d['bjd'].min()) % period) / period
    bins = np.clip((ph * nbins).astype(int), 0, nbins - 1)
    med = pd.Series(d['mag'].values).groupby(bins.values).median()
    return med

for band, d in df.groupby('band'):
    for P in (P1, P2):
        med = folded(d, P)
        print(f'{band} fold P={P}: bin medians min {med.min():.3f} max {med.max():.3f} '
              f'-> robust peak-to-peak {med.max() - med.min():.3f} mag')
    # alternation: fold at 2P, compare the two minima halves
    med2 = folded(d, P2, nbins=20)
    first = med2.iloc[:10]; second = med2.iloc[10:]
    print(f'{band} 216d halves: deepest bin first half {first.max():.3f}, second half '
          f'{second.max():.3f}, difference {abs(first.max() - second.max()):.3f} mag')

# seasonal medians (200 d bins) per band: long waves and mean drift
for band, d in df.groupby('band'):
    b = ((d['bjd'] - d['bjd'].min()) // 200).astype(int)
    s = d.groupby(b)['mag'].median()
    cnt = d.groupby(b).size()
    print(f'{band} seasonal medians (200 d bins), n bins {len(s)}:')
    for (bb, v), n in zip(s.items(), cnt):
        yr = 2000 + ((d['bjd'].min() + bb * 200) - 2451545.0) / 365.25
        print(f'   ~{yr:7.2f}  median {v:7.3f}  n={n}')
    print(f'{band} seasonal median range: {s.max() - s.min():.3f} mag; '
          f'first-to-last drift: {s.iloc[-1] - s.iloc[0]:+.3f} mag')

# fade search: subtract the 108.4 d folded model (per band), look for sustained
# faint excursions at least 0.8 mag below the model
for band, d in df.groupby('band'):
    med = folded(d, P1, nbins=20)
    ph = ((d['bjd'] - d['bjd'].min()) % P1) / P1
    bins = np.clip((ph * 20).astype(int), 0, 19)
    model = med.iloc[bins.values].values
    resid = d['mag'].values - model
    faint = resid > 0.8
    print(f'{band}: points >0.8 mag fainter than pulsation model: {faint.sum()} of {len(d)}')
    if faint.sum():
        idx = np.where(faint)[0]
        print('   at BJD:', [f'{d["bjd"].values[i]:.0f} (resid {resid[i]:+.2f})' for i in idx[:10]])
