"""results.csv: my by-eye call plus the three glare removals. A plate counts as 'normal' only if two of the three methods say so (one, where only one could be run)."""
import json,numpy as np,pandas as pd
S=json.load(open('stars.json')); P=pd.read_csv('plates.csv'); m2=pd.read_csv('measure2.csv').set_index(['star','plate']); m3=pd.read_csv('measure3.csv'); m3=m3[m3['mode']=='target'].set_index(['star','plate']); m4=pd.read_csv('measure4.csv').set_index(['star','plate']); m5=pd.read_csv('measure5.csv').set_index(['star','plate'])
V={}
def v(f,lab,ks):
    for k in ks.split(): V[(f,k+'_0')]=lab
A,B,C,D='separate image','bulge on the glare','lost in glare','blend listed, not the star'
v('eri2',A,'a4920 a19891 b34821 b42827 a3331 a14226 a16539 a19796'); v('eri2',B,'mf39320 mf39404 mf39750 rb2294 rb4643'); v('eri2',C,'rb2102 rb6930 b76032 dsb530 dsb541 dsb542 dsb637 dsb964 dsb1809 dsb2054 dsb2887')
v('hyi',A,'a21219 a26547 mf9939 b52034'); v('hyi',B,'a14151 a21468 a24507 rb6335 rb13454 rb14603 mf39394 mf39794 mf37867'); v('hyi',C,'a26383 rb12450 mf39763 dsb530 dsb541 dsb627 dsb637 dsb1100 dsb1794 dsb2401 dsb2887')
v('aps',A,'b20443 mf3905 a15522 mf23480 a25318 a25843 rb7820 rb7823 rb7824'); v('aps',D,'am27673'); v('aps',B,'rb10012 rb16730 rb16760 rb16942 rb16971 dsb93 dsb95 dsb99 dsb102 dsb879 dsb2047 dsb2560 dsb2647'); v('aps',C,'a25865')
v('cha',A,'b20871 a4906 a16763 mf23260 a17614 mf36098 mf19806 b75993'); v('cha',B,'mf19637 rb7972 rb9515 rb10458 rb11418 mf39402 dsb990 dsb1046'); v('cha',C,'rb16677 rb16869 dsb36 dsb229 dsb354 dsb366 dsb983 dsb1780')
O=[]
for p in P.itertuples():
    k=(p.star,p.key); r=m2.loc[k]; med=S[p.star]['med']; M=[]
    if r.snr1==r.snr1: M.append((r.mag1,r.snr1,r.call1,r.lim1))
    if p.group=='late' and p.star in('eri2','hyi'):
        q=m4.loc[k]; M.append((q.mag,q.snr,q.call,q.lim3)); sp=q.spread
        q=m5.loc[k]; M.append((q.mag,q.snr,q.call,q.lim3))
    else:
        sp=r.spread
        if r.snr2==r.snr2: M.append((r.mag2,r.snr2,r.call2,r.lim2))
        if k in m3.index and m3.loc[k].snr3==m3.loc[k].snr3: q=m3.loc[k]; M.append((q.mag3,q.snr3,q.call3,q.lim3))
    good=[m for m in M if m[1]>=3 and m[0]==m[0]]; nn=sum(m[2]=='normal' for m in M); mm=np.median([m[0] for m in good]) if good else np.nan
    if V[k]==D: c='not usable (blend)'; mm=np.nan
    elif not M: c='too few comparison stars'
    elif nn>=min(2,len(M)): c='normal'
    elif len(good)>=min(2,len(M)) and mm<med-.5: c='present, reads bright'
    elif len(good)>=min(2,len(M)) and mm<=med+1: c='present'
    elif sum(m[2]=='faint' for m in M)>=min(2,len(M)): c='reads faint'
    else: c='not measurable'
    O.append(dict(star=p.star,plate=p.key[:-2],year=round(p.t,2),series=p.series,group=p.group,plate_limit=round(p.lim,2),dasch_listed_mag=round(p.m,2) if p.m==p.m else '',visual=V[k],call=c,measured_mag=round(mm,2) if mm==mm else np.nan,three_sigma_limit=round(float(np.median([m[3] for m in M])),2) if M else np.nan,comparison_spread=round(sp,2) if sp==sp else np.nan,usual_mag=med,methods_run=len(M),methods_normal=nn,mags_by_method=' / '.join('%.1f (%.1f sigma)'%(m[0],m[1]) if m[0]==m[0] else 'none' for m in M),key=p.key))
O.append(dict(star='aps',plate='b75919',year=1951.72,series='b',group='late_extra_not_scored',plate_limit=13.81,dasch_listed_mag=13.80,visual=A,call='normal',measured_mag=13.70,three_sigma_limit=15.57,comparison_spread=.24,usual_mag=13.71,methods_run=1,methods_normal=1,mags_by_method='13.7 (16.5 sigma)',key='b75919_0'))
O=pd.DataFrame(O); O.drop(columns='key').to_csv('results.csv',index=False); T=O.assign(plate=O.key); T.to_csv('_for_sheet.csv',index=False)
print(O.groupby(['star','group','call']).size().to_string()); print(O[O.group=='late'][['star','plate','year','visual','call','measured_mag','three_sigma_limit','comparison_spread','mags_by_method']].to_string()); print(O[O.group=='early_unlisted'][['star','plate','visual','call','measured_mag']].to_string())
for f in S: e=O[(O.star==f)&(O.group!='late')&(O.call.isin(['normal','present','present, reads bright']))]; print(f,'usual',S[f]['med'],'early plates measured the same way: median %.2f, range %.1f-%.1f, n=%d'%(e.measured_mag.median(),e.measured_mag.min(),e.measured_mag.max(),len(e)))
