"""Lone bright stars like each neighbour (nothing brighter than usual+1 within 75 arcsec), from the field census."""
import json,numpy as np,pandas as pd
from lib4 import *
S=json.load(open('stars.json'))
for f,s in S.items():
    c=census(f); ra,dec,mag=c.ra_deg.values,c.dec_deg.values,c.stdmag.values; nb=c[c.ref_text==s['nb']].iloc[0]; T=[]
    for i in np.where(abs(mag-nb.stdmag)<(1.7 if f=='eri2' else .8))[0]:
        if c.ref_text[i]==s['nb']: continue
        r=np.hypot(((ra-ra[i]+180)%360-180)*np.cos(np.radians(dec[i])),dec-dec[i])*3600
        o=(r>1)&(r<75)&(mag<s['med']+1)
        if (o&(r<55)).any() or ((r<200)&(r>1)&(mag<mag[i]+1)).any(): continue
        T.append(dict(ref=c.ref_text[i],mag=mag[i],color=c.color[i],dist=float(np.hypot(((ra[i]-s['ra']+180)%360-180)*np.cos(np.radians(s['dec'])),dec[i]-s['dec'])*60),ra=ra[i],dec=dec[i]))
    T=pd.DataFrame(T).sort_values('dist'); print(f,'neighbour',nb.stdmag,nb.color); print(T.head(8).round(2).to_string()); s['twins']=T.to_dict('records')
json.dump(S,open('stars.json','w'),default=float)
