"""Two more lone twins for eri2 and hyi on the same 12 late plates."""
import json,base64,os,pandas as pd,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'REPO/code'); from run_missing_plate_search import post
from lib4 import census
X={'eri2':['T804509981','T804509491'],'hyi':['APASS_J013046.2-593934','APASS_J013002.4-593024']}
P=pd.read_csv('plates.csv'); P=P[(P.group=='late')&P.star.isin(list(X))]; J=[]
for f,L in X.items():
    c=census(f)
    for i,n in enumerate(L):
        q=c[c.ref_text==n].iloc[0]; J+=[(p,f'cut/{f}twin{i+2}_{p.key}.fits.gz',q.ra_deg,q.dec_deg) for p in P[P.star==f].itertuples()]
def g(j):
    p,fn,a,d=j
    if os.path.exists(fn): return 0
    try: b=post('cutout',{'plate_id':'%s%05d'%(p.series,p.plate_number),'solution_number':int(p.solution_number),'center_ra_deg':a,'center_dec_deg':d})
    except SystemExit: print('failed',fn); return 5
    open(fn,'wb').write(base64.b64decode(b)); return 1
with ThreadPoolExecutor(5) as ex: n=list(ex.map(g,J))
open('requests.log','a').write(f'cutout {sum(n)}\n'); print(sum(n),len(J))
