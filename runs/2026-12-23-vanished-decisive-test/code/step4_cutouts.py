"""Save the selected cutouts (20 arcmin, centred on the star). Usage: step4_cutouts.py [centre=target|analog]"""
import sys,os,json,base64,pandas as pd
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'REPO/code'); from run_missing_plate_search import post
S=json.load(open('stars.json')); P=pd.read_csv(sys.argv[1] if len(sys.argv)>1 else 'plates.csv')
def g(p):
    fn=f"cut/{p.star}_{p.key}.fits.gz"
    if os.path.exists(fn): return 0
    s=S[p.star]
    try: b=post('cutout',{'plate_id':'%s%05d'%(p.series,p.plate_number),'solution_number':int(p.solution_number),'center_ra_deg':s['ra'],'center_dec_deg':s['dec']})
    except SystemExit: print('failed',fn); return 5
    open(fn,'wb').write(base64.b64decode(b)); return 1
with ThreadPoolExecutor(5) as ex: n=list(ex.map(g,P.itertuples()))
open('requests.log','a').write(f'cutout {sum(n)}\n'); print(sum(n),len(P))
