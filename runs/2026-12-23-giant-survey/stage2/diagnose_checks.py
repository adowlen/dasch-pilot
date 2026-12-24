import sys; sys.path.insert(0,'WORK/giants/scripts'); import numpy as np, pandas as pd, fade
W='WORK/giants'; win={'TYC_2505-672-1':(1942.12,1945.57),'J0754':(1930,1940),'J0736':(1935,1950),'YZ_Cep':(1924.55,1941.97),'Z_UMi':(1940.02,1942.41)}
for s,(a,b) in win.items():
    t=pd.read_csv(f'{W}/tables/CHK_{s}.csv.gz',dtype={'series':str}); g=t[t.ok]; z=fade.zero(g); d=z.groupby('night').agg(year=('year','mean'),mag=('mag','median'),ns=('series','nunique')).reset_index().sort_values('year'); i=d.year.between(a,b); I=d[i]; O=d[~i]; B=O.mag.median(); sc=1.4826*(O.mag-B).abs().median(); q=np.sort(I.mag.values)[:(len(I)+3)//4]
    bf=d[d.year<a].tail(5); af=d[d.year>b].head(5); dep=I.mag.median()-B
    print(f"\n{s} {a}-{b}: normal {B:.2f}, scatter {sc:.2f}, depth {dep:.2f}, nights in {len(I)}, brightest quarter {np.median(q)-B:+.2f} (need +0.25), depth/scatter {dep/sc:.1f} (need 3), 5 before {bf.mag.median()-B:+.2f} at {bf.year.min():.2f}-{bf.year.max():.2f}, 5 after {af.mag.median()-B:+.2f} at {af.year.min():.2f}-{af.year.max():.2f} (need within 0.25)")
    all_=t[t.pass_std]; x=t[(t.year.between(a,b))]; print('  raw rows in window',len(x),'pass standard',int(x.pass_std.sum()),'ok',int(x.ok.sum()),'| magnitudes of rows failing cuts, median',round(x[~x.pass_std&x.mag.notna()].mag.median()-B,2) if (~x.pass_std&x.mag.notna()).any() else None)
    e=np.arange(1890,1991,5); print('  by 5 yr:',' '.join(f"{y}:{d.mag[d.year.between(y,y+5)].median()-B:+.2f}({d.year.between(y,y+5).sum()})" for y in e if d.year.between(y,y+5).sum()>2))
    if b-a<4: print('  by 0.5 yr:',' '.join(f"{y:.1f}:{d.mag[d.year.between(y,y+.5)].median()-B:+.2f}({d.year.between(y,y+.5).sum()})" for y in np.arange(a-1.5,b+1.5,.5) if d.year.between(y,y+.5).sum()))
