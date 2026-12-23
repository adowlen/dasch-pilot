"""Near misses, coverage of the flag rulings, star-years, statistics of the limit."""
import json,glob,re,os,numpy as np,pandas as pd,pickle,sys
sys.path.insert(0,'AUDIT')
import build as B
O='AUDIT/'; R=B.R
S=pd.read_csv(O+'counted_stars.csv',dtype={'star':str}); S=S[~S.offset].reset_index(drop=True)
# near misses
r=[]
for f in glob.glob(R+'runs/*dimming*/*/near_miss.json'):
    d=json.load(open(f)); r+=[dict(x,field=d['field']) for x in d['top']]
N=pd.DataFrame(r).drop_duplicates(['field','ref_text']).sort_values('depth',ascending=False); N[N.depth>=.6].to_csv(O+'near_misses.csv',index=False)
print(N[N.depth>=.6][['field','ref_text','start','end','depth','n_in','cover','maxgap','frac_faint','ok_series']].to_string())
print('near-miss depth>=0.5 lasting >=5y with cover>=.5, gap<=2.5, frac_faint>=.7:',((N.depth>=.5)&(N['cover']>=.5)&(N.maxgap<=2.5)&(N.frac_faint>=.7)).sum())
# flags: longest stretch in the window with no evidence of normal brightness
FL=[pd.read_csv(R+'runs/2026-12-23-missing-plate-search/flags.csv').assign(batch=0)]
RU=[pd.read_csv(R+'runs/2026-12-23-missing-plate-search/rulings.csv').rename(columns={'star_normal_on':'plates','proposed_ruling':'ruling'})]
for f in sorted(glob.glob(R+'runs/*dimming-batch*/missing_plate_rulings.csv')):
    x=pd.read_csv(f); x=x.rename(columns={'star_seen_on':'plates','proposed_ruling':'ruling'}); RU.append(x)
    b=int(re.search(r'batch(\d+)/',f).group(1)); FL.append(pd.read_csv(os.path.dirname(f)+'/missing_plate_flags.csv').assign(batch=b))
FL=pd.concat(FL)[['batch','field','star','start','end','median']]; RU=pd.concat(RU).groupby('star').agg(plates=('plates',lambda s:' '.join(str(v) for v in s if v==v)),ruling=('ruling','first'))
files={}
for d in ['dimall','off14','off15','b9','b11','b12','b14','b15','off','dim','dim2']:
    for p in glob.glob(f'WORK/{d}/lc/*.json.gz'): files.setdefault(os.path.basename(p)[:-8],p)
off=set(pd.read_csv(R+'data/offset-entries/offset_entries.csv').star); o=[]
for q in FL.itertuples():
    p=files.get(q.star)
    if q.star in off: continue
    if not p: o.append(dict(star=q.star,note='no light curve here')); continue
    B.path=lambda b,n:files[n]; _,z=B.load((0,q.star)); g=z['nm']&~z['wr']; med=np.median(z['m'][g&(z['st']==2)])
    want={re.match(r'([a-z]+)0*(\d+)$',w).groups() for w in RU.plates.get(q.star,'').split() if re.match(r'([a-z]+)0*(\d+)$',w)}
    seen=np.array([(a,str(b)) in want for a,b in zip(z['ser'],z['pl'])])
    nrm=(g&(z['st']==2)&(abs(z['m']-med)<.5))|seen; t=z['t'][nrm]; w=t[(t>q.start)&(t<q.end)]
    # extend to nearest normal detections either side
    e=np.r_[max(t[t<=q.start],default=q.start),w,min(t[t>=q.end],default=q.end)]; k=np.argmax(np.diff(e))
    o.append(dict(batch=q.batch,field=q.field,star=q.star,start=q.start,end=q.end,ruling=RU.ruling.get(q.star),viewed_matched=int(seen.sum()),normal_in=len(w),gap=round(float(np.diff(e)[k]),1),gap_from=round(float(e[k]),1),gap_to=round(float(e[k+1]),1)))
F=pd.DataFrame(o); F.to_csv(O+'flag_gaps.csv',index=False); print(F.to_string()); print('flags still with >=5 yr and no normal evidence',(F.gap>=5).sum(),'of',len(F))
# star-years
from scipy import stats
I=pd.read_csv(O+'all_injections.csv',dtype={'star':str}); I=I[~I.excluded]
D=pickle.load(open(O+'lc_cache.pkl','rb')); cov={}
for k,z in D.items():
    g=z['nm']&~z['wr']; u=g&(z['st']==2)
    if u.sum()<100: continue
    t=z['t']; med=np.median(z['m'][u]); dp=g&(z['st']!=1)&(z['lim']>=med+.75); y=np.floor(t[dp]); n=pd.Series(y).value_counts(); cov[k]=(t[u][0],t[u][-1],len(n),(n>=3).sum())
C=pd.DataFrame(cov,index=['T0','T1','ycov','ycov3']).T; print('span mean',(C['T1']-C['T0']).mean(),'years with a deep plate',C.ycov.mean(),'>=3',C.ycov3.mean(),'stars',len(C))
span=(S.t1-S.t0); m=S.star.isin(C.index)&span.notna(); ratio=(C.reindex(S.star[m]).eval('T1-T0').values/span[m].values).mean(); S['span']=np.where(S.star.isin(C.index),C.reindex(S.star).eval('T1-T0').values,span*ratio); print('ratio non-meteor span',ratio)
nst=len(S); print('raw star-years',S.span.sum(),'covered star-years ~',S.span.sum()*C.ycov.mean()/(C['T1']-C['T0']).mean())
S['grp']=np.where(S.batch<7,0,S.batch); I['hit']=I.v2|I.missing
def erate(cL): return sum((S.span-6-L).clip(lower=0).sum()*c for L,c in cL.items())/len(cL)
c=I.groupby('years').hit.mean(); E1=erate(c); print('effective star-years (project catch)',E1,'rate UL per star-yr',2.996/E1,'= 1 per',E1/2.996); 
for L in c.index: e=(S.span-6-L).clip(lower=0).sum()*c[L]; print(L,'eff star-yr',round(e),'UL/1e6 star-yr',round(2.996e6/e,1))
# statistics
n=len(I); k=I.hit.sum(); cl=I.assign(k=I.star).groupby('k').hit.agg(['sum','size']); p=k/n; se=np.sqrt(((cl['sum']-p*cl['size'])**2).sum())/n; print('catch',p,'cluster se',se)
rng=np.random.default_rng(0); Nst=S.groupby('grp').size(); a=I.groupby('batch').hit.agg(['sum','size'])
eff=sum(Nst[b]*rng.beta(a['sum'][b]+1,a['size'][b]-a['sum'][b]+1,20000) for b in a.index); x=np.linspace(4e-4,7e-4,3001); like=np.array([np.exp(-v*eff).mean() for v in x]); print('UL with binomial catch error',x[np.argmin(abs(like-.05))],'plain',2.9957/eff.mean())
for s in (.1,.2,.3):
    e2=eff.mean()*np.clip(rng.normal(1,s,200000),.05,None); like=np.array([np.exp(-v*e2).mean() for v in np.linspace(4e-4,3e-3,1500)]); print('systematic',s,np.linspace(4e-4,3e-3,1500)[np.argmin(abs(like-.05))])
# reweight batches 7-16 to an even mix
g=I[I.batch>=7].groupby(['batch','years','depth']).hit.mean().unstack([1,2]); print('even-mix UL', 2.9957/ (4314*I[I.batch==0].groupby(['years','depth']).hit.mean().mean()+sum(Nst[b]*np.nanmean(g.loc[b]) for b in g.index)))
# offsets and mags
S['mg']=pd.cut(S.stdmag,[9.99,11,12,13,14]); mg=S.set_index('star').mg; print(I.assign(mg=I.star.map(mg)).groupby('mg',observed=True).hit.agg(['mean','size']),S.groupby('mg',observed=True).size())
I['era']=pd.cut(I.start,[1880,1900,1915,1930,1940,1950,1960,1970,1985]); print(I.groupby('era',observed=True).hit.agg(['mean','size']))
print('stars with zero hits in all',(cl['sum']==0).mean())
