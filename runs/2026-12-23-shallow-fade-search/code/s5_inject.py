"""Step 5: catch rate. All 20 depth x length fades put into every star once, at a random start; lost detections follow the project's loss curve."""
import sys,time,pickle,json,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'WORK/shallow'); from common import *
cut=json.load(open(OUT+'threshold.json'))['score_cut']; C,SER=pickle.load(open(OUT+'cache/curves.pkl','rb')); S=pd.read_pickle(OUT+'cache/stars.pkl').set_index('ref_text')
lc=pd.read_csv('REPO/runs/2026-12-23-dimming-recovery/loss_curve.csv'); PX,PP=lc.limit_minus_mag.values,np.maximum(lc.fraction.values,1e-6)
rng=np.random.default_rng(20261223); rows=[]; t0=time.time()
for f in sorted({c['field'] for c in C.values()}-{'ind','ser'}):
    F=pd.read_pickle(OUT+f'cache/raw_{f}.pkl'); F=F[F.use]; F['key']=(F.ser.astype(str)+'|'+F.plate.astype(str)+'|'+F.mos.astype(str)+'|'+F.exp.astype(str)); F['s']=S.index.values[F.star.values]; F=F.drop_duplicates(['s','key']); G={k:g.set_index('key').lim for k,g in F.groupby('s')}
    for s,c in C.items():
        if c['field']!=f: continue
        lim=G[s].reindex(c['key']).values; mag=S.stdmag[s]; mg=np.where(np.isfinite(lim),lim,99)-mag; t=c['tn'][c['night']]; base=np.interp(mg,PX,PP)
        for dp in (.3,.5,.75,1.):
            p=np.minimum(1,np.interp(mg-dp,PX,PP)/base)
            for Ly in (1,2,3,5,8):
                lo,hi=t[0]+3,t[-1]-3-Ly
                if hi<=lo: continue
                a=rng.uniform(lo,hi); w=(t>=a)&(t<a+Ly); keep=~w|(rng.random(len(t))<p); c2=dict(tn=c['tn'],night=c['night'][keep],ser=c['ser'][keep],x=(c['x']+dp*w)[keep],csd=c['csd'][keep]); iw=w&keep
                nn=len(np.unique(c2['night'][iw[keep]])); ns=sum(len(np.unique(c2['night'][iw[keep]&(c2['ser']==q)]))>=2 for q in np.unique(c2['ser'][iw[keep]]))
                mk=np.zeros(len(c['tn']),np.int32); e=run(c2,1,0,1,.5,mask=mk); o=[(min(a+Ly,x[3])-max(a,x[2]))/Ly for x in e]; ov=[x[5] for x,y in zip(e,o) if y>=.5]; best=max(ov,default=0)
                e1=run(c2,1,0,0,cut) if best<=cut else []; one=any((min(a+Ly,x[3])-max(a,x[2]))/Ly>=.5 for x in e1)
                rows.append((s,f,mag,dp,Ly,a,nn,ns,best,best>cut,one))
    print(f,len(rows),round(time.time()-t0),flush=True)
T=pd.DataFrame(rows,columns=['star','field','stdmag','depth','years','start','nights_in','cameras_in','score','caught','caught_one_camera']); T.to_csv(OUT+'cache/injections_all.csv.gz',index=False)
T['possible']=(T.nights_in>=5)&(T.cameras_in>=2); q=T.groupby(['depth','years']).agg(tried=('caught','size'),caught_two_cameras=('caught','mean'),caught_one_camera_only=('caught_one_camera','mean'),had_5_nights_and_2_cameras=('possible','mean')).round(4).reset_index(); q.to_csv(OUT+'injections_summary.csv',index=False); print(q.to_string()); print(q.pivot(index='depth',columns='years',values='caught_two_cameras'))
