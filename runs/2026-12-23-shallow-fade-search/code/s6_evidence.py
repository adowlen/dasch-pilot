"""Step 6: evidence for every event: cameras, comparison stars of the same color, neighbors, lost detections, position shift."""
import sys,pickle,json,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'WORK/shallow'); from common import *
C,SER=pickle.load(open(OUT+'cache/curves.pkl','rb')); inv={v:str(k) for k,v in SER.items()}; S=pd.read_pickle(OUT+'cache/stars.pkl').set_index('ref_text'); cen=pd.read_pickle(OUT+'cache/census.pkl'); cen['stdmag']=cen.stdmag.astype(float)
E=pd.read_pickle(OUT+'cache/fades.pkl'); E=E[~E.field.isin(['ind','ser'])]; out=[]
Y={}
def ycurve(s):
    if s not in Y: c=C[s]; e,nv,z,sg,_=run(c,1,0,1,99,full=True); Y[s]=c['x']-z[c['ser']]
    return Y[s]
for q in E.itertuples():
    c=C[q.star]; y=ycurve(q.star); t=c['tn'][c['night']]; w=(t>=q.t0-1e-6)&(t<=q.t1+1e-6); s=S.loc[q.star]; print('\n=====',q.star,q.field,'mag',round(float(s.stdmag),2),'color',s.color,'RA/Dec',s.ra_deg,s.dec_deg,'%.2f-%.2f'%(q.t0,q.t1),'depth %.2f score %.2f nights %d'%(q.depth,q.score,q.nights),'before %.2f after %.2f'%(q.before,q.after))
    cams={inv[k]:(int(len(np.unique(c['night'][w&(c['ser']==k)]))),round(float(np.median(y[w&(c['ser']==k)])),2)) for k in np.unique(c['ser'][w])}; print(' cameras in window (nights, median):',cams,'csd',np.round(np.median(c['csd'][w]),2))
    print(pd.DataFrame(dict(t=t[w],key=c['key'][w],y=y[w],csd=c['csd'][w],n=c['ncomp'][w])).round(2).to_string())
    keys=set(c['key'][w]); tab=[]
    for s2,c2 in C.items():
        if c2['field']!=q.field or s2==q.star: continue
        k=np.isin(c2['key'],list(keys)); 
        if k.sum()<max(3,.5*len(keys)): continue
        tab.append((s2,float(S.stdmag[s2]),float(S.color[s2]),np.median(ycurve(s2)[k]),int(k.sum()),np.hypot((S.ra_deg[s2]-s.ra_deg)*np.cos(np.radians(s.dec_deg)),S.dec_deg[s2]-s.dec_deg)*60))
    T=pd.DataFrame(tab,columns=['star','mag','color','med','n','sep_arcmin']); near=T[(abs(T.mag-s.stdmag)<1)]; col=near[abs(near.color-s.color)<=.3].sort_values('sep_arcmin') if np.isfinite(s.color) else near
    cs=col.head(20); print(' same plates, other stars: all',len(T),'median %.2f'%T.med.median(),'max %.2f'%T.med.max(),'| similar mag+color',len(col),'nearest-20 median %.2f'%cs.med.median(),'max %.2f'%cs.med.max(),'share at half depth or more %.2f'%(cs.med>=q.depth/2).mean()); print(T.sort_values('med',ascending=False).head(5).round(2).to_string())
    slope=np.polyfit(near.color[near.color.notna()],near.med[near.color.notna()],1) if near.color.notna().sum()>5 else [np.nan,np.nan]; print(' color slope',np.round(slope,2),'predicted for this star',round(float(np.polyval(slope,s.color)),2))
    r=np.hypot(((cen.ra_deg-s.ra_deg+180)%360-180)*np.cos(np.radians(s.dec_deg)),cen.dec_deg-s.dec_deg)*3600; nb=cen[(r<60)&(r>.5)].assign(sep=r).drop_duplicates('ref_text').sort_values('sep'); print(' neighbors within 60":'); print(nb[['ref_text','stdmag','color','sep']].round(2).to_string())
    flux=(10**(-.4*(nb.stdmag-s.stdmag))).where(nb.stdmag<90,0).sum(); brighter=bool((nb.stdmag<s.stdmag).any())
    F=pd.read_pickle(OUT+f'cache/raw_{q.field}.pkl'); F=F[F.star==S.index.get_loc(q.star)].copy(); F['t']=2000+(F.jd-2451545)/365.25; med=F.m[F.use].median(); deep=F.lim>=med+q.depth+.3; iw=F.t.between(q.t0-.003,q.t1+.003); miss=F.m.isna()
    dv=dict(deep_in=int((deep&iw).sum()),deep_missing_in=int((deep&iw&miss).sum()),deep_out=int((deep&~iw).sum()),deep_missing_out=int((deep&~iw&miss).sum())); fl=F[iw&~miss&~F.use]; print(' ',dv,'rejected detections in window',len(fl),'their raw offset from the usual',(fl.m-med).round(2).tolist()[:15])
    u=F[F.use]; a,b=u[u.t.between(q.t0-.003,q.t1+.003)],u[~u.t.between(q.t0-.003,q.t1+.003)]; print('  position in/out (arcsec)',a.raoff.median().round(1),a.deoff.median().round(1),'|',b.raoff.median().round(1),b.deoff.median().round(1),' fwhm deg in/out',a.fwhm.median(),b.fwhm.median(),' plate-center dist',a.pcd.median(),b.pcd.median())
    out.append(dict(star=q.star,field=q.field,ra_deg=s.ra_deg,dec_deg=s.dec_deg,stdmag=s.stdmag,color=s.color,start=q.t0,end=q.t1,depth=q.depth,score=q.score,nights=int(q.nights),cameras_agreeing=int(q.nagree),cameras_disagreeing=int(q.ndisagree),cameras=json.dumps(cams),before=q.before,after=q.after,**dv,same_color_comparisons=len(cs),same_color_median=cs.med.median(),same_color_max=cs.med.max(),neighbor_brighter_60=brighter,neighbor_flux_60=flux,nearest_neighbor_arcsec=nb.sep.min() if len(nb) else np.nan))
pd.DataFrame(out).to_pickle(OUT+'cache/evidence.pkl')
