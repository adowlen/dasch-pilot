"""eri2 and hyi late plates: the step13 fit (star image + scaled twin, using the unsaturated outer pixels) with three twins and pooled calibration,
and its false-alarm level: each lone twin treated as if a star sat at the same offset, fitted with the other two twins."""
import numpy as np,pandas as pd,json,os
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
from lib4 import *; from step6_measure import isolated,widths,fit,light; from step10_twinsub import disk; from step13_psffit import fitplate,H
from scipy.signal import fftconvolve
S=json.load(open('stars.json')); P=pd.read_csv('plates.csv'); TW={'eri2':['T804511171','T804509981','T804509491'],'hyi':['APASS_J013617.3-594104','APASS_J013046.2-593934','APASS_J013002.4-593024']}
def do(i):
    p=P.iloc[i]; f=p.star; s=S[f]; med=s['med']; c=census(f); cs=isolated(c,(s['target'],s['nb'])); oth=c[c.stdmag<17]; pmn=pmof(s['nb']); F=[]
    for n,fn in [(s['nb'],f'cut/{f}_{p.key}.fits.gz')]+[(n,f'cut/{f}twin{"" if k==0 else k+1}_{p.key}.fits.gz') for k,n in enumerate(TW[f])]:
        x=c[c.ref_text==n].iloc[0]; a,d=(s['ra'],s['dec']) if n==s['nb'] else (x.ra_deg,x.dec_deg); fl=cs[np.maximum(abs(((cs.ra-a+180)%360-180)*np.cos(np.radians(d))),abs(cs.dec-d))*60<9.6]; q=Plate(fn,fl[fl.stdmag<14.9]); ctr=q.xy(*move(s['nra'],s['ndec'],pmn,p.t)) if n==s['nb'] else q.xy(x.ra_deg,x.dec_deg); F.append((n,q,fl,ctr,x))
    F=[z for z in F if z[1].bad[int(z[3][1])-60:int(z[3][1])+61,int(z[3][0])-60:int(z[3][0])+61].mean()<.02]   # drop twins that fall off the plate
    q0=F[0][1]; fw=np.nanmedian([widths(q,fl,med) for _,q,fl,_,_ in F]); r=max(3.,.35*fw)/PX; D=[];m=[]
    for _,q,fl,_,_ in F:
        for x in fl.itertuples(): D.append(q.ap(q.xy(x.ra,x.dec),r)); m.append(x.stdmag)
    D,m=np.array(D),np.array(m); ok=np.isfinite(D)&(D>3*q0.sig*min(1,1.5/r)); pr=fit(D[ok],m[ok],2); cv=(pr,D[ok].min(),D[ok].max()); M=[fftconvolve(q.d,disk(r),mode='same') for _,q,_,_,_ in F]; Dsat=np.percentile(np.concatenate([z.ravel() for z in M]),99.97)
    v=q0.xy(*move(s['ra'],s['dec'],s['pm'],p.t))-F[0][3]; near=lambda Q,a,d,ex:[Q.xy(x.ra_deg,x.dec_deg)-Q.xy(a,d) for x in oth[(np.hypot(((oth.ra_deg-a+180)%360-180)*np.cos(np.radians(d)),oth.dec_deg-d)*3600<85)&~oth.ref_text.isin(ex)].itertuples()]
    st=[]
    for (n,q,fl,ct,x0),Mp in zip(F,M):
        for x in fl.itertuples():
            e=q.xy(x.ra,x.dec)
            if min(e)>H+6 and max(e)<834-H-6 and abs(x.stdmag-med)<1.3: st.append((Mp,e,near(q,x.ra,x.dec,(x.ref_text,))))
    nr=[near(F[k][1],F[k][4].ra_deg,F[k][4].dec_deg,(F[k][0],s['target'])) for k in range(len(F))]; tw=[(M[k],F[k][3],nr[k],F[k][4].stdmag,F[k][0]) for k in range(1,len(F))]; sig=q0.sig*min(1,1.5/r)
    T=fitplate(M[0],F[0][3],v,nr[0],tw,st,cv,Dsat,med,sig,ring=False) or []; N=[]
    for k in range(1,len(F)): N+=[z['A'] for z in (fitplate(M[k],F[k][3],v,nr[k],[t for t in tw if t[4]!=F[k][0]],st,cv,Dsat,med,sig,ring=False) or [])]
    if not T or len(N)<2: return dict(star=f,plate=p.key,year=p.t,call='no use')
    A=np.array([z['A'] for z in T]); a=np.median(A); n=np.array(N); s1=np.hypot(np.sqrt(np.mean(n**2)),1.4826*np.median(abs(A-a))); M_=med-2.5*np.log10(a) if a>0 else np.nan; d=M_-med if a>0 else 9; lim=med-2.5*np.log10(3*s1); sn=a/s1
    return dict(star=f,plate=p.key,year=round(p.t,1),A=a,As=' '.join('%.2f'%x for x in A),nulls=' '.join('%.2f'%x for x in n),noise=s1,snr=sn,mag=M_,lim3=lim,better=np.median([z['cost0']/z['cost'] for z in T]),npsf=T[0]['npsf'],call='normal' if sn>=4 and abs(d)<=.5 else 'faint1' if sn>=4 and .5<d<=1 else 'faint' if (sn>=3 and d>1) or (sn<3 and lim>med+1) else 'no use')
if __name__=='__main__':
    I=[i for i in range(len(P)) if P.star[i] in TW and P.group[i]=='late']
    with ProcessPoolExecutor(2,mp_context=mp.get_context('fork')) as ex: O=pd.DataFrame(list(ex.map(do,I)))
    O.to_csv('measure5.csv',index=False); print(O.sort_values(['star','year']).round(2).to_string())
