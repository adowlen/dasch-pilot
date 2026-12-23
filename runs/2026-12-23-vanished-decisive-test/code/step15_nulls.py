"""eri2 and hyi, late plates, with three lone twins each. Darkness->light curve pooled over all cutouts of a plate.
For every ordered pair (field, twin): subtract the scaled twin (step10 routine) and read the light at the star's offset.
Target field minus twin = the star. Twin minus other twin, same offset, nothing there = false-alarm level, measured on the same plate."""
import numpy as np,pandas as pd,json,os
from lib4 import *; from step6_measure import isolated,widths,fit,light; from step10_twinsub import subtract,lightmap,H,XT
S=json.load(open('stars.json')); P=pd.read_csv('plates.csv'); TW={'eri2':['T804511171','T804509981','T804509491'],'hyi':['APASS_J013617.3-594104','APASS_J013046.2-593934','APASS_J013002.4-593024']}
O=[]; raw=[]
for f,L in TW.items():
    s=S[f]; med=s['med']; c=census(f); cs=isolated(c,(s['target'],s['nb'])); oth=c[c.stdmag<17]; pmn=pmof(s['nb'])
    for p in P[(P.star==f)&(P.group=='late')].sort_values('t').itertuples():
        F=[]
        for n,fn in [(s['nb'],f'cut/{f}_{p.key}.fits.gz')]+[(n,f'cut/{f}twin{"" if i==0 else i+1}_{p.key}.fits.gz') for i,n in enumerate(L)]:
            x=c[c.ref_text==n].iloc[0]; a,d=(s['ra'],s['dec']) if n==s['nb'] else (x.ra_deg,x.dec_deg); fl=cs[np.maximum(abs(((cs.ra-a+180)%360-180)*np.cos(np.radians(d))),abs(cs.dec-d))*60<9.6]; q=Plate(fn,fl[fl.stdmag<14.9]); ctr=q.xy(*move(s['nra'],s['ndec'],pmn,p.t)) if n==s['nb'] else q.xy(x.ra_deg,x.dec_deg); F.append((n,q,fl,ctr,x))
        F=[z for z in F if z[1].bad[int(z[3][1])-60:int(z[3][1])+61,int(z[3][0])-60:int(z[3][0])+61].mean()<.02]   # drop twins that fall off the plate
        q0=F[0][1]; fw=np.nanmedian([widths(q,fl,med) for _,q,fl,_,_ in F]); r=max(3.,.35*fw)/PX; D=[];m=[]
        for _,q,fl,_,_ in F:
            for x in fl.itertuples(): D.append(q.ap(q.xy(x.ra,x.dec),r)/1.); m.append(x.stdmag)
        D,m=np.array(D),np.array(m); ok=np.isfinite(D)&(D>3*q0.sig*min(1,1.5/r)); pr=fit(D[ok],m[ok],2); z=(m-np.polyval(pr,np.log10(np.clip(D,1,None))))[ok&(abs(m-med)<2)]; spread=1.4826*np.median(abs(z)); lo,hi=D[ok].min(),D[ok].max(); v=q0.xy(*move(s['ra'],s['dec'],s['pm'],p.t))-F[0][3]
        near=lambda i:[F[i][1].xy(x.ra_deg,x.dec_deg)-F[i][3] for x in oth[(np.hypot(((oth.ra_deg-F[i][4].ra_deg+180)%360-180)*np.cos(np.radians(F[i][4].dec_deg)),oth.dec_deg-F[i][4].dec_deg)*3600<80)&~oth.ref_text.isin([F[i][0],s['target']])].itertuples()]
        M=[lightmap(q,pr,lo,hi,r) for _,q,_,_,_ in F]; u=10**(-.4*med); T=[];N=[]
        for i in range(len(F)):
            for j in range(1,len(F)):
                if i==j: continue
                try: d,E,A=subtract(M[i],F[i][3],v,near(i),M[j],F[j][3],near(j),med,1e-9)
                except Exception as e: continue
                (T if i==0 else N).append((d['e']/u,d['s']/u,d['k'],F[j][4].stdmag,d['peakoff']))
        T,N=np.array(T),np.array(N); 
        w=1/(T[:,1]**2+.05**2); A=np.median(T[:,0]); s0=np.sqrt(np.mean(N[:,0]**2)) ; 
        # glare noise grows with the brightness of the bright star: scale twin-twin noise by the target field's k
        s1=np.sqrt(np.mean((N[:,0]*np.median(T[:,2])/np.sqrt(np.clip(N[:,2],.2,5)))**2)); O.append(dict(star=f,plate=p.key,year=round(p.t,1),calib=int(ok.sum()),spread=spread,light=A,lights=' '.join('%.2f'%x for x in T[:,0]),nulls=' '.join('%.2f'%x for x in N[:,0]),noise=s1,snr=A/s1,mag=-2.5*np.log10(A)+med if A>0 else np.nan,lim3=med-2.5*np.log10(3*s1),k=np.median(T[:,2]),D_star=q0.ap(F[0][3]+v,r),Dmax=max(np.percentile(x[1].d,99.97) for x in F)))
O=pd.DataFrame(O); d=O.mag-O.star.map(lambda f:S[f]['med']); O['call']=np.where((O.snr>=4)&(abs(d)<=.5),'normal',np.where((O.snr>=4)&(d>.5)&(d<=1),'faint1',np.where(((O.snr>=3)&(d>1))|((O.snr<3)&(O.lim3>O.star.map(lambda f:S[f]['med'])+1)),'faint','no use'))); O.to_csv('measure4.csv',index=False); print(O.round(2).to_string())
