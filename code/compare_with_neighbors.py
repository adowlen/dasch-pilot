"""Star against comparison stars, plate by plate, for candidates/dim_ind_J220044_dossier.md. Usage: compare_with_neighbors.py (run in an empty work folder; public API)"""
import os,sys,json,gzip,csv,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); os.makedirs('lc',exist_ok=True); import measure_dimming_recovery as R; from run_missing_plate_search import WRONG
c=pd.DataFrame(json.load(open(HERE+'/../runs/2026-12-23-dimming-batch9/ind/census.json'))['sources'].values())
for k in ('ra_deg','dec_deg','stdmag','color'): c[k]=c[k].astype(float)
S='APASS_J220044.7-542312'; q=c[c.ref_text==S].iloc[0]; c['s']=np.hypot((c.ra_deg-q.ra_deg)*np.cos(np.radians(q.dec_deg)),c.dec_deg-q.dec_deg)*60
n=c[(c.s<30)&c.stdmag.between(12.3,14)&(c.ref_text!=S)&c.color.between(.7,2.5)].sort_values('s').head(16); print(n[['ref_text','stdmag','color','s']].round(2).to_string())
with ThreadPoolExecutor(5) as ex: print(sum(ex.map(R.fetch,[('.',x.ref_text,x.ref_number,x.gsc_bin_index) for x in list(n.itertuples())+[q]])))
def cur(s):
    t,ser,lim,m,use,nm=R.load('.',s); r=json.load(gzip.open('lc/'+s+'.json.gz')); h=r[0].split(','); d=list(csv.reader(r[1:])); i=[h.index(x) for x in ('series','plate_number','solution_number')]
    return pd.DataFrame(dict(key=['%s%s_%s'%tuple(x[k] for k in i) for x in d],t=t,ser=ser,lim=lim,m=m,use=use,ok=nm)).drop_duplicates('key').set_index('key')
a=cur(S); X={x:cur(x) for x in n.ref_text}; D=pd.DataFrame({k:(v.m-v.m[v.use].median()).reindex(a.index) for k,v in X.items()})
a['c']=D.median(axis=1); a['csd']=D.std(axis=1); a['nc']=D.notna().sum(axis=1); med=a.m[a.use].median(); a['d']=a.m-med-a.c
pd.to_pickle((a,D),'ind.pkl'); g=a[a.ok&a.m.notna()&(a.nc>=4)]; print('differential scatter (robust)',1.4826*(g.d-g.d.median()).abs().median(),len(g))
print(g[g.d>.7][['t','ser','lim','m','c','csd','nc','d','use']].round(2).to_string())
g=g.assign(y=(g.t*2//1)/2); b=g[g.csd<.5].groupby('y').d.agg(['size','median']); print(b[(b['size']>=2)&(b['median'].abs()>.3)].round(2).to_string())
print(a[(a.t>1904.3)&(a.t<1910)&a.ok&((a.m.notna())|(a.lim>13.6))][['t','ser','lim','m','c','nc','csd','d','use']].round(2).to_string())
