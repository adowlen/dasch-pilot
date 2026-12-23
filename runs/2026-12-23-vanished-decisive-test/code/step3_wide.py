"""Wider catalog query round each target for more glare analogs (one request each)."""
import sys,csv,json,os,numpy as np,pandas as pd,time
sys.path.insert(0,'REPO/code'); from run_missing_plate_search import post
S=json.load(open('stars.json')); RAD=float(sys.argv[1])
def sep(r,d,a,b): return np.hypot(((r-a+180)%360-180)*np.cos(np.radians((d+b)/2)),d-b)*3600
for f,s in S.items():
    fn=f'wide_{f}.csv.gz'
    if not os.path.exists(fn):
        t=time.time(); r=post('querycat',{'refcat':'apass','ra_deg':s['ra'],'dec_deg':s['dec'],'radius_arcsec':RAD}); open('requests.log','a').write('querycat 1\n'); pd.DataFrame(list(csv.DictReader(r))).to_csv(fn,index=False); print(f,len(r),round(time.time()-t))
    c=pd.read_csv(fn); 
    for k in ('ra_deg','dec_deg','stdmag','color'): c[k]=pd.to_numeric(c[k],errors='coerce')
    ra,dec,mag=c.ra_deg.values,c.dec_deg.values,c.stdmag.values; q=c[c.ref_text==s['nb']].iloc[0]; rows=[]
    if f=='eri2': print(c.columns.tolist())
    print(c[c.ref_text.isin([s['target'],s['nb']])].iloc[:,:].to_string())
    for x in c[abs(c.stdmag-q.stdmag)<=.8].itertuples():
        r=sep(ra,dec,x.ra_deg,x.dec_deg); w=(r>s['s0']-5)&(r<s['s0']+6)&(abs(mag-s['med'])<.6)
        for i in np.where(w)[0]:
            if c.ref_text[i]==s['target']: continue
            r2=sep(ra,dec,ra[i],dec[i]); o=((r2>1)&(r2<55)&(mag<s['med']+1.2)&(c.ref_text!=x.ref_text)).sum()
            rows.append(dict(a=c.ref_text[i],amag=mag[i],color=c.color[i],ref=int(c.ref_number[i]),gsc=int(c.gsc_bin_index[i]),nb=x.ref_text,nbmag=x.stdmag,sep=round(float(r[i]),1),dist=round(float(sep(ra[i],dec[i],s['ra'],s['dec']))/3600,2),ra=ra[i],dec=dec[i],nra=x.ra_deg,ndec=x.dec_deg,others=int(o)))
    A=pd.DataFrame(rows).sort_values('dist') if rows else pd.DataFrame(); print('##',f,len(c),'max r',round(sep(ra,dec,s['ra'],s['dec']).max()/3600,2)); print(A.drop(columns=['ref','gsc','ra','dec','nra','ndec']).round(2).head(25).to_string() if len(A) else 'none'); s['analogs']=A.to_dict('records')
json.dump(S,open('stars.json','w'),default=float)
