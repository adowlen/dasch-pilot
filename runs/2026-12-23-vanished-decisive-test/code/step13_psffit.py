"""Third measurement, for plates where the star's own spot is already nearly black from the neighbour (the plain subtraction cannot see a star there).
Model every pixel's light as  k x lone twin (same plate, shifted <=4")  +  A x ordinary star image (mean of comparison stars on the plate) at the star's place,
turn it into darkness with the plate's own curve, and fit k, shift, A to the darkness, leaving out pixels darker than 88% of the plate's maximum.
Null: the same fit with an extra pretend star at the same distance, 70..290 deg round from the real one; their scatter is the error.
Check on stars whose answer is known: the glare analogs (aps, cha), which DASCH's catalogue says are at 14.26 and 14.46.
Thresholds as in step6_measure.py: normal = 4 sigma and within 0.5 mag of usual."""
import json,os,sys,numpy as np,pandas as pd
from scipy.optimize import least_squares
from lib4 import *; from step6_measure import isolated,widths,light; from step10_twinsub import calib,lightmap,grab,disk,XT
from scipy.signal import fftconvolve
H=44; yy,xx=np.mgrid[-H:H+1,-H:H+1]; S=json.load(open('stars.json')); P=pd.read_csv('plates.csv'); X=pd.read_csv('plates_extra.csv') if os.path.exists('plates_extra.csv') else P[:0]
def fitplate(D1,b,v,oth1,twins,stars,cv,Dsat,med,sig,ring=True):
    """D1 smoothed darkness map; twins: list of (Dmap,center,others,mag,name); stars: list of (Dmap,center,others)"""
    pr,lo,hi=cv; L=lambda D:light(D,pr,lo,hi); gx=np.linspace(0,max(Dsat*1.02,hi),4000); gl=np.maximum.accumulate(L(gx)); inv=lambda E:np.interp(E,gl,gx,left=0.)
    st=[]
    for M,c,o in stars:
        a=grab(M,c,H)
        if not np.isfinite(a).all(): continue
        a=L(a); a=a/a[H,H]; 
        for q in o: a[np.hypot(xx-q[0],yy-q[1])<8]=np.nan
        st.append(a)
    if len(st)<3: return None
    psf=np.nanmedian(st,0); psf=np.nan_to_num(psf); psf[np.hypot(xx,yy)*PX>40]=0; psf=np.clip(psf,0,None); R=np.hypot(*v); D=grab(D1,b,H); out=[]
    base=np.isfinite(D)&(D<.88*Dsat)&(np.hypot(xx,yy)<2.1*R+6); 
    for q in oth1: base&=np.hypot(xx-q[0],yy-q[1])>8
    put=lambda w:nd.shift(psf,(w[1],w[0]),order=1); Sv=put(v); u0=10**(-.4*med); a0=np.arctan2(v[1],v[0])
    for M,c,o,mg,nm in twins:
        T=grab(M,c,H+4)
        if not np.isfinite(T).all(): continue
        ok=base.copy()
        for q in o: ok&=np.hypot(xx-q[0],yy-q[1])>8
        LT=L(T); sat=nd.shift((T>.97*Dsat).astype(float),0)[4:-4,4:-4]
        def res(p,W=None,A2=0):
            B=nd.shift(LT,(p[2],p[1]),order=1)[4:-4,4:-4]*np.exp(p[0]); E=B+p[3]*u0*Sv; 
            if W is not None: E=E+p[4]*u0*W
            return ((inv(E)-D)[ok])/(sig+.04*Dsat)
        best=None
        for k0 in (.0,):
            r=least_squares(res,[k0,0,0,.5],bounds=([-1.6,-2.8,-2.8,-3],[2.2,2.8,2.8,12]),loss='soft_l1',diff_step=.02); best=r if best is None or r.cost<best.cost else best
        N=[]
        for a in (range(70,291,20) if ring else ()):
            w=R*np.array([np.cos(a0+np.radians(a)),np.sin(a0+np.radians(a))])
            if any(np.hypot(*(w-q))<9 for q in list(oth1)+list(o)): continue
            r=least_squares(res,[*best.x,0.],bounds=([-1.6,-2.8,-2.8,-3,-3],[2.2,2.8,2.8,12,12]),loss='soft_l1',diff_step=.02,kwargs=dict(W=put(w))); N.append(r.x[4])
        N=np.array(N); s=max(np.sqrt(np.mean(N**2)),.02) if len(N) else np.nan; q0=least_squares(lambda p:res([*p,0.]),best.x[:3],bounds=([-1.6,-2.8,-2.8],[2.2,2.8,2.8]),loss='soft_l1',diff_step=.02)
        out.append(dict(A=best.x[3],s=s,k=np.exp(best.x[0]),shift=np.hypot(best.x[1],best.x[2])*PX,cost=best.cost/ok.sum(),cost0=q0.cost/ok.sum(),nullmax=N.max() if len(N) else np.nan,twin=nm,twinmag=mg,npsf=len(st)))
    return out
def verdict(o,med):
    A=np.array([z['A'] for z in o]); c=np.array([z['cost'] for z in o]); i=int(c.argmin()); A0=o[i]['A']; s=np.hypot(o[i]['s'],1.4826*np.median(abs(A-np.median(A))) if len(A)>2 else 0); M=-2.5*np.log10(A0)+med if A0>0 else np.nan; d=M-med if A0>0 else np.inf; lim=med-2.5*np.log10(3*s); sn=A0/s
    return dict(call3='normal' if sn>=4 and abs(d)<=.5 else 'faint1' if sn>=4 and .5<d<=1 else 'faint' if (sn>=3 and d>1) or (sn<3 and lim>med+1) else 'no use',mag3=M,snr3=sn,lim3=lim,k3=o[i]['k'],better=o[i]['cost0']/o[i]['cost'],nullmax3=o[i]['nullmax'],twin3=o[i]['twin'],ntwin3=len(o),npsf=o[i]['npsf'],mags3=' '.join('%.1f'%(-2.5*np.log10(a)+med) if a>0 else 'none' for a in A))
def run(f,p,mode='target'):
    s=S[f]; c=census(f); med=s['med']; cs=isolated(c,(s['target'],s['nb'])); oth=c[(c.stdmag<17)]
    def field(fn,a,d,cut):
        fl=cs[np.maximum(abs(((cs.ra-a+180)%360-180)*np.cos(np.radians(d))),abs(cs.dec-d))*60<9.6]; return Plate(fn,fl[fl.stdmag<14.9]),fl
    q,fl=field(f'cut/{f}_{p.key}.fits.gz',s['ra'],s['dec'],1); flds=[(q,fl)]
    fw=widths(q,fl,med); fw=12. if not np.isfinite(fw) else fw; r=max(3.,.35*fw)/PX; K=calib(q,fl,med,r)
    if K is None: return None
    for k,n in (('twin',XT.get(f)),('analog',{'aps':'S2100132195','cha':'APASS_J072656.6-822145'}.get(f))):
        fn=f'cut/{f}{k}_{p.key}.fits.gz'
        if n and os.path.exists(fn): x=c[c.ref_text==n].iloc[0]; flds.append(field(fn,x.ra_deg,x.dec_deg,1))
    maps=[fftconvolve(Q.d,disk(r),mode='same') for Q,_ in flds]; Dsat=np.percentile(np.concatenate([m.ravel() for m in maps]),99.99)
    near=lambda Q,a,d,ex:[Q.xy(x.ra_deg,x.dec_deg)-Q.xy(a,d) for x in oth[(np.hypot(((oth.ra_deg-a+180)%360-180)*np.cos(np.radians(d)),oth.dec_deg-d)*3600<85)&~oth.ref_text.isin(ex)].itertuples()]
    if mode=='target': i0,ta,tn=0,(s['target'],*move(s['ra'],s['dec'],s['pm'],p.t)),(s['nb'],*move(s['nra'],s['ndec'],pmof(s['nb']),p.t)); m0=med
    else:
        x=c[c.ref_text=={'aps':'S2100132195','cha':'APASS_J072656.6-822145'}[f]].iloc[0]; g=c[(c.stdmag<11.2)&(np.hypot((c.ra_deg-x.ra_deg)*np.cos(np.radians(x.dec_deg)),c.dec_deg-x.dec_deg)*3600<30)&(c.ref_text!=x.ref_text)].iloc[0]; i0=1; ta=(x.ref_text,x.ra_deg,x.dec_deg); tn=(g.ref_text,g.ra_deg,g.dec_deg); m0=x.stdmag
    Q=flds[i0][0]; b=Q.xy(*tn[1:]); v=Q.xy(*ta[1:])-b; nbm=c[c.ref_text==tn[0]].stdmag.iloc[0]; tw=[]; st=[]
    for (U,F),M in zip(flds,maps):
        for x in F.itertuples():
            e=U.xy(x.ra,x.dec)
            if min(e)<H+6 or max(e)>834-H-6 or x.ref_text in (ta[0],tn[0]): continue
            if abs(x.stdmag-nbm)<1.3: tw.append((M,e,near(U,x.ra,x.dec,(x.ref_text,)),x.stdmag,x.ref_text))
            if abs(x.stdmag-med)<1.3: st.append((M,e,near(U,x.ra,x.dec,(x.ref_text,))))
    tw=sorted(tw,key=lambda z:abs(z[3]-nbm))[:4]
    if not tw or len(st)<3: return dict(call3='no twin')
    o=fitplate(maps[i0],b,v,near(Q,*tn[1:],(ta[0],tn[0])),tw,st,K[:3],Dsat,m0,q.sig*min(1,1.5/r)); return verdict(o,m0) if o else dict(call3='no use')
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    cols=list(P.columns); xc=X.reindex(columns=cols); A=pd.concat([P,xc]); jobs=[]
    for mode in ('analog','target'):
        for i in range(len(A)):
            p=A.iloc[i]
            if mode=='analog' and not(p.group=='late' and p.star in('aps','cha')): continue
            jobs.append((p.star,p,mode))
    def go(j):
        try: return j[0],j[1].key,j[1].group,round(j[1].t,1),j[2],run(*j)
        except Exception as e: return j[0],j[1].key,j[1].group,round(j[1].t,1),j[2],dict(call3='error '+repr(e)[:80])
    import multiprocessing as mp; globals()['go']=go
    with ProcessPoolExecutor(2,mp_context=mp.get_context('fork')) as ex: R=list(ex.map(go,jobs))
    O=pd.DataFrame([dict(star=a,plate=b,group=g,year=t,mode=m,**(r or dict(call3='no use'))) for a,b,g,t,m,r in R]); O.to_csv('measure3.csv',index=False); print(O.sort_values(['mode','star','group','year']).round(2).to_string())
