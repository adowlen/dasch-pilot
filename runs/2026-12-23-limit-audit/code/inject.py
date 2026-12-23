"""Referee injections. Models:
 repo      : project's method (grid-aligned start/length; v2 detections thinned; missing-plate search sees every deep plate)
 offgrid   : same but start and length continuous (5-20 yr)
 real      : offgrid + faded star is re-observed plate by plate from its own margin: usable / rejected by a quality cut / not detected;
             both searches see the same realization, median recomputed, star must stay eligible (>=100 usable points)
 real_*    : real with other shapes, depths, blends or placement
Usage: inject.py NTRIALS NSTARS SEED
"""
import sys,os,pickle,numpy as np,pandas as pd
from multiprocessing import Pool
sys.path.insert(0,'AUDIT'); import engine as E
O='AUDIT/'
D=pickle.load(open(O+'lc_cache.pkl','rb'))
S=pd.read_csv(O+'counted_stars.csv',dtype={'star':str}); S=S[~S.offset].set_index('star')
EDG=np.arange(-3,6.01,.25); MID=(EDG[:-1]+EDG[1:])/2
PR=np.maximum(pd.read_csv('REPO/runs/2026-12-23-dimming-recovery/loss_curve.csv').fraction.values,1e-6)
def curves():
    f=O+'state_curves.csv'
    if not os.path.exists(f):
        c=np.zeros((3,36))
        for k,z in D.items():
            g=z['nm']&~z['wr']&np.isfinite(z['lim']); x=z['lim'][g]-S.stdmag[k]
            for s in range(3): c[s]+=np.histogram(x[z['st'][g]==s],EDG)[0]
        n=c.sum(0); pd.DataFrame(dict(limit_minus_mag=MID,plates=n,not_detected=c[0]/n,rejected=c[1]/n,usable=c[2]/n)).round(4).to_csv(f,index=False)
    q=pd.read_csv(f); return np.maximum(q.usable.values,1e-6),np.maximum(q.rejected.values,1e-6),np.maximum(q.not_detected.values,1e-6)
PU,PRJ,PN=curves()
def prep(z):
    g=z['nm']&~z['wr']; u,s=np.unique(z['ser'][g],return_inverse=True)
    return z['t'][g],s.astype(np.int64),z['lim'][g].astype(float),z['m'][g].astype(float),z['st'][g].copy(),len(u)
def search(t,ser,lim,m,st,ns,med=None):
    use=st==2; mu=m[use]
    if med is None: med=np.median(mu)
    deep=np.isfinite(lim)&(lim>=med+.75)&(st!=1); norm=use&(np.abs(m-med)<.5)
    return E.v2(t[use],mu,ser[use],ns),E.miss(t,ser,deep,norm,ns)
def profile(t,st0,L,dp,shape):
    y=np.zeros(len(t)); w=(t>=st0)&(t<st0+L); u=(t-st0)/L
    if shape=='flat': y[w]=dp
    elif shape=='trap': y[w]=dp*np.minimum(1,np.minimum(u[w],1-u[w])/.25)
    elif shape=='vee': y[w]=dp*(1-np.abs(2*u[w]-1))
    elif shape=='slowrec': y[w]=dp*(1-u[w])
    elif shape.startswith('partial'): y[w]=dp; y[t>=st0+L]=dp*float(shape[7:])
    return y
def trial(p,mag,st0,L,dp,shape,rng,flux=0.,model='real'):
    t,ser,lim,m,st,ns=p; w=(t>=st0)&(t<st0+L); en=st0+L
    if model=='repo':
        use=st==2; med=np.median(m[use]); x=np.where(np.isfinite(lim),lim,99)-mag
        keep=use&(~w|(rng.random(len(t))<np.minimum(1,np.interp(x-dp,MID,PR)/np.interp(x,MID,PR)))); a=E.v2(t[keep],(m+dp*w)[keep],ser[keep],ns)
        deep=np.isfinite(lim)&(lim>=med+.75)&(st!=1); mm=m+dp*w; b=E.miss(t,ser,deep,use&(np.abs(mm-med)<.5),ns); return E.hit(a,st0,en,L),E.hit(b,st0,en,L)
    y=profile(t,st0,L,dp,shape)
    if flux>0: y=-2.5*np.log10((10**(-.4*y)+flux)/(1+flux))
    x=np.where(np.isfinite(lim),lim,99)-mag; s2=st.copy(); r=rng.random(len(t)); d=y>0.01
    ru=np.minimum(1,np.interp(x-y,MID,PU)/np.interp(x,MID,PU)); rr=np.interp(x-y,MID,PRJ); rn=np.interp(x-y,MID,PN)
    lost=d&(st==2)&(r>=ru); s2[lost]=np.where(rng.random(lost.sum())<rr[lost]/(rr[lost]+rn[lost]),1,0)
    lr=d&(st==1)&(r>=np.minimum(1,(rr+np.interp(x-y,MID,PU))/(np.interp(x,MID,PRJ)+np.interp(x,MID,PU)))); s2[lr]=0
    if (s2==2).sum()<100: return False,False
    a,b=search(t,ser,lim,m+y,s2,ns); return E.hit(a,st0,en,L),E.hit(b,st0,en,L)
SC=['repo','offgrid','real','trap','vee','slowrec','partial0.3','partial0.6','shallow','long','edge']
DEP=(1.,1.25,1.5,2.,2.5); DU=(5.,8.,12.,16.,20.)
F30={}
if os.path.exists(O+'neighbours.csv'): F30=pd.read_csv(O+'neighbours.csv',dtype={'star':str}).set_index('star')[['f15','f30']].to_dict('index')
def job(a):
    i,k,ntr,seed=a; z=D[k]; p=prep(z); mag=S.stdmag[k]; t,ser,lim,m,st,ns=p; tu=t[st==2]
    if len(tu)<100: return []
    T0,T1=tu[0],tu[-1]; o=[]
    for q in range(ntr):
        rng=np.random.default_rng([seed,i,q]); L=rng.choice(DU); dp=rng.choice(DEP); u=rng.random(); Lc=rng.uniform(5,20)
        st0=np.floor((T0+3+u*(T1-T0-6-L))*2)/2; sc=T0+3+u*(T1-T0-6-Lc)
        def add(name,s,l,d,h): o.append((k,name,l,d,s,*h))
        add('repo',st0,L,dp,trial(p,mag,st0,L,dp,'flat',rng,model='repo'))
        add('offgrid',sc,Lc,dp,trial(p,mag,sc,Lc,dp,'flat',rng,model='repo'))
        add('real',sc,Lc,dp,trial(p,mag,sc,Lc,dp,'flat',rng))
        add('realgrid',st0,L,dp,trial(p,mag,st0,L,dp,'flat',rng))
        for sh in ('trap','vee','slowrec','partial0.3','partial0.6'): add(sh,sc,Lc,dp,trial(p,mag,sc,Lc,dp,sh,rng))
        d2=rng.choice((.3,.5,.75)); add('shallow',sc,Lc,d2,trial(p,mag,sc,Lc,d2,'flat',rng))
        l3=rng.choice((3.,4.,30.,40.)); s3=T0+3+u*max(T1-T0-6-l3,1); add('long',s3,l3,dp,trial(p,mag,s3,l3,dp,'flat',rng))
        s4=T0-Lc+u*(T1-T0+Lc); add('edge',s4,Lc,dp,trial(p,mag,s4,Lc,dp,'flat',rng))
        if k in F30:
            for c in ('f15','f30'):
                f=F30[k][c]; add('blend_'+c,sc,Lc,dp,trial(p,mag,sc,Lc,dp,'flat',np.random.default_rng([seed,i,q,9]),flux=f))
    return o
if __name__=='__main__':
    ntr,ns,seed=map(int,sys.argv[1:4]); ks=sorted(k for k in D if k in S.index); r=np.random.default_rng(seed)
    if ns<len(ks): ks=[ks[j] for j in np.sort(r.choice(len(ks),ns,replace=False))]
    with Pool(1) as P: R=[x for o in P.imap(job,[(i,k,ntr,seed) for i,k in enumerate(ks)],chunksize=20) for x in o]
    X=pd.DataFrame(R,columns=['star','model','years','depth','start','v2','missing']); X['hit']=X.v2|X.missing; X.to_csv(O+f'my_injections_{seed}.csv.gz',index=False)
    print(X.groupby('model')[['v2','missing','hit']].agg('mean').round(4),X.groupby('model').size())
