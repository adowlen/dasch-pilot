"""Step 2: differential curves. star change from its own series median, minus the median change of the best-matched 6 to 12 comparison stars on that plate."""
import sys,time,pickle,glob,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'WORK/shallow'); from common import *
S=pd.read_pickle(OUT+'cache/stars.pkl'); ALLS=set(); t0=time.time(); cur={}; SER={}; info=[]
for f in sorted(S.field.unique()):
    F=pd.read_pickle(OUT+f'cache/raw_{f}.pkl'); F['ser']=F.ser.astype(str); g=S[S.field==f]; pos={i:k for k,i in enumerate(g.index)}
    U=F[F.use].drop_duplicates(['star','ser','plate','mos','exp']); key,pk=np.unique((U.ser+'|'+U.plate.astype(str)+'|'+U.mos.astype(str)+'|'+U.exp.astype(str)).values,return_inverse=True)
    sid=U.star.map(pos).values; M=np.full((len(g),len(key)),np.nan,np.float32); M[sid,pk]=U.m.values
    ks=np.array([k.split('|')[0] for k in key]); jd=np.zeros(len(key)); jd[pk]=U.jd.values
    for s in np.unique(ks):
        c=ks==s; sub=M[:,c]; n=np.isfinite(sub).sum(1); z=np.nanmedian(sub,axis=1); z[n<20]=np.nan; M[:,c]=sub-z[:,None]
    ra,de,mag,col,off=[g[k].values.astype(float) if k!='offset' else g[k].values for k in ('ra_deg','dec_deg','stdmag','color','offset')]
    for i,(gi,q) in enumerate(zip(g.index,g.itertuples())):
        if not q.eligible or q.offset: continue
        sep=np.hypot(((ra-ra[i]+180)%360-180)*np.cos(np.radians(de[i])),de-de[i])*3600; dc=(col-col[i])/.3; dc=np.where(np.isfinite(dc),dc,1)
        r=np.sqrt(((mag-mag[i])/.5)**2+dc**2+(sep/900)**2); r[(sep<=60)|(abs(mag-mag[i])>1)|off|~np.isfinite(r)]=np.inf; r[i]=np.inf; o=np.argsort(r)[:np.isfinite(r).sum()]
        if len(o)<6: info.append((q.ref_text,f,len(o),0)); continue
        have=np.where(np.isfinite(M[i]))[0]; A=M[np.ix_(o,have)]; ok=np.isfinite(A); rk=np.cumsum(ok,0); A=np.where(ok&(rk<=12),A,np.nan); n=np.isfinite(A).sum(0)
        cm=np.nanmedian(A,axis=0); sd=1.4826*np.nanmedian(abs(A-cm),axis=0); g2=(n>=6)&(sd<=.5); h=have[g2]
        info.append((q.ref_text,f,len(o),len(h)))
        if len(h)<20: continue
        sn=np.array([SER.setdefault(x,len(SER)) for x in ks[h]])
        c,k=make(jd[h],sn,(M[i][h]-cm[g2]).astype(float),sd[g2].astype(float)); c.update(field=f,key=key[h][k],jd=jd[h][k],ncomp=n[g2][k],comp=cm[g2][k],comps=list(g.ref_text.values[o[:20]])); cur[q.ref_text]=c
    del M; print(f,len(g),len(key),round(time.time()-t0),flush=True)
pickle.dump((cur,SER),open(OUT+'cache/curves.pkl','wb')); I=pd.DataFrame(info,columns=['star','field','n_candidates','n_plates']); I.to_csv(OUT+'cache/diff_info.csv',index=False)
print('series',len(SER),SER); print('eligible not offset',len(I),'with curve',len(cur)); print(I.groupby('field').n_plates.median().to_dict())
