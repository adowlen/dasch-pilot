"""Fetch light curves of the 4 targets and everything catalogued within 60 arcsec; print detections by series/year."""
import sys,json,glob,gzip,csv,re,os,importlib.util,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'REPO/code'); import measure_dimming_recovery as R; from run_missing_plate_search import WRONG
T={'eri2':'APASS_J020503.8-494055','hyi':'S012301255','aps':'S2100101335','cha':'APASS_J073432.5-824650'}
src=open(os.path.join(os.path.dirname(importlib.util.find_spec('daschlab').origin),'series.py')).read(); SC={m[1]:float(m[2]) for m in re.finditer(r'_add\(\s*"([\w-]+)",\s*SeriesKind\.\w+,\s*([\d.]+)',src)}
json.dump(SC,open('scales.json','w'))
def census(f):
    c=pd.DataFrame(json.load(open(glob.glob(f'REPO/runs/2026-12-23-dimming-batch*/{f}/census.json')[0]))['sources'].values())
    for k in ('ra_deg','dec_deg','stdmag','color'): c[k]=pd.to_numeric(c[k],errors='coerce')
    return c
def sep(r,d,a,b): return np.hypot(((r-a+180)%360-180)*np.cos(np.radians(b)),d-b)*3600
jobs=[]
for f,n in T.items():
    c=census(f); q=c[c.ref_text==n].iloc[0]; c['s']=sep(c.ra_deg,c.dec_deg,q.ra_deg,q.dec_deg); nb=c[c.s<75].sort_values('s')
    print('\n###',f,'\n',nb[['ref_text','stdmag','color','s','ra_deg','dec_deg']+[x for x in ('pm_ra_masyr','pm_dec_masyr') if x in nb]].to_string()); jobs+=[('.',x.ref_text,x.ref_number,x.gsc_bin_index) for x in nb.itertuples()]
    if f=='eri2': print(c.columns.tolist())
new=[j for j in jobs if not os.path.exists('lc/'+j[1]+'.json.gz')]
with ThreadPoolExecutor(5) as ex: print('fetched',sum(ex.map(R.fetch,new)),'of',len(new))
open('requests.log','a').write(f'lightcurve {len(new)}\n')
for f,n in T.items():
    r=json.load(gzip.open(f'lc/{n}.json.gz')); d=pd.DataFrame(list(csv.reader(r[1:])),columns=r[0].split(',')); t,ser,lim,m,use,nm=R.load('.',n)
    if f=='eri2': print(d.columns.tolist())
    bad=np.array([(a,int(b)) in WRONG for a,b in zip(ser,d.plate_number)]); u=use&nm&~bad
    print('\n==',f,'raw det',np.isfinite(m).sum(),'good',u.sum(),'all good incl meteor',use.sum(),'wrong-date rows',bad.sum(),'median',np.nanmedian(m[u]) if u.any() else None)
    a=pd.DataFrame(dict(s=ser,t=t,lim=lim,m=m,u=u,raw=np.isfinite(m))); med=np.nanmedian(m[u]); a['deep']=(a.lim>=med+.75)&nm&~bad; a['late']=a.t>=1950
    g=a.groupby('s').agg(scale=('s',lambda x:SC.get(x.iloc[0])),rows=('t','size'),raw=('raw','sum'),good=('u','sum'),t0=('t','min'),t1=('t','max')); g['deep_early']=a[a.deep&~a.late].groupby('s').size(); g['deep_late']=a[a.deep&a.late].groupby('s').size(); g['late_rows']=a[a.late].groupby('s').size(); g['raw_late']=a[a.late&a.raw].groupby('s').size(); g['last_good']=a[a.u].groupby('s').t.max()
    print(g[(g.raw>0)|(g.late_rows>0)].fillna(0).round(1).to_string()); print(a[a.u].assign(p=d.plate_number[u])[['s','p','t','lim','m']].round(1).to_string() if u.sum()<30 else '')
