"""hyi, unscored extra: all 12 usable 1950-52 mf plates (4 scored + 8 extra) against two lone twins each.
Metric fixed before running: distance from the bright star to the half-darkness edge toward the star's direction (+-15 deg), divided by the median edge distance over the other directions."""
import json,os,base64,sys,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'REPO/code'); from run_missing_plate_search import post
from lib4 import *; from step6_measure import isolated
S=json.load(open('stars.json')); s=S['hyi']; c=census('hyi'); P=pd.concat([pd.read_csv('plates.csv'),pd.read_csv('plates_extra.csv')]); P=P[(P.star=='hyi')&(P.series=='mf')&(P.t>1950)].sort_values('t'); TW=['APASS_J013617.3-594104','APASS_J013046.2-593934']; pos={n:c[c.ref_text==n].iloc[0] for n in TW+[s['nb']]}; J=[]
name=lambda k,key:f'cut/hyitwin{"" if k==0 else k+1}_{key}.fits.gz'
for p in P.itertuples():
    for k,n in enumerate(TW):
        if not os.path.exists(name(k,p.key)): J.append((p,k,n))
def g(j):
    p,k,n=j
    try: b=post('cutout',{'plate_id':'%s%05d'%(p.series,p.plate_number),'solution_number':int(p.solution_number),'center_ra_deg':pos[n].ra_deg,'center_dec_deg':pos[n].dec_deg})
    except SystemExit: return 5
    open(name(k,p.key),'wb').write(base64.b64decode(b)); return 1
with ThreadPoolExecutor(5) as ex: n=sum(ex.map(g,J))
if J: open('requests.log','a').write(f'cutout {n}\n')
cs=isolated(c,(s['target'],s['nb'])); pmn=pmof(s['nb']); O=[]
for p in P.itertuples():
    row=dict(plate=p.key,year=round(p.t,1),scored=p.group); v=None
    for lab,n,fn in [('star',s['nb'],f'cut/hyi_{p.key}.fits.gz')]+[(f'twin{k+1}',n,name(k,p.key)) for k,n in enumerate(TW)]:
        x=pos[n]; fl=cs[(np.maximum(abs((cs.ra-x.ra_deg)*np.cos(np.radians(x.dec_deg))),abs(cs.dec-x.dec_deg))*60<9.6)&(cs.stdmag<14.9)]; q=Plate(fn,fl); b=q.xy(*move(x.ra_deg,x.dec_deg,pmn if lab=='star' else (0,0),p.t))
        if lab=='star': v=q.xy(*move(s['ra'],s['dec'],s['pm'],p.t))-b
        im=nd.gaussian_filter(q.d,1.2); core=np.percentile(im[int(b[1])-6:int(b[1])+7,int(b[0])-6:int(b[0])+7],70); r=np.arange(3,50,.25); E=[]
        for a in range(0,360,5):
            t=np.arctan2(v[1],v[0])+np.radians(a); pr=nd.map_coordinates(im,[b[1]+r*np.sin(t),b[0]+r*np.cos(t)],order=1); w=np.where(pr<.5*core)[0]; E.append(r[w[0]]*PX if len(w) else np.nan)
        E=np.array(E); near=np.r_[E[:4],E[-3:]]; row[lab]=np.nanmean(near)/np.nanmedian(E[8:65])
    O.append(row)
O=pd.DataFrame(O); O['excess']=O.star-(O.twin1+O.twin2)/2; O['null']=O.twin1-O.twin2; O.to_csv('hyi_mf_edges.csv',index=False); print(O.round(3).to_string()); e=O.excess; print('median excess %.3f, positive on %d of %d; null twin-twin median %.3f scatter %.3f'%(e.median(),(e>0).sum(),len(e),O.null.median(),O.null.std()))
