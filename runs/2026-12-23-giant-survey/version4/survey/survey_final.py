"""Scores the reviewers by the published rule, looks up the star's group, and runs the two published comparisons once each (stratified exact test by matched set, each star weighted by its own catch rate for 1 mag fades, as in version 3's rates)."""
import numpy as np, pandas as pd
from scipy import stats
G='WORK/giants'; K=pd.read_csv(G+'/v4/image/key/key.csv'); E=pd.read_csv(G+'/v4/image_events.csv').set_index('event'); real=pd.read_csv(G+'/v4/runs/survey/events.csv').code[0]
for rv in 'ab':
    a=pd.read_csv(f'TMP/rev_{rv}/answers.csv'); x=K.merge(a,on='tile',how='left')
    for ev,q in x.groupby('event'):
        i,o=q[q.inside&q.answer.isin(['F','N'])],q[~q.inside&q.answer.isin(['F','N'])]; f,h=(i.answer=='F').sum(),(o.answer=='F').sum(); ok=len(i)>=3 and len(o)>=3
        print('reviewer',rv,q.sheet.iloc[0],'THE FADE' if q.code.iloc[0]==real else 'decoy',f'inside F {f}/{len(i)} outside F {h}/{len(o)}','supports' if ok and f>=.75*len(i) and h<=.25*len(o) else 'does not support' if ok else 'cannot tell')
v=pd.read_csv(G+'/v4/image/results/verdicts.csv'); print(v[v.code==real].T.to_string()); p=pd.read_csv(G+'/v4/image/results/plates.csv'); q=p[p.event==v.event[v.code==real].iloc[0]]; print(q[['plate','year','inside','limit','dasch_mag','image_mag']].sort_values('year').to_string())
k=pd.read_csv(G+'/samples_key.csv'); r=k[k.code==real].iloc[0]; print('GROUP',r.label,'tier',r.tier,'set',r.set,'scatter',round(r.amp,3),r.designation)
d=pd.read_csv(G+'/v4/survey_catch.csv.gz'); s=pd.read_csv(G+'/v4/runs/survey/stars.csv')[['code','scatter']]; d['c']=d.hit*(d.periodic==0); d=d[d.depth==1].merge(s,on='code'); g=d.groupby('code').c.agg(['mean','size']); gm=d.groupby('scatter').c.mean().clip(lower=.005); g['m']=d.groupby('code').scatter.first().map(gm); w=(g['mean']*g['size']+2*g.m)/(g['size']+2)
def tail(n,p,j):
    z=np.ones(1)
    for a,b in zip(n,p): z=np.convolve(z,stats.binom.pmf(np.arange(a+1),a,b))
    return float(min(1,z[max(j,0):].sum()))
for nm,plain in (('Tier A',['A']),('Tiers A and B',['A','B'])):
    sets=set(k.set[k.tier.isin(plain)]); q=k[((k.tier=='D')&k.set.isin(sets))|k.tier.isin(plain)].copy(); q['w']=q.code.map(w); q['hit']=q.code==real; t=q.groupby('set'); n=t.hit.sum(); D=q[q.tier=='D'].groupby('set'); pp=(D.w.sum()/t.w.sum()).reindex(n.index); j=int(q.hit[q.tier=='D'].sum())
    print(nm,'dusty stars',(q.tier=='D').sum(),'plain',(q.tier!='D').sum(),'fades',int(n.sum()),'dusty',j,'p',round(tail(n.tolist(),pp.tolist(),j),4),'| if the fade is dropped: no fades, no test possible')
