"""Load full light curves (first 30 fields, batches 14-16) into one compact file; duplicates check inputs."""
import gzip,json,csv,os,numpy as np,pandas as pd,pickle,sys
from multiprocessing import Pool
R='REPO/'; O='AUDIT/'
METEOR={'ad','ai','al','bi','darnor','darsou','fa','ka','kb','kh','meteor','pz'}
SB,DF=47168,1<<25
S=pd.read_csv(O+'counted_stars.csv',dtype={'star':str}); S=S[~S.offset]
W=set(map(tuple,pd.read_csv(R+'data/plate-dates/wrong_dates.csv')[['series','plate']].values.tolist()))
D={'a':'WORK/dimall/lc/','b':'WORK/off14/lc/','c':'WORK/off15/lc/'}
def path(b,n):
    p=(D['a'] if b<7 else D['b'] if b==14 else D['c'])+n+'.json.gz'
    return p if os.path.exists(p) else None
def load(a):
    b,n=a; p=path(b,n)
    if not p: return n,None
    rows=json.load(gzip.open(p)); h=rows[0].split(','); d=list(zip(*csv.reader(rows[1:])))
    f=lambda c:np.array([float(x) if x else np.nan for x in d[h.index(c)]])
    t=2000+(f('date_jd')-2451545)/365.25; lim,m,ra,de=f('limiting_mag_local'),f('magcal_magdep'),f('ra_deg'),f('dec_deg')
    fl=np.nan_to_num(f('aflags')).astype(np.int64); m[(m>90)|(m<0)]=np.nan; lim[(lim>90)|(lim<0)]=np.nan
    det=np.isfinite(m); ok=det&((fl&SB)==0)
    far=np.hypot((ra-np.nanmean(ra[ok]))*np.cos(np.radians(np.nanmean(de[ok]))),de-np.nanmean(de[ok]))*3600>15
    use=ok&~far&((fl&DF)==0); ser=np.array(d[h.index('series')]); pl=np.array([int(x) for x in d[h.index('plate_number')]])
    nm=~np.isin(ser,list(METEOR)); wr=np.array([(x,int(y)) in W for x,y in zip(ser,pl)])
    st=np.where(use,2,np.where(det,1,0)).astype(np.int8)
    o=np.argsort(t,kind='stable')
    return n,dict(t=t[o],lim=lim[o].astype('f4'),m=m[o].astype('f4'),st=st[o],nm=nm[o],wr=wr[o],ser=ser[o],pl=pl[o],crv_ok=ok[o])
if __name__=='__main__':
    T=S[(S.batch<7)|(S.batch>=14)]
    with Pool(2) as p: out=dict(p.imap(load,[(r.batch,r.star) for r in T.itertuples()],chunksize=50))
    miss=[k for k,v in out.items() if v is None]; print('stars',len(out),'missing',len(miss))
    pickle.dump({k:v for k,v in out.items() if v},open(O+'lc_cache.pkl','wb'),4)
