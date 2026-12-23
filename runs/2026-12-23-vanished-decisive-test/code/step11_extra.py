"""Extra, outside the 12-plate rule and never counted in a ruling: every other deep 1950s sharp-camera (b, mf) plate for eri2 and hyi.
And: do real stars in the same kind of glare, in any of the project's fields, get listed by DASCH? (light curves only)"""
import sys,os,json,glob,base64,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'REPO/code'); from run_missing_plate_search import post; import measure_dimming_recovery as R
from step3_comps import full; S=json.load(open('stars.json')); SC=json.load(open('scales.json')); P=pd.read_csv('plates.csv'); J=[]
for f in ('eri2','hyi'):
    s=S[f]; a=full(s['target']); w=a[a.ok&(a.lim>=s['med']+.75)&(a.t>=1950)&a.ser.isin(['b','mf'])&~a.key.isin(P[P.star==f].key)].drop_duplicates('plate_number')
    for p in w.itertuples(): J.append(dict(star=f,group='extra',key=p.key,series=p.ser,plate_number=int(p.plate_number),solution_number=int(p.solution_number),t=p.t,lim=p.lim,scale=SC[p.ser],m=p.m))
J=pd.DataFrame(J); J.to_csv('plates_extra.csv',index=False); print(J.round(2).to_string())
def g(p):
    fn=f"cut/{p.star}_{p.key}.fits.gz"; s=S[p.star]
    if os.path.exists(fn): return 0
    try: b=post('cutout',{'plate_id':'%s%05d'%(p.series,p.plate_number),'solution_number':int(p.solution_number),'center_ra_deg':s['ra'],'center_dec_deg':s['dec']})
    except SystemExit: return 5
    open(fn,'wb').write(base64.b64decode(b)); return 1
with ThreadPoolExecutor(5) as ex: n=sum(ex.map(g,J.itertuples()))
open('requests.log','a').write(f'cutout {n}\n'); A=[]
for fn in glob.glob('REPO/runs/*dimming*/*/census.json'):
    c=pd.DataFrame(json.load(open(fn))['sources'].values()).reset_index(drop=True)
    for k in ('ra_deg','dec_deg','stdmag'): c[k]=pd.to_numeric(c[k],errors='coerce')
    ra,dec,mag=c.ra_deg.values,c.dec_deg.values,c.stdmag.values; fld=fn.split('/')[-2]
    if fld in S and False: continue
    for f,s in S.items():
        nbm={'eri2':8.05,'hyi':9.6,'aps':10.61,'cha':10.48}[f]
        for i in np.where(abs(mag-nbm)<(1. if f=='eri2' else .6))[0]:
            r=np.hypot(((ra-ra[i]+180)%360-180)*np.cos(np.radians(dec[i])),dec-dec[i])*3600
            for j in np.where((abs(r-s['s0'])<4)&(abs(mag-s['med'])<.6))[0]:
                if c.ref_text[j]==s['target']: continue
                r2=np.hypot(((ra-ra[j]+180)%360-180)*np.cos(np.radians(dec[j])),dec-dec[j])*3600
                if ((r2>1)&(r2<60)&(mag<mag[j]+1.5)&(np.arange(len(c))!=i)).any(): continue
                A.append(dict(like=f,field=fld,dec=dec[j],a=c.ref_text[j],mag=mag[j],nbmag=mag[i],sep=r[j],num=int(c.ref_number[j]),gsc=int(c.gsc_bin_index[j]),miss=abs(mag[j]-s['med'])+abs(mag[i]-nbm)+abs(r[j]-s['s0'])/5))
A=pd.DataFrame(A).drop_duplicates(['like','a']); print(A.groupby('like').size()); A=A.sort_values('miss').groupby('like').head(8).sort_values(['like','miss']); 
with ThreadPoolExecutor(5) as ex: ok=list(ex.map(R.fetch,[('.',x.a,x.num,x.gsc) for x in A.itertuples()]))
open('requests.log','a').write(f'lightcurve {len(A)}\n'); A=A[ok]; T=[]
for x in A.itertuples():
    try: b=full(x.a)
    except Exception as e: print(x.a,e); continue
    d=b[b.ok&(b.lim>=x.mag+.75)]; n=lambda w:(int((w&d.use&(abs(d.m-x.mag)<1)).sum()),int(w.sum())); sharp=d.scale if 'scale' in d else d.ser.map(SC)
    T.append(dict(like=x.like,field=x.field,star=x.a,mag=x.mag,nbmag=x.nbmag,sep=x.sep,sharp_pre50=n((sharp<200)&(d.t<1950)),coarse_pre50=n((sharp>300)&(d.t<1950)),damon70s80s=n(d.ser.isin(['dsb','dnb','dsy','dny'])&(d.t>1965))))
T=pd.DataFrame(T); T.to_csv('analog_listing.csv',index=False); print(T.round(2).to_string())
