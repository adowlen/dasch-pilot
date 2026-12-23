"""Independent recount of stars, catch rates and limit from the raw per-field files."""
import json, glob, os, re, numpy as np, pandas as pd
R='REPO/'; O='AUDIT/'
off=pd.read_csv(R+'data/offset-entries/offset_entries.csv'); offs=set(off.star)
rows=[]
for f in sorted(glob.glob(R+'runs/*dimming-batch*/*/stats_v2.jsonl')):
    b=int(re.search(r'batch(\d+)',f).group(1)); fld=f.split('/')[-2]
    seen=set()
    for l in open(f):
        if not l.strip(): continue
        s=json.loads(l)
        if s.get('eligible'):
            rows.append(dict(batch=b,field=fld,star=s['ref_text'],idx=s['src_index'],ra=s['ra_deg'],dec=s['dec_deg'],stdmag=s['stdmag'],median=s['mag_median'],n_post=s['n_det_post'],t0=s['t_span'][0],t1=s['t_span'][1],nev=s.get('n_events') or 0,ncomp=s.get('n_events_completed') or 0,
              dup_line=s['ref_text'] in seen)); seen.add(s['ref_text'])
S=pd.DataFrame(rows)
# first five fields: no stats files; take star list from the injections file
i1=pd.read_csv(R+'runs/2026-12-23-missing-plate-search/injections.csv')
c=pd.read_json('WORK/dimall/slice_census.json',dtype={'ref_text':str}).drop_duplicates('ref_text').set_index('ref_text')
sl=i1[i1.field.isin(['rycnc','virgo','coma','leo','sgp'])].drop_duplicates('star')
S=pd.concat([S,pd.DataFrame(dict(batch=1,field=sl.field,star=sl.star,idx=-1,ra=c.ra_deg.reindex(sl.star).values,dec=c.dec_deg.reindex(sl.star).values,stdmag=sl.stdmag))],ignore_index=True)
S['offset']=S.star.isin(offs)
S.to_csv(O+'counted_stars.csv',index=False)
print('rows',len(S),'unique',S.star.nunique(),'offset',S.offset.sum(),'counted',(~S.offset).sum(),'fields',S.field.nunique(), 'dup lines',S.dup_line.sum())
print('v2 events in stats:',S[S.nev>0][['field','star','nev','ncomp']].to_string())
I=[i1.rename(columns={'B':'v2','M':'missing'})[['field','star','years','depth','start','v2','missing']].assign(batch=0)]
for b in range(7,17):
    I.append(pd.read_csv(R+f'runs/2026-12-23-dimming-batch{b}/missing_plate_injections.csv').assign(batch=b))
I=pd.concat(I,ignore_index=True); I['hit']=I.v2|I.missing; I['excluded']=I.star.isin(offs)
S['grp']=np.where(S.batch<7,0,S.batch)
t=pd.DataFrame(dict(stars_all=S.groupby('grp').size(),stars=S[~S.offset].groupby('grp').size(),inj=I.groupby('batch').size(),inj_stars=I.groupby('batch').star.nunique(),hits=I.groupby('batch').hit.sum(),v2=I.groupby('batch').v2.mean(),missing=I.groupby('batch').missing.mean(),rate=I.groupby('batch').hit.mean(),rate_no_offset=I[~I.excluded].groupby('batch').hit.mean()))
t['eff']=t.stars*t.rate; t['eff2']=t.stars*t.rate_no_offset; print(t.round(4)); print('sum stars',t.stars.sum(),'N_eff',t.eff.sum(),t.eff2.sum(),'UL %',300/t.eff.sum())
t.round(5).to_csv(O+'table1_recount.csv')
a=set(S.star[~S.offset]); print('counted stars without injections',len(a-set(I.star)),'injected but not eligible',len(set(I.star)-set(S.star)))
I.to_csv(O+'all_injections.csv',index=False)
# cells, mix
J=I[~I.excluded]
N=t.stars.sum()
p=J.pivot_table(index='years',columns='depth',values='hit',aggfunc=['mean','size']); print(p.round(3))
print(J.groupby('years').hit.agg(['mean','size']),J.groupby('depth').hit.agg(['mean','size']))
print('draw reuse: distinct (years,depth) sequences in batches 7-16:',J[J.batch>=7].groupby('star').apply(lambda g:tuple(g.years)+tuple(g.depth),include_groups=False).nunique(),'stars',J[J.batch>=7].star.nunique())
# flags and rulings
for f in [R+'runs/2026-12-23-missing-plate-search/rulings.csv']+sorted(glob.glob(R+'runs/*dimming*/missing_plate_rulings.csv')):
    r=pd.read_csv(f); k=[c for c in r.columns if 'ruling' in c][0]; print(f.split('/')[-2],len(r),r[k].value_counts().to_dict())
    print(r[~r[k].str.contains('False')].to_string())
for b in range(7,17): print(b,len(pd.read_csv(R+f'runs/2026-12-23-dimming-batch{b}/missing_plate_flags.csv')),end='; ')
