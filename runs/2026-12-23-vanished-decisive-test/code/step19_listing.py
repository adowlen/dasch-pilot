"""Who listed the star, when, and was it the star or the blend? And: how often are isolated stars of the same brightness listed on the late Damon plates (control)?"""
import json,numpy as np,pandas as pd
from step3_comps import full
S=json.load(open('stars.json')); SC=json.load(open('scales.json')); D=[]
for f,s in S.items():
    a=full(s['target']); a['scale']=a.ser.map(SC); u=a[a.use]; u=u.assign(kind=np.where(abs(u.m-s['med'])<=1,'star','blend'))
    print('\n',f,'good detections',len(u)); print(u.groupby(['ser','kind']).agg(n=('t','size'),first=('t','min'),last=('t','max'),mag=('m','median')).round(1).to_string()); r=a[a.ok&np.isfinite(a.m)]; print('all raw non-meteor detections, by series and decade (median mag):'); print(r.groupby(['ser',(r.t//10*10).astype(int)]).m.agg(['size','median']).round(1).T.to_string())
    print('series rows after 1950:',{k:(int((a.ser[a.ok&(a.t>=1950)]==k).sum()),round(float(a.t[a.ser==k].max()),1)) for k in ('a','b','mf','am','rb','ax','dsb','dsy','dsr') if (a.ser==k).any()})
    d=a[a.ok&(a.lim>=s['med']+.75)]; w=lambda q:(int((q.use&(abs(q.m-s['med'])<1)).sum()),len(q)); print('deep plates listed as the star: sharp<200"/mm pre50',w(d[(d.scale<200)&(d.t<1950)]),'coarse pre50',w(d[(d.scale>300)&(d.t<1950)]),'sharp late',w(d[(d.scale<200)&(d.t>=1950)]),'coarse late',w(d[(d.scale>300)&(d.t>=1950)]))
    c=[]
    for x in s['comps']:
        if not x['dasch'] or abs(x['mag']-s['med'])>.75: continue
        b=full(x['ref']); b['scale']=b.ser.map(SC); q=b[b.ok&(b.lim>=x['mag']+.75)]; g=lambda q:(int((q.use&(abs(q.m-x['mag'])<1)).sum()),len(q)); c.append((g(q[(q.scale>300)&(q.t<1950)]),g(q[(q.scale>300)&(q.t>=1950)])))
    if c: e=np.array(c).sum(0); print('isolated stars within 0.75 mag (%d): coarse pre50 %d/%d = %.0f%%, coarse late %d/%d = %.0f%%'%(len(c),*e[0],100*e[0][0]/e[0][1],*e[1],100*e[1][0]/e[1][1]))
A=pd.read_csv('analog_listing.csv').drop_duplicates('star'); A=A[~A.star.str.contains('J073432')]; import ast
for k in ('sharp_pre50','coarse_pre50','damon70s80s'): v=np.array([ast.literal_eval(x) for x in A[k]]).sum(0); print('glare analogs (%d stars)'%len(A),k,v)
