"""Look in each field's own census for stars of like brightness at a like distance from an equally bright star (glare analogs), and for isolated comparison stars within the cutout."""
import json,glob,gzip,csv,numpy as np,pandas as pd
T={'eri2':('APASS_J020503.8-494055','T804508201',13.79),'hyi':('S012301255','APASS_J013403.4-591845',13.08),'aps':('S2100101335','APASS_J171031.8-810446',13.71),'cha':('APASS_J073432.5-824650','APASS_J073444.9-824657',14.00)}
def sep(r,d,a,b): return np.hypot(((r-a+180)%360-180)*np.cos(np.radians((d+b)/2)),d-b)*3600
out={}
for f,(n,nb,med) in T.items():
    c=pd.DataFrame(json.load(open(glob.glob(f'REPO/runs/2026-12-23-dimming-batch*/{f}/census.json')[0]))['sources'].values())
    for k in ('ra_deg','dec_deg','stdmag','color'): c[k]=pd.to_numeric(c[k],errors='coerce')
    q=c[c.ref_text==n].iloc[0]; b=c[c.ref_text==nb].iloc[0]; s0=sep(q.ra_deg,q.dec_deg,b.ra_deg,b.dec_deg); ra,dec,mag=c.ra_deg.values,c.dec_deg.values,c.stdmag.values
    print('\n##',f,len(c),'field radius deg',round(sep(ra,dec,np.median(ra),np.median(dec)).max()/3600,2),'target sep %.1f dmag %.2f'%(s0,med-b.stdmag))
    br=c[abs(c.stdmag-b.stdmag)<=1.0]; rows=[]
    for x in br.itertuples():
        r=sep(ra,dec,x.ra_deg,x.dec_deg); w=(r>s0-6)&(r<s0+8)&(abs(mag-med)<.7)
        for i in np.where(w)[0]:
            r2=sep(ra,dec,ra[i],dec[i]); o=[(round(float(mag[j]),1),round(float(r2[j]))) for j in np.where((r2>1)&(r2<60)&(mag<med+1.5))[0] if c.ref_text[j]!=x.ref_text]
            rows.append(dict(a=c.ref_text[i],amag=mag[i],ref=int(c.ref_number[i]),gsc=int(c.gsc_bin_index[i]),nb=x.ref_text,nbmag=x.stdmag,sep=round(float(r[i]),1),ra=ra[i],dec=dec[i],nra=x.ra_deg,ndec=x.dec_deg,others=o))
    A=pd.DataFrame(rows); print(A.drop(columns=['ref','gsc']).round(3).to_string() if len(A) else 'none')
    r=sep(ra,dec,q.ra_deg,q.dec_deg); C=[]
    for i in np.where((r<580)&(r>70)&(abs(mag-med)<.75))[0]:
        if max(abs(((ra[i]-q.ra_deg+180)%360-180)*np.cos(np.radians(dec[i]))),abs(dec[i]-q.dec_deg))*60>9.4: continue
        r2=sep(ra,dec,ra[i],dec[i]); w=(r2>1)
        if ((r2<60)&w&(mag<mag[i]+1.5)).any() or ((r2<100)&w&(mag<mag[i]-2.5)).any(): continue
        C.append(dict(ref=c.ref_text[i],mag=mag[i],color=c.color[i],r=round(float(r[i])),ra=ra[i],dec=dec[i],num=int(c.ref_number[i]),gsc=int(c.gsc_bin_index[i])))
    print('isolated comparison stars in the cutout',len(C)); print(pd.DataFrame(C).round(3).to_string()); out[f]=dict(target=n,nb=nb,med=med,s0=s0,ra=q.ra_deg,dec=q.dec_deg,nra=b.ra_deg,ndec=b.dec_deg,analogs=rows,comps=C)
json.dump(out,open('stars.json','w'),default=float)
