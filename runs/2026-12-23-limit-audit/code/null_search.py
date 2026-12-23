"""Rerun both searches on the untouched light curves with the referee's own code and compare with the project's flags."""
import sys; sys.path.insert(0,'AUDIT')
import inject as J, engine as E, numpy as np, pandas as pd, glob
R=J.__dict__.get('R','REPO/'); a=[];b=[];n=0
for k in sorted(J.D):
    if k not in J.S.index: continue
    t,ser,lim,m,st,ns=J.prep(J.D[k])
    if (st==2).sum()<100: continue
    n+=1; x,y=J.search(t,ser,lim,m,st,ns)
    if x: a.append((k,E.merge(x)))
    if y: b.append((k,E.merge(y)))
F=set(pd.read_csv('REPO/runs/2026-12-23-missing-plate-search/flags.csv').star)
for i in (14,15,16): F|=set(pd.read_csv(f'REPO/runs/2026-12-23-dimming-batch{i}/missing_plate_flags.csv').star)
F&=set(J.S.index)
M={k for k,_ in b}; print('searched',n,'v2 events',a); print('missing-plate flags mine',len(M),'project',len(F),'only mine',M-F,'only project',F-M)
