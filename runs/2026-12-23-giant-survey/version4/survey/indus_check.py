"""The check promised in plan.md: the locked search on the Indus star, which suggested the survey and isn't counted in it. Neighbors come from finished stars already on disk, picked by the locked rule. Not part of the survey."""
import sys, json, numpy as np, pandas as pd
sys.path.insert(0,'WORK/giants/v4/code'); import analyze4 as A
from conf import C, STAND
import fade, fade3, fade4, neighbors4 as N, depths4 as D4, inspect
j=json.load(open(A.LOCK)); fade4.use_model(json.load(open(A.MODEL))); G=j['G']; print(inspect.getsource(N.pick)[:1800]); print(inspect.getsource(D4.standin)[:900]); cat=pd.read_csv(STAND+'/catalog.csv.gz'); print(cat.columns.tolist(),len(cat)); ra,dec=330.18625,-54.38671
d=np.hypot((cat.ra_deg-ra)*np.cos(np.radians(dec)),cat.dec_deg-dec) if 'ra_deg' in cat else np.hypot((cat.ra-ra)*np.cos(np.radians(dec)),cat.dec-dec); print('finished stars within 0.7 deg',(d<.7).sum()); print(cat[d<.7].head(3).to_string())
print('=====')
A.COLOR=A.M.colors(); A.RULES=A.M.rules(); near=cat[d<.75]; r=N.pick(ra,dec,13.09,near,self_ref='APASS_J220044.7-542312'); R=[]
for x in r.itertuples():
    f,rec=A.neighbor(x.ref_text,x.ref_number,x.ra_deg,x.dec_deg); R.append(rec)
print('neighbors picked',len(r),'with curves',sum(q is not None for q in R)); t=A.read_table(C['tables']+'/CHK_Indus.csv.gz'); S=fade4.Star(fade3.usable(t),R); z=S.nights(S.mag)
for label,mind,least in (('calm star rule: 180 days, 0.76 mag',fade.MIND,.76),('0.08 to 0.15 rule: 2 years, 0.91 mag',2*fade.YR,.91)):
    e,p=A.judge(S,S.mag,G,z=z,mind=mind); print(label,'| periodic',p,'| counted:',[(round(x['start'],2),round(x['end'],2),round(x['depth'],2),x['nights'],x['missing_nights'],x['needs_missing']) for x in e if x['depth']>=least],'| shallower:',[(round(x['start'],2),round(x['end'],2),round(x['depth'],2)) for x in e if x['depth']<least])
y=2000+(z['jd']-2451545)/365.25; i=(y>1904)&(y<1911); b=z['normal']; print('normal',round(float(b),2)); print([(round(a,2),round(float(m-b),2),int(q)) for a,m,q in zip(y[i],z['m'][i],z['miss'][i])])
if len(sys.argv)>1:
    pd.DataFrame([(x.ref_text,x.ref_number,x.gsc_bin_index) for x,q in zip(r.itertuples(),R) if q is None],columns=['ref_text','ref_number','gsc_bin_index']).to_csv('WORK/giants/v4/indus_need.csv',index=False)
