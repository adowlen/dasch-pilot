"""Comparison stars in the cutout (relaxed isolation) + their light curves; then plate selection, written BEFORE any plate is viewed."""
import sys,json,glob,gzip,csv,os,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'REPO/code'); import measure_dimming_recovery as R; from run_missing_plate_search import WRONG
S=json.load(open('stars.json')); SC=json.load(open('scales.json'))
def sep(r,d,a,b): return np.hypot(((r-a+180)%360-180)*np.cos(np.radians((d+b)/2)),d-b)*3600
def full(n):
    r=json.load(gzip.open(f'lc/{n}.json.gz')); d=pd.DataFrame(list(csv.reader(r[1:])),columns=r[0].split(',')); t,ser,lim,m,use,nm=R.load('.',n)
    bad=np.array([(a,int(b)) in WRONG for a,b in zip(ser,d.plate_number)]); d=d.assign(t=t,ser=ser,lim=lim,m=m,use=use&nm&~bad,ok=nm&~bad,key=d.series+d.plate_number+'_'+d.solution_number)
    for c in ('ra_deg','dec_deg','fwhm_deg','pm_ra_masyr','pm_dec_masyr','ra_cat_corrected','dec_cat_corrected','aflags','blended_mag'): d[c]=pd.to_numeric(d[c],errors='coerce')
    return d
if __name__=='__main__':
    need=[]
    for f,s in S.items():
        c=pd.DataFrame(json.load(open(glob.glob(f'REPO/runs/2026-12-23-dimming-batch*/{f}/census.json')[0]))['sources'].values())
        for k in ('ra_deg','dec_deg','stdmag','color'): c[k]=pd.to_numeric(c[k],errors='coerce')
        ra,dec,mag=c.ra_deg.values,c.dec_deg.values,c.stdmag.values; C=[]
        for i in np.where((abs(mag-s['med'])<1.3))[0]:
            dx=((ra[i]-s['ra']+180)%360-180)*np.cos(np.radians(s['dec']))*60; dy=(dec[i]-s['dec'])*60
            if max(abs(dx),abs(dy))>9.2 or np.hypot(dx,dy)<1.2: continue
            r2=sep(ra,dec,ra[i],dec[i]); w=r2>1
            if ((r2<40)&w&(mag<mag[i]+1.5)).any() or ((r2<100)&w&(mag<mag[i]-3)).any(): continue
            C.append(dict(ref=c.ref_text[i],mag=mag[i],color=c.color[i],ra=ra[i],dec=dec[i],num=int(c.ref_number[i]),gsc=int(c.gsc_bin_index[i])))
        C=sorted(C,key=lambda x:abs(x['mag']-s['med']))[:12]; s['comps']=C; need+=[('.',x['ref'],x['num'],x['gsc']) for x in C]
    new=[j for j in need if not os.path.exists('lc/'+j[1]+'.json.gz')]
    with ThreadPoolExecutor(5) as ex: ok=list(ex.map(R.fetch,new))
    open('requests.log','a').write(f'lightcurve {len(new)}\n'); print('comparison curves',sum(ok),'of',len(new))
    P=[]
    for f,s in S.items():
        a=full(s['target']); med=s['med']; L=[]
        for x in s['comps']:
            b=full(x['ref']); x['dasch']=float(np.median(b.m[b.use])) if b.use.any() else None; x['n']=int(b.use.sum()); L.append(b[np.isfinite(b.m)][['key','m','use','fwhm_deg']].assign(ref=x['ref']))
        L=pd.concat(L); fw=(L.groupby('key').fwhm_deg.median()*3600); ns=L.groupby('key').size(); a['fw']=a.key.map(fw); a['ncomp']=a.key.map(ns).fillna(0); a['scale']=a.ser.map(SC)
        print('\n##',f,'pm',a.pm_ra_masyr.median(),a.pm_dec_masyr.median(),'comps',[(x['ref'][-14:],round(x['mag'],1),x['dasch'] and round(x['dasch'],2),x['n']) for x in s['comps']])
        pmr,pmd=a.pm_ra_masyr.median(),a.pm_dec_masyr.median(); s['pm']=[pmr,pmd]
        deep=a.ok&(a.lim>=med+.75)&~np.isfinite(a.m); a['listed']=a.use; e0,e1=a.t[a.use].min(),a.t[a.use].max()
        def pick(w,n,sk=('scale','fw','lim')): 
            q=a[w].copy(); q['fw']=q.fw.fillna(999); q=q.sort_values(['scale','fw']).drop_duplicates('plate_number'); return q.head(n)
        sel=[]
        for d in (1950,1970,1980): q=pick(deep&(a.t>=d)&(a.t<d+10)&(a.t>=1950),4); sel.append(q.assign(group='late'))
        got=pd.concat(sel)
        if len(got)<12: q=pick(deep&(a.t>=1950)&~a.key.isin(got.key),12-len(got)); sel.append(q.assign(group='late'))
        # early unlisted: 4 sharpest, plus 4 sharpest from the coarse cameras (300+ arcsec/mm) that match the late archive; both inside the years of the early detections
        e=deep&(a.t>=e0)&(a.t<=min(e1,1950)); q=pick(e,4); sel.append(q.assign(group='early_unlisted')); sel.append(pick(e&(a.scale>300)&~a.key.isin(q.key),4).assign(group='early_unlisted'))
        # early listed: sharpest from each of the listing cameras, taken in turn
        u=a[a.use&(a.t<1950)&(a.lim>=med+.75)].copy(); u['fw']=u.fw.fillna(999); u=u.sort_values(['scale','fw']); u['k']=u.groupby('ser').cumcount(); sel.append(u.sort_values(['k','scale']).head(4).assign(group='early_listed'))
        z=pd.concat(sel); z=z.assign(star=f); print(z[['group','key','t','lim','scale','fw','ncomp','m']].round(2).to_string()); P.append(z[['star','group','key','series','plate_number','solution_number','mosaic_number','t','lim','scale','fw','ncomp','m','ra_deg','dec_deg']])
    pd.concat(P).to_csv('plates.csv',index=False); json.dump(S,open('stars.json','w'),default=float)
