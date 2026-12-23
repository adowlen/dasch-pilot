"""Combine referee injections into the final tables."""
import glob,numpy as np,pandas as pd
O='AUDIT/'
X=pd.concat([pd.read_csv(f,dtype={'star':str}) for f in sorted(glob.glob(O+'my_injections_*.csv.gz'))],ignore_index=True)
S=pd.read_csv(O+'counted_stars.csv',dtype={'star':str}); S=S[~S.offset]; N=len(S)
I=pd.read_csv(O+'all_injections.csv',dtype={'star':str}); I=I[~I.excluded]; I['hit']=I.v2|I.missing
P=5952.0; m=X.groupby('model').hit.agg(['mean','size']); base=m['mean']['repo']; same=I[I.star.isin(X.star)].hit.mean(); print('project on the same stars',same,'referee rerun of the same method',base)
m['stars_effective']=P*m['mean']/base; m['UL_percent']=300/m.stars_effective; m['UL_one_in']=m.stars_effective/3; print(m.round(4)); m.round(4).to_csv(O+'table3_injection_models.csv')
# cells: project catches, weighted by each batch's stars
S['g']=np.where(S.batch<7,0,S.batch); w=S.groupby('g').size(); I['w']=I.batch.map(w/I.groupby('batch').size())
c=I.groupby(['years','depth']).apply(lambda g:pd.Series(dict(n=len(g),catch=np.average(g.hit,weights=g.w))),include_groups=False).reset_index(); c['UL_percent']=300/(N*c['catch']); c.round(4).to_csv(O+'table2_cells.csv',index=False)
print(c.pivot(index='years',columns='depth',values='catch').round(2)); print(c.pivot(index='years',columns='depth',values='UL_percent').round(3))
for k in ('years','depth'):
    q=I.groupby(k).apply(lambda g:np.average(g.hit,weights=g.w),include_groups=False); print(pd.DataFrame(dict(catch=q.round(3),UL=(300/(N*q)).round(4))))
sc=P/N/base
r=X[X.model=='real'].copy(); r['yb']=pd.cut(r.years,[5,8,12,16,20.01]); print((r.pivot_table(index='yb',columns='depth',values='hit',observed=True)*sc).round(2)); 
for k in ('shallow','long','edge'): 
    q=X[X.model==k].groupby('depth' if k=='shallow' else 'years' if k=='long' else pd.cut(X[X.model==k].years,[5,8,12,16,20.01]),observed=True).hit.mean()*sc; print(k,pd.DataFrame(dict(catch=q.round(3),UL=(300/(N*q)).round(3))))
r['dec']=(r.start//10*10).astype(int); d=r.groupby('dec').hit.agg(['mean','size']); d['mean']*=sc; print(d.round(3))
r['mid']=r.start+r.years/2; print('fade begins 1900-1944:',r[r.start.between(1900,1944.99)].hit.mean()*sc,'begins 1950-1979:',r[r.start.between(1950,1979.99)].hit.mean()*sc, 'share of injections beginning 1950+',(r.start>=1950).mean())
d.round(4).to_csv(O+'table4_by_start_decade.csv')
sp=(S.t1-S.t0).fillna((S.t1-S.t0).mean()); q=r.groupby('yb',observed=True).hit.mean()*sc
for a,b in zip(q.index,q): e=(sp-6-a.mid).clip(lower=0).sum()*b; print(a,'catch',round(b,3),'eff star-years',round(e),'UL per million star-years',round(3e6/e,1))
e=np.mean([(sp-6-a.mid).clip(lower=0).sum()*b for a,b in zip(q.index,q)]); print('all: eff star-years',e,'UL/1e6',3e6/e,'span sum',sp.sum())

v=X.groupby('model')[['v2','missing','hit']].mean()
print('viewing rule: share of missing-only catches at risk 0.33')
for k in ('repo','real','trap','vee','partial0.3'):
    h=v.hit[k]-(v.hit[k]-v.v2[k])*.329; print(k,round(v.hit[k],4),'with viewing loss',round(h,4),'UL %',round(300/(P*h/base),4))
print('1 event allowed UL',474.4/P,' UL with 34 entries kept',300/(P+34*.68),' drop 2 more',300/(P-2*.68))
r['e']=pd.cut(r.start,[1885,1900,1950,1990]); 
for a,g in r.groupby('e',observed=True): print(a,g.hit.mean()*sc,len(g))
print('fades wholly 1900-1950', r[(r.start>=1900)&(r.start+r.years<=1950)].hit.mean()*sc, 'share', ((r.start>=1900)&(r.start+r.years<=1950)).mean())
g=r[(r.start<1953)&(r.start+r.years>1953)|(r.start.between(1953,1968))]; print('touching 1953-1968',g.hit.mean()*sc,len(g)/len(r)); g=r.drop(g.index); print('not touching',g.hit.mean()*sc)
nb=pd.read_csv(O+'neighbours.csv'); 
