"""Events for the image check: the one reported fade and two decoys (survey stars of like brightness and no event, in a stretch of 1985 to 1989 with a similar number of nights on two cameras). Uses no star's group."""
import numpy as np, pandas as pd
G='WORK/giants'; s=pd.read_csv(G+'/v4/runs/survey/stars.csv'); c=pd.read_csv(G+'/samples.csv'); ev=pd.read_csv(G+'/v4/runs/survey/events_full.csv'); r=ev[ev.counted==1].iloc[0]
q=c[(c.code!=r.code)&~c.code.isin(ev.code)].copy(); q['d']=(q.stdmag-c.stdmag[c.code==r.code].iloc[0]).abs(); q=q[q.d<.3].sample(frac=1,random_state=np.random.default_rng([20261225,3]).integers(2**31)); out=[]
for x in q.itertuples():
    t=pd.read_csv(f'{G}/tables/{x.code}.csv.gz'); t=t[t.ok&t.year.between(r.start-1.5,r.end+1.5)]
    for a in np.arange(r.start-1.5,r.end+.8,.1):
        w=t[t.year.between(a,a+r.end-r.start)]; n=w.night.nunique(); k=w.drop_duplicates('night').series.value_counts()
        if 6<=n<=10 and (k>=2).sum()>=2: out.append((x.code,round(a,3),round(a+r.end-r.start,3),1.03)); break
    if len(out)==2: break
o=pd.DataFrame([(r.code,r.start,r.end,round(r.depth,2))]+out,columns=['code','start','end','depth']).sample(frac=1,random_state=7).reset_index(drop=True); o.insert(0,'event',['X1','X2','X3'][:len(o)]); o.to_csv(G+'/v4/image_events.csv',index=False); print(len(o),'events')
