"""Step 4: the fade search, with the cut locked in threshold.json. Also the Indus check."""
import sys,time,pickle,json,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'WORK/shallow'); from common import *
cut=json.load(open(OUT+'threshold.json'))['score_cut']; C,SER=pickle.load(open(OUT+'cache/curves.pkl','rb')); S=pd.read_pickle(OUT+'cache/stars.pkl').set_index('ref_text'); rows=[]
for s,c in C.items():
    e,nv,z,sg,mask=run(c,1,0,1,cut,full=True); rows+=[[s,c['field'],2,*x] for x in e]
    e=run(c,1,0,0,cut,mask=mask); rows+=[[s,c['field'],1,*x] for x in e]
E=pd.DataFrame(rows,columns=['star','field','cameras']+COL); E.to_pickle(OUT+'cache/fades.pkl')
main=E[~E.field.isin(['ind','ser'])]; print('cut',cut); print('main fields: two-camera events',(main.cameras==2).sum(),'on stars',main[main.cameras==2].star.nunique(),'| one-camera',(main.cameras==1).sum())
print(E.sort_values(['cameras','score'],ascending=False).drop(columns=['i','j']).round(2).to_string())
I='APASS_J220044.7-542312'
if I in C:
    c=C[I]; print('INDUS here: plates',len(c['x']),'comparisons',c['comps']); print('  events above cut:'); print(E[E.star==I].round(2).to_string()); e=run(c,1,0,1,0.5); print('  all two-camera windows, any score'); print(pd.DataFrame(e,columns=COL).round(2).to_string())
# finished differential curve from the repo
d=pd.read_csv('REPO/candidates/dim_ind_J220044_lightcurve.csv',dtype={'ser':str}); r=pd.read_pickle(OUT+'cache/raw_ind.pkl')
WR=set(map(tuple,pd.read_csv('REPO/data/plate-dates/wrong_dates.csv')[['series','plate']].astype({'plate':int}).values.tolist()))
for nm,q in (('normal cuts',d[d.use]),('flagged detections kept',d)):
    q=q[(q.csd<=.5)&(q.nc>=6)&q.m.notna()&~q.ser.isin(['pz','ka','kb','kh','ad','ai','al','bi','fa'])]; pl=q.apply(lambda w:int(w.key[len(w.ser):].split('_')[0]),axis=1); q=q[[(a,b) not in WR for a,b in zip(q.ser,pl)]]
    c,k=make(2451545+(q.t.values-2000)*365.25,np.array([SER.setdefault(x,len(SER)) for x in q.ser]),q.d.values,q.csd.values); print('INDUS finished curve,',nm,'plates',len(q)); print(pd.DataFrame(run(c,1,0,1,0.5),columns=COL).round(2).to_string())
