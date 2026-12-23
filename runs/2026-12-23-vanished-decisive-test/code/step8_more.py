"""Cutouts of lone twins (eri2, hyi) and of glare analogs (aps, cha) on the same 12 late plates."""
import json,base64,os,pandas as pd,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'REPO/code'); from run_missing_plate_search import post
from lib4 import census
X={'eri2':('twin','T804511171'),'hyi':('twin','APASS_J013617.3-594104'),'aps':('analog','S2100132195'),'cha':('analog','APASS_J072656.6-822145')}
P=pd.read_csv('plates.csv'); P=P[P.group=='late']; pos={}
for f,(k,n) in X.items(): c=census(f); q=c[c.ref_text==n].iloc[0]; pos[f]=(k,n,q.ra_deg,q.dec_deg)
def g(p):
    k,n,a,d=pos[p.star]; fn=f'cut/{p.star}{k}_{p.key}.fits.gz'
    if os.path.exists(fn): return 0
    try: b=post('cutout',{'plate_id':'%s%05d'%(p.series,p.plate_number),'solution_number':int(p.solution_number),'center_ra_deg':a,'center_dec_deg':d})
    except SystemExit: print('failed',fn); return 5
    open(fn,'wb').write(base64.b64decode(b)); return 1
with ThreadPoolExecutor(5) as ex: n=list(ex.map(g,P.itertuples()))
open('requests.log','a').write(f'cutout {sum(n)}\n'); print(sum(n),len(P))
