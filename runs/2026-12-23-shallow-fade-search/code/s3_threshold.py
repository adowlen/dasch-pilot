"""Step 3: false alarms only. Brightenings in the real curves, and fades in curves whose nights are shuffled within each camera series.
Nothing here looks at a fade in a real curve. Saves false_alarms.csv; threshold.json is written by s3b."""
import sys,time,pickle,json,numpy as np,pandas as pd
sys.path.insert(0,'WORK/shallow'); from common import *
C,SER=pickle.load(open(OUT+'cache/curves.pkl','rb')); t0=time.time(); rows=[]; NS=20
for n,(s,c) in enumerate(C.items()):
    if c['field'] in ('ind','ser'): continue
    for w in (1,0):
        rows+=[['bright' if w else 'bright1',0,s,c['field'],*e] for e in run(c,-1,0,w)]
    for k in range(1,NS+1): rows+=[['shuffled',k,s,c['field'],*e] for e in run(c,1,n*100+k,1)]
T=pd.DataFrame(rows,columns=['kind','rep','star','field']+COL); T.to_csv(OUT+'cache/false_alarms.csv',index=False)
print('stars',sum(c['field'] not in('ind','ser') for c in C.values()),'time',round(time.time()-t0))
for k,g in T.groupby('kind'): print(k,len(g),'top',np.sort(g.score.values)[::-1][:25].round(2))
for x in np.arange(2,20,1.): print(x,'bright2',(T[T.kind=='bright'].score>x).sum(),'bright1',(T[T.kind=='bright1'].score>x).sum(),'shuffled per run',(T[T.kind=='shuffled'].score>x).sum()/NS)
print(T[T.kind=='bright'].sort_values('score',ascending=False).head(40).round(2).to_string())
