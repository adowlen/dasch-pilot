import json,glob,gzip,io,re,os,random,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS
P='runs/'; rng=random.Random(20261223)
W=[];cat={}
F=pd.read_csv(P+'2026-12-23-missing-plate-search/flags.csv')
for q in F.itertuples(): W.append((q.field,q.star,q.ra,q.dec,q.start,q.end,'WORK/dimall/'))
sc=pd.read_json('WORK/dimall/slice_census.json',dtype={'ref_text':str}); 
for b in (9,11,12,13,14,15,16):
    d=glob.glob(P+f'2026-12-23-dimming-batch{b}/')[0]
    for q in pd.read_csv(d+'missing_plate_flags.csv').itertuples(): W.append((q.field,q.star,q.ra,q.dec,q.start,q.end,f'WORK/b{b}/')); cat[q.field]=pd.DataFrame(json.load(open(d+q.field+'/census.json'))['sources'].values())
def cen(f):
    c=cat[f] if f in cat else sc; c=c.copy()
    for k in ('ra_deg','dec_deg','stdmag'): c[k]=pd.to_numeric(c[k],errors='coerce')
    return c[c.stdmag<16]
yrs={}
for f in glob.glob('WORK/dimall/cuts*.json')+glob.glob('WORK/b*/cuts.json')+glob.glob('WORK/b9/ind_cuts.json'):
    try:
        for j in json.load(open(f)): yrs[(os.path.dirname(f)+'/',os.path.basename(j['fn']))]=j
    except Exception as e: print(f,e)
S={}
for f,s,ra,de,a,b,d in W: S.setdefault((f,s,ra,de,d),[]).append((a,b))
items=[]
for (f,s,ra,de,d),win in S.items():
    J=[(j,any(a<=j['yr']<b for a,b in win)) for (dd,fn),j in yrs.items() if dd==d and j['star']==s and os.path.exists(d+'cut/'+fn)]
    seen=set(); J2=[]
    for j,i in J:
        k=(j['series'],j['plate'],j.get('sol',0))
        if k not in seen: seen.add(k); J2.append((j,i))
    I=[x for x in J2 if x[1]]; O=[x for x in J2 if not x[1]]; rng.shuffle(I); rng.shuffle(O); use=I[:6]+O[:2]
    if not I: print('no in-window images',f,s); continue
    c=cen(f); off=lambda r,e:np.hypot((c.ra_deg-r)*np.cos(np.radians(e)),c.dec_deg-e)*3600
    m=float(c[c.ref_text==s].stdmag.iloc[0]) if (c.ref_text==s).any() else 13.; n=c[(off(ra,de)<62)&(off(ra,de)>8)&(c.stdmag<m+1.2)].copy(); n['s']=off(ra,de); dec=None
    cs=np.cos(np.radians(de)); tries=[]
    for q in n.sort_values('s').itertuples():
        x,y=(q.ra_deg-ra)*cs*3600,(q.dec_deg-de)*3600
        for t in (0,30,-30,60,-60,90,-90): c_,s_=np.cos(np.radians(t)),np.sin(np.radians(t)); tries.append((x+x*c_-y*s_,y+x*s_+y*c_))
    tries+=[(45*np.cos(t),45*np.sin(t)) for t in np.arange(0,6.28,.52)]
    tries=[t for t in tries if np.isfinite(t).all()]
    for x,y in tries:
        r,e=ra+x/3600/cs,de+y/3600
        if np.isfinite(off(r,e)).any() and not ((off(r,e)<16)&(c.stdmag<m+2)).any(): dec=(r,e); break
    items.append(dict(kind='real',field=f,star=s,ra=ra,dec=de,use=use,d=d))
    if dec: items.append(dict(kind='decoy',field=f,star=s,ra=dec[0],dec=dec[1],use=use,d=d))
rng.shuffle(items); key=[]; half=45
for k,it in enumerate(items):
    u=it['use'][:]; rng.shuffle(u); fig,ax=plt.subplots(2,4,figsize=(12.5,6.8)); ax=ax.ravel(); c=cen(it['field']); c=c[np.hypot((c.ra_deg-it['ra'])*np.cos(np.radians(it['dec'])),c.dec_deg-it['dec'])*3600<400]; c=c[np.hypot((c.ra_deg-it['ra'])*np.cos(np.radians(it['dec'])),c.dec_deg-it['dec'])*3600>4]
    for a in ax: a.axis('off')
    for i,(j,inn) in enumerate(u):
        a=ax[i]; tile='ABCDEFGH'[i]; key.append(dict(sheet=f'{k:03d}',tile=tile,kind=it['kind'],field=it['field'],star=it['star'],plate=f"{j['series']}{j['plate']}",year=j['yr'],in_window=inn,listed='normal' if j['mag'] is not None else 'not listed'))
        a.set_title(tile,fontsize=12)
        try:
            h=[x for x in fits.open(io.BytesIO(gzip.open(it['d']+'cut/'+os.path.basename(j['fn'])).read())) if x.data is not None][0]; w=WCS(h.header); D=h.data.astype(float)
            x,y=map(float,w.all_world2pix(it['ra'],it['dec'],0)); x0,y0=int(round(x)),int(round(y)); s=D[max(0,y0-half):y0+half+1,max(0,x0-half):x0+half+1]
            if s.size<500: continue
            a.imshow(D,cmap='gray_r',vmin=np.percentile(s,3),vmax=np.percentile(s,99.5),origin='lower'); a.plot([x-13,x-5],[y,y],'r',lw=1.4); a.plot([x,x],[y+5,y+13],'r',lw=1.4)
            for q in c.itertuples():
                U,V=w.all_world2pix(q.ra_deg,q.dec_deg,0)
                if abs(U-x)<half and abs(V-y)<half: a.plot(U,V,'o',mfc='none',mec='#1f77b4',ms=11)
            a.set_xlim(x0-half,x0+half); a.set_ylim(y0-half,y0+half)
        except Exception as e: a.set_title(tile+' (no image)'); print(k,tile,it['star'],it['kind'],repr(e)[:120],j['fn'])
    fig.tight_layout(); fig.savefig(f'WORK/blind/sheets/{k:03d}.png',dpi=95); plt.close(fig)
K=pd.DataFrame(key); K.to_csv('key.csv',index=False); print(len(items),'sheets',K.groupby('kind').star.nunique().to_dict(),K.groupby(['kind','in_window']).size().to_dict())
