import json,base64,os,sys,numpy as np,pandas as pd
sys.path.insert(0,'REPO/code'); from run_missing_plate_search import post
from step3_comps import full; from lib4 import *; from step6_measure import isolated,measure,widths
S=json.load(open('stars.json'))
for f,s in S.items():
    a=full(s['target']); r=a[np.isfinite(a.m)&(a.t>=1949.9)]; print(f); print(r[['key','t','lim','m','use','ok','aflags','ra_deg','dec_deg','fwhm_deg']].assign(off=np.hypot((r.ra_deg-s['ra'])*np.cos(np.radians(s['dec'])),r.dec_deg-s['dec'])*3600,wrong=~r.ok).round(3).to_string())
s=S['aps']; a=full(s['target']); p=a[(a.ser=='b')&(a.t>1950)].iloc[0]; fn=f'cut/aps_{p.key}.fits.gz'
if not os.path.exists(fn): open(fn,'wb').write(base64.b64decode(post('cutout',{'plate_id':'b%05d'%int(p.plate_number),'solution_number':int(p.solution_number),'center_ra_deg':s['ra'],'center_dec_deg':s['dec']}))); open('requests.log','a').write('cutout 1\n')
c=census('aps'); c=c[np.maximum(abs(((c.ra_deg-s['ra']+180)%360-180)*np.cos(np.radians(s['dec']))),abs(c.dec_deg-s['dec']))*60<9.6]; cs=isolated(c,(s['target'],s['nb'])); q=Plate(fn,cs[cs.stdmag<14.9]); t=q.xy(*move(s['ra'],s['dec'],s['pm'],p.t)); b=q.xy(*move(s['nra'],s['ndec'],pmof(s['nb']),p.t)); fw=widths(q,cs,s['med']); print(measure(q,t,b,cs,s['med'],np.zeros((0,2)),fw),fw)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(9,4.6))
for A,H in zip(ax,(60,300)): A.imshow(q.d,cmap='gray_r',origin='lower',vmin=-2*q.sig,vmax=15*q.sig); A.set_xlim(t[0]-H,t[0]+H); A.set_ylim(t[1]-H,t[1]+H); A.plot(*t,'+r',ms=14); A.set_title(f'{p.key} {p.t:.1f} listed {p.m:.2f} lim {p.lim:.1f}',fontsize=9)
fig.savefig('look_aps_b1951.png',dpi=80)
