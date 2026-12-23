"""Second glare removal: subtract a lone star of like brightness from the SAME plate (a twin), scaled in light, instead of the mirror point.
Added after the first pass: on plates whose star images are not round (coma, trailing) the mirror point and ring are not a fair picture of the glare,
and the first pass had no position fix for hyi. Thresholds are the ones fixed in step6_measure.py, unchanged.
The twin's shift (up to 4 arcsec) and scale are fitted ONLY on pixels more than 60 deg away from the star round the neighbour.
Null test: the same sum at the star's distance at other angles, and twin minus twin. Positive test: early listed plates."""
import json,os,numpy as np,pandas as pd
from scipy.optimize import minimize
from lib4 import *; from step6_measure import isolated,widths,fit,light,measure
XT={'eri2':'T804511171','hyi':'APASS_J013617.3-594104'}
S=json.load(open('stars.json')); P=pd.read_csv('plates.csv')
def disk(r): k=int(np.ceil(r)); yy,xx=np.mgrid[-k:k+1,-k:k+1]; d=(np.hypot(yy,xx)<=r).astype(float); return d/d.sum()
def calib(q,cs,med,r):
    D=np.array([q.ap(q.xy(x.ra,x.dec),r) for x in cs.itertuples()]); m=cs.stdmag.values; ok=np.isfinite(D)&(D>3*q.sig*min(1,1.5/r)); near=ok&(abs(m-med)<2.2)
    if near.sum()<5: return None
    p=fit(D[ok],m[ok],2 if ok.sum()>=8 else 1); g=np.linspace(np.log10(D[ok].min()),np.log10(D[ok].max()),50)
    if len(p)==3 and (np.diff(np.polyval(p,g))>0).any(): p=fit(D[ok],m[ok],1)
    z=(m-np.polyval(p,np.log10(np.clip(D,1,None))))[near]; return p,D[ok].min(),D[ok].max(),1.4826*np.median(abs(z-np.median(z))),int(near.sum())
def lightmap(q,p,lo,hi,r): from scipy.signal import fftconvolve; return light(fftconvolve(q.d,disk(r),mode='same'),p,lo,hi)
H=45
def grab(M,c,h=H): yy,xx=np.mgrid[-h:h+1,-h:h+1]; return nd.map_coordinates(M,[yy+c[1],xx+c[0]],order=1,mode='constant',cval=np.nan)
def subtract(M1,b,v,o1,M2,c2,o2,med,sigL):
    """M1 light map with star at b+v, M2 light map of the twin at c2; o1,o2 = other stars (offsets from the bright star)"""
    R=np.hypot(*v); A=grab(M1,b); yy,xx=np.mgrid[-H:H+1,-H:H+1]; rr=np.hypot(yy,xx); da=abs((np.degrees(np.arctan2(yy,xx)-np.arctan2(v[1],v[0]))+180)%360-180)
    clean=np.ones_like(rr,bool)
    for o in list(o1)+list(o2): clean&=np.hypot(xx-o[0],yy-o[1])>8
    m=(rr>.6*R)&(rr<1.5*R)&(da>60)&clean&np.isfinite(A)
    def model(x): B=grab(M2,c2+np.array(x)); w=1/np.maximum(np.nan_to_num(B),1e-9)**.5; g=m&np.isfinite(B); k=(A*B*w)[g].sum()/(B*B*w)[g].sum(); return k,B
    def cost(x):
        if np.hypot(*x)>4/PX: return 1e9
        k,B=model(x); g=m&np.isfinite(B); return np.mean(abs(A-k*B)[g])/(10**(-.4*med))
    best=min((minimize(cost,x0,method='Nelder-Mead',options=dict(xatol=.05,fatol=1e-5)) for x0 in ((.1,.1),(1.5,0),(-1.5,0),(0,1.5),(0,-1.5))),key=lambda z:z.fun); k,B=model(best.x); E=A-k*B
    at=lambda p:float(nd.map_coordinates(E,[[p[1]+H],[p[0]+H]],order=1)[0]); a0=np.arctan2(v[1],v[0]); N=[]
    for a in np.arange(60,301,10):
        c=R*np.array([np.cos(a0+np.radians(a)),np.sin(a0+np.radians(a))]); 
        if any(np.hypot(*(c-o))<8 for o in list(o1)+list(o2)): continue
        N.append(at(c))
    N=np.array(N); f=at(v); s=max(1.4826*np.median(abs(N-np.median(N))),np.sqrt(np.mean((N-np.median(N))**2)),sigL)
    w=np.hypot(xx-v[0],yy-v[1])<10/PX; W=np.where(w,E,-9); j=np.unravel_index(W.argmax(),W.shape); off=np.hypot(xx[j]-v[0],yy[j]-v[1])*PX
    return dict(e=f-np.median(N),s=s,k=k,shift=np.hypot(*best.x)*PX,peakoff=off,nullmax=float((N-np.median(N)).max()/s)),E/10**(-.4*med),A/10**(-.4*med)
def call(e,s,med):
    M=-2.5*np.log10(e) if e>0 else np.nan; d=M-med if e>0 else np.inf; snr=e/s; lim=-2.5*np.log10(3*s)
    c='normal' if snr>=4 and abs(d)<=.5 else 'faint1' if snr>=4 and .5<d<=1 else 'faint' if (snr>=3 and d>1) or (snr<3 and lim>med+1) else 'no use'; return c,M,snr,lim
if __name__=='__main__':
    O=[]; I={}
    for f,s in S.items():
        c=census(f); med=s['med']; cs=isolated(c,(s['target'],s['nb'])); pmn=pmof(s['nb']); nb=c[c.ref_text==s['nb']].iloc[0]; oth=c[(c.stdmag<17)&~c.ref_text.isin([s['target'],s['nb']])]
        box=lambda a,d,L=9.6:cs[(np.maximum(abs(((cs.ra-a+180)%360-180)*np.cos(np.radians(d))),abs(cs.dec-d))*60<L)]
        for p in P[P.star==f].itertuples():
            fld=box(s['ra'],s['dec']); q=Plate(f'cut/{f}_{p.key}.fits.gz',fld[fld.stdmag<14.9]); fw=widths(q,fld,med); fw=12. if not np.isfinite(fw) else fw; r=max(3.,.35*fw)/PX; K=calib(q,fld,med,r)
            t=q.xy(*move(s['ra'],s['dec'],s['pm'],p.t)); b=q.xy(*move(s['nra'],s['ndec'],pmn,p.t)); v=t-b; row=dict(star=f,plate=p.key,year=round(p.t,1),series=p.series,group=p.group,limit=round(p.lim,1),listed=p.m,width=fw,off=np.hypot(*q.off)*PX,noff=q.noff)
            o=measure(q,t,b,fld,med,np.array([q.xy(x.ra_deg,x.dec_deg) for x in oth[(abs(oth.dec_deg-s['dec'])<.17)].itertuples()]),fw); row.update(call1=o['call'],mag1=o.get('mag'),snr1=o.get('snr'),lim1=o.get('lim3'))
            if K is None: O.append(row|dict(call2='no use')); continue
            pr,lo,hi,spread,ncal=K; row.update(spread=spread,ncal=ncal); sigL=light(q.sig*min(1,1.5/r),pr,lo,hi); M=lightmap(q,pr,lo,hi,r); near=lambda Q,a,d,ex:[Q.xy(x.ra_deg,x.dec_deg)-Q.xy(a,d) for x in oth[(np.hypot(((oth.ra_deg-a+180)%360-180)*np.cos(np.radians(d)),oth.dec_deg-d)*3600<80)&~oth.ref_text.isin(ex)].itertuples()]
            cand=[(q,M,x) for x in cs[abs(cs.stdmag-nb.stdmag)<1.3].itertuples() if x.Index in fld.index]
            fn=f'cut/{f}twin_{p.key}.fits.gz'
            if os.path.exists(fn):
                x=c[c.ref_text==XT[f]].iloc[0]; f2=box(x.ra_deg,x.dec_deg); f2=f2[f2.stdmag<14.9]; u=Plate(fn,f2); x=x.rename({'ra_deg':'ra','dec_deg':'dec'}); cand=[(u,lightmap(u,pr,lo,hi,r),x)]+cand
            R=[]
            for Q,M2,x in cand:
                c2=Q.xy(x.ra,x.dec)
                if min(c2)<H+4 or max(c2)>835-H-4 or not np.isfinite(grab(M2,c2)).all(): continue
                try: d,E,A=subtract(M,b,v,near(q,s['nra'],s['ndec'],()),M2,c2,near(Q,x.ra,x.dec,(x.ref_text,)),med,sigL)
                except Exception as err: continue
                R.append((d,E,A,x.ref_text,x.stdmag))
            if not R: O.append(row|dict(call2='no twin')); continue
            # the twin that best matches away from the star (lowest noise) is used
            R.sort(key=lambda z:z[0]['s']); d,E,A,nm,mg=R[0]; cc,mm,sn,li=call(d['e'],d['s'],med); al=[call(z[0]['e'],z[0]['s'],med)[1] for z in R]
            row.update(call2=cc,mag2=mm,snr2=sn,lim2=li,twin=nm,twinmag=mg,k=d['k'],shift=d['shift'],peakoff=d['peakoff'],nullmax=d['nullmax'],ntwin=len(R),magall=' '.join('%.1f'%z for z in al)); O.append(row); I[f+'_'+p.key]=(E,A,v)
    O=pd.DataFrame(O); O.to_csv('measure2.csv',index=False); import pickle; pickle.dump(I,open('resid.pkl','wb'))
    print(O.sort_values(['star','group','year'])[['star','group','plate','year','listed','width','off','noff','call1','mag1','snr1','lim1','call2','mag2','snr2','lim2','spread','ncal','twinmag','k','shift','peakoff','nullmax','magall']].round(1).to_string())
