"""Same star counted twice? Close pairs, and pairs whose light curves share the same plate measurements; also neighbour light."""
import json,glob,numpy as np,pandas as pd,re,collections,pickle
from scipy.spatial import cKDTree
O='AUDIT/'; R='REPO/'
S=pd.read_csv(O+'counted_stars.csv',dtype={'star':str}); S=S[~S.offset].reset_index(drop=True)
xyz=lambda r,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(r)),np.cos(np.radians(d))*np.sin(np.radians(r)),np.sin(np.radians(d))]
X=xyz(S.ra.values,S.dec.values); T=cKDTree(X); as2=1/206265
for r in (3,5,8,12,15,20,30,45): print('pairs within',r,'arcsec:',len(T.query_pairs(r*as2)))
D=pickle.load(open(O+'lc_cache.pkl','rb'))
def arr(q):
    z=D.get(q.star)
    if z is not None:
        u=z['st']==2; return dict(zip(zip(z['ser'][u],z['pl'][u]),z['m'][u]))
    g=glob.glob(R+f'runs/*dimming-batch{q.batch}/{q.field}/arrays/src_{q.idx:04d}.npz')
    if not g: return {}
    z=np.load(g[0]); return dict(zip(zip(z['series'].astype(str),z['platenum']),z['mag'].astype(float)))
out=[]
for i,j in sorted(T.query_pairs(70*as2)):
    a,b=S.loc[i],S.loc[j]; A,B=arr(a),arr(b); c=set(A)&set(B); 
    d=np.array([A[k]-B[k] for k in c]) if c else np.array([]); sep=np.degrees(np.linalg.norm(X[i]-X[j]))*3600
    out.append(dict(a=a.star,b=b.star,field=a.field,batch=a.batch,sep=round(sep,1),dstd=round(b.stdmag-a.stdmag,2),dmed=round(np.median(list(B.values()))-np.median(list(A.values())),2) if A and B else np.nan,na=len(A),nb=len(B),both=len(c),both_frac=len(c)/min(len(A),len(B)) if A and B else np.nan))
P=pd.DataFrame(out); P.to_csv(O+'close_pairs.csv',index=False)
print('pairs<70 arcsec',len(P)); print(P[P.sep<30].sort_values('sep').head(40).to_string())
print('almost never listed on same plate (<5%) and sep<45:',((P.both_frac<.05)&(P.sep<45)).sum()); print(P[(P.both_frac<.05)].sort_values('sep').head(40).to_string())
# neighbour light from the full catalogue census
cen={}
for f in glob.glob(R+'runs/*dimming-batch*/*/census.json'): cen[f.split('/')[-2]]=pd.DataFrame(json.load(open(f))['sources'].values())[['ref_text','ra_deg','dec_deg','stdmag']]
sl=pd.read_json('WORK/dimall/slice_census.json',dtype={'ref_text':str})
for f,g in sl.groupby('field'): cen[f]=g[['ref_text','ra_deg','dec_deg','stdmag']]
o=[]
for f,g in S.groupby('field'):
    c=cen[f]; mg=pd.to_numeric(c.stdmag,errors='coerce').values; ok=np.isfinite(mg); c=c[ok]; mg=mg[ok]; tr=cKDTree(xyz(c.ra_deg.values,c.dec_deg.values))
    for q in g.itertuples():
        x=xyz(np.array([q.ra]),np.array([q.dec]))[0]; r=dict(star=q.star)
        for a in (15,30,60):
            I=[k for k in tr.query_ball_point(x,a*as2) if c.ref_text.iloc[k]!=q.star]; r[f'f{a}']=sum(10**(-.4*(mg[k]-q.stdmag)) for k in I)
        I=[k for k in tr.query_ball_point(x,45*as2) if c.ref_text.iloc[k]!=q.star]; r['bright45']=any(mg[k]<q.stdmag for k in I); r['similar45']=any(mg[k]<q.stdmag+1 for k in I); o.append(r)
Nn=pd.DataFrame(o); Nn.to_csv(O+'neighbours.csv',index=False); print(Nn[['bright45','similar45']].mean(),{k:float((Nn[k]>.4).mean()) for k in ('f15','f30','f60')})
