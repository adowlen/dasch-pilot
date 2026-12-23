"""Step 1: read every saved light curve once and cache compact arrays per field. No search here.
Same quality cuts as code/measure_dimming_recovery.py load(), with RA taken relative to the first value so the 0h wrap is handled."""
import os,sys,json,gzip,glob,io,time,warnings,numpy as np,pandas as pd; warnings.filterwarnings('ignore')
REPO='REPO/'; OUT='WORK/shallow/'; sys.path.insert(0,REPO+'code')
import measure_dimming_recovery as R
WRONG=set(map(tuple,pd.read_csv(REPO+'data/plate-dates/wrong_dates.csv')[['series','plate']].astype({'plate':int}).values.tolist()))
bl=pd.read_csv(REPO+'runs/2026-12-23-blind-plates/blind_plates.csv'); BLIND=set(zip(bl.field,bl.series,bl.plate.astype(int)))
SRC={'dimall':'WORK/dimall/lc/','off14':'WORK/off14/lc/','off15':'WORK/off15/lc/','b9':'WORK/b9/lc/'}
have={}
for k,d in SRC.items():
    for f in os.listdir(d): have.setdefault(f[:-8],d)
def census():
    rows,cen=[],[]
    for d in sorted(glob.glob(REPO+'runs/*dimming*/*/')):
        f=d.split('/')[-2]; x=pd.DataFrame([json.loads(l) for l in open(d+'stats_v2.jsonl') if l.strip()]); x['field']=f; x['eligible']=x.eligible.fillna(False).astype(bool)
        rows.append(x[['field','ref_text','stdmag','color','ra_deg','dec_deg','eligible','n_det_post']])
        cen.append(pd.DataFrame(json.load(open(d+'census.json'))['sources'].values()).assign(field=f))
    s=pd.DataFrame(json.load(open('WORK/dimall/slice_census.json'))); s['color']=np.nan; cen.append(s)
    z=s[s.stdmag.between(9.9,14.1)][['field','ref_text','stdmag','color','ra_deg','dec_deg']].assign(eligible=None,n_det_post=np.nan); rows.append(z)
    S=pd.concat(rows,ignore_index=True); S=S[S.ref_text.isin(have)]; return S.drop_duplicates('ref_text').reset_index(drop=True),pd.concat(cen,ignore_index=True)
if __name__=='__main__':
    S,C=census(); C.to_pickle(OUT+'cache/census.pkl'); print('stars on disk with a field',len(S),'fields',S.field.nunique(),flush=True)
    need=['date_jd','series','plate_number','mosaic_number','solution_number','exposure_number','limiting_mag_local','magcal_magdep','ra_deg','dec_deg','aflags','fwhm_deg','plate_center_dist_deg']
    off=pd.read_csv(REPO+'data/offset-entries/offset_entries.csv'); off=set(off.star); t0=time.time(); st=[]
    for f,g in S.groupby('field'):
        parts=[]
        for i,q in g.iterrows():
            rows=json.load(gzip.open(have[q.ref_text]+q.ref_text+'.json.gz')); x=pd.read_csv(io.StringIO('\n'.join(rows)),usecols=need,keep_default_na=True,dtype={'series':str})
            n0=len(x); x=x[~(x.solution_number>0)].copy(); ns=n0-len(x)
            m=x.magcal_magdep.values.copy(); m[(m>90)|(m<0)]=np.nan; lim=x.limiting_mag_local.values.copy(); lim[(lim>90)|(lim<0)]=np.nan
            fl=np.nan_to_num(x.aflags.values).astype(np.int64); ok=np.isfinite(m)&((fl&R.STANDARD_BAD)==0)
            dra=(x.ra_deg.values-q.ra_deg+180)%360-180; dde=x.dec_deg.values-q.dec_deg
            far=np.hypot((dra-np.nanmean(dra[ok]) if ok.any() else dra)*np.cos(np.radians(q.dec_deg)),dde-(np.nanmean(dde[ok]) if ok.any() else 0))*3600>15
            use=ok&~far&((fl&R.DEFECT)==0); nm=~x.series.isin(R.METEOR).values
            sp=list(zip(x.series,x.plate_number.astype(int))); bad=np.array([p in WRONG for p in sp]); bd=np.array([(f,)+p in BLIND for p in sp]); 
            st.append(dict(star=q.ref_text,field=f,n_rows=n0,sol_dropped=ns,wrong=int(bad.sum()),blind=int(bd.sum()),n_use=int(use.sum()),n_use_nm=int((use&nm).sum()),offset=q.ref_text in off))
            k=nm&~bad&~bd; parts.append(pd.DataFrame(dict(star=i,jd=x.date_jd.values,ser=x.series.values,plate=x.plate_number.values.astype(int),mos=np.nan_to_num(x.mosaic_number.values).astype(int),exp=np.nan_to_num(x.exposure_number.values).astype(int),sol=x.solution_number.values,lim=lim,m=m,use=use,fwhm=x.fwhm_deg.values,pcd=x.plate_center_dist_deg.values,raoff=dra*np.cos(np.radians(q.dec_deg))*3600,deoff=dde*3600))[k])
        F=pd.concat(parts,ignore_index=True); F['ser']=F.ser.astype('category'); F.to_pickle(OUT+f'cache/raw_{f}.pkl'); print(f,len(g),len(F),round(time.time()-t0),flush=True)
    T=pd.DataFrame(st); S=S.merge(T.drop(columns='field'),left_on='ref_text',right_on='star').drop(columns='star')
    e=S.stdmag.between(10,14)&(S.n_use>=100)&(S.n_use_nm>=100); S['eligible']=np.where(S.eligible.isna(),e,S.eligible).astype(bool)
    S.to_pickle(OUT+'cache/stars.pkl'); print(S.groupby('field').agg(n=('ref_text','size'),elig=('eligible','sum'),offset=('offset','sum')).T.to_string()); print('usable count equal to record',(S.n_use==S.n_det_post).sum(),'of',S.n_det_post.notna().sum())
