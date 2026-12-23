"""Light at the star after removing the neighbour's glare. Written before looking at any number.

Method, per plate:
 - positions corrected for proper motion and for the plate's own small offset (isolated catalogue stars).
 - brightness in a small aperture (radius 0.35 x the comparison stars' image width, at least 3 arcsec).
 - isolated catalogue stars on the same cutout (mag within 2.2 of the star, or as bright as the neighbour) give plate darkness -> light, a smooth
   curve (quadratic in log darkness), so glare and star can be subtracted in units of light, not darkness.
 - light at the star minus (A) the mirror point through the neighbour, (B) the median of the ring at the same distance (more than 60 deg from the star,
   avoiding catalogued stars brighter than 16.5).  Ring scatter = noise.
 - call:  normal  = ring excess >= 4 sigma, and the ring and mirror magnitudes average within 0.5 mag of the star's usual DASCH magnitude
          faint1  = 0.5 to 1.0 mag fainter;  faint = more than 1 mag fainter, or no excess (<3 sigma) on a plate whose 3-sigma limit is deeper than usual+1
          no use  = anything else (3-sigma limit too shallow, or excess too bright: glare not removed)
 - leave-one-out scatter of the comparison stars gives the comparison spread.
"""
import sys,json,numpy as np,pandas as pd
from lib4 import *
def curve(q,cs,r):
    D=np.array([q.ap(q.xy(x.ra,x.dec),r) for x in cs.itertuples()]); m=cs.stdmag.values; ok=np.isfinite(D)&(D>3*q.sig*min(1,1.5/r)); return D,m,ok
def fit(D,m,deg):
    p=np.polyfit(np.log10(D),m,deg)
    for _ in range(3):
        z=m-np.polyval(p,np.log10(D)); s=1.4826*np.median(abs(z-np.median(z)))+.05; k=abs(z)<3*s; p=np.polyfit(np.log10(D[k]),m[k],deg)
    return p
def light(D,p,Dlo,Dhi):
    D=np.asarray(D,float); L=np.log10(np.clip(D,Dlo,None)); e=10**(-.4*np.polyval(p,L)); e0=10**(-.4*np.polyval(p,np.log10(Dlo))); return np.where(D<Dlo,e0*D/Dlo,e)   # linear below the faintest calibrator
def measure(q,t,b,cs,med,others,fw):
    r=max(3.,.35*fw)/PX; D,m,ok=curve(q,cs,r); near=ok&(abs(m-med)<2.2)
    if near.sum()<5: return dict(call='no use',why='few comparison stars',ncal=int(near.sum()))
    deg=2 if ok.sum()>=8 else 1; p=fit(D[ok],m[ok],deg); g=np.linspace(np.log10(D[ok].min()),np.log10(D[ok].max()),50)
    if deg==2 and (np.diff(np.polyval(p,g))>0).any(): p=fit(D[ok],m[ok],1)
    res=(m-np.polyval(p,np.log10(np.clip(D,1,None))))[near]; spread=1.4826*np.median(abs(res-np.median(res)))
    Lo,Hi=D[ok].min(),D[ok].max(); v=t-b; R=np.hypot(*v); a0=np.arctan2(v[1],v[0]); A=[];
    for a in np.arange(60,301,10):
        c=b+R*np.array([np.cos(a0+np.radians(a)),np.sin(a0+np.radians(a))])
        if len(others) and np.hypot(*(others-c).T).min()<max(9/PX,.5*fw/PX): continue
        A.append(q.ap(c,r))
    A=np.array(A,float); Dt=q.ap(t,r); Dm=q.ap(b-v,r); T=light(Dt,p,Lo,Hi); ring=light(A,p,Lo,Hi); mir=light(Dm,p,Lo,Hi); s=max(1.4826*np.median(abs(ring-np.median(ring))),light(q.sig*min(1,1.5/r),p,Lo,Hi)); eR=T-np.median(ring); eM=T-mir; mg=lambda e:float(-2.5*np.log10(e)) if e>0 else np.nan
    o=dict(mag_ring=mg(eR),mag_mirror=mg(eM),snr=eR/s,rank=float((ring<T).mean()),lim3=mg(3*s),spread=spread,ncal=int(near.sum()),D_star=Dt,D_ring=np.median(A),D_mirror=Dm,Dmax=Hi,ap_arcsec=r*PX)
    e=(eR+eM)/2; M=mg(e) if e>0 else np.nan; o['mag']=M; d=M-med if np.isfinite(M) else np.inf
    if o['snr']>=4 and abs(d)<=.5: o['call']='normal'
    elif o['snr']>=4 and .5<d<=1: o['call']='faint1'
    elif (o['snr']>=3 and d>1) or (o['snr']<3 and o['lim3']>med+1): o['call']='faint'
    else: o['call']='no use'
    return o
def widths(q,cs,med):
    w=[]
    for x in cs[abs(cs.stdmag-med)<1.5].itertuples():
        c=q.xy(x.ra,x.dec); i,j=int(round(c[1])),int(round(c[0])); k=20
        if not(k<i<q.d.shape[0]-k and k<j<q.d.shape[1]-k): continue
        z=q.d[i-k:i+k+1,j-k:j+k+1]; pk=z[k-2:k+3,k-2:k+3].mean()
        if pk<4*q.sig: continue
        L,_=nd.label(nd.gaussian_filter(z,1)>pk/2); n=(L==L[k,k]).sum() if L[k,k] else 0
        if n: w.append(2*np.sqrt(n/np.pi)*PX)
    return float(np.median(w)) if w else np.nan
def isolated(c,ex):
    ra,dec,mag=c.ra_deg.values,c.dec_deg.values,c.stdmag.values; K=[]
    for i in range(len(c)):
        if not(8<mag[i]<15.8) or c.ref_text.values[i] in ex: continue
        r=np.hypot(((ra-ra[i]+180)%360-180)*np.cos(np.radians(dec[i])),dec-dec[i])*3600; w=(r>1)
        if ((r<40)&w&(mag<mag[i]+1.8)).any() or ((r<90)&w&(mag<mag[i]-2)).any() or ((r<150)&w&(mag<mag[i]-5)).any(): continue
        K.append(i)
    return c.iloc[K].rename(columns={'ra_deg':'ra','dec_deg':'dec'})
if __name__=='__main__':
    S=json.load(open('stars.json')); P=pd.read_csv('plates.csv'); O=[]
    for f,s in S.items():
        c=census(f); u=np.maximum(abs(((c.ra_deg-s['ra']+180)%360-180)*np.cos(np.radians(s['dec']))),abs(c.dec_deg-s['dec']))*60; c=c[u<11].reset_index(drop=True); pmn=pmof(s['nb']); cs=isolated(c,(s['target'],s['nb'])); cb=cs[cs.stdmag.between(9.5,13.7)]; oth=c[(c.stdmag<16.5)&~c.ref_text.isin([s['target'],s['nb']])]
        print(f,'calibrators',len(cs),'within 1 mag',int((abs(cs.stdmag-s['med'])<1).sum()))
        for p in P[P.star==f].itertuples():
            q=Plate(f'cut/{f}_{p.key}.fits.gz',cb); t=q.xy(*move(s['ra'],s['dec'],s['pm'],p.t)); b=q.xy(*move(s['nra'],s['ndec'],pmn,p.t)); fw=widths(q,cs,s['med']); fw=12. if not np.isfinite(fw) else fw
            o=measure(q,t,b,cs,s['med'],np.array([q.xy(x.ra_deg,x.dec_deg) for x in oth.itertuples()]),fw); O.append(dict(star=f,plate=p.key,year=round(p.t,1),series=p.series,group=p.group,limit=round(p.lim,1),listed=p.m,width=fw,off=np.hypot(*q.off)*PX,noff=q.noff,usual=s['med'],**o))
    O=pd.DataFrame(O); O.to_csv('measure.csv',index=False); print(O[['star','group','plate','year','limit','listed','width','off','mag_ring','mag_mirror','mag','snr','lim3','spread','ncal','D_star','D_ring','D_mirror','call']].sort_values(['star','group','year']).round(1).to_string())
