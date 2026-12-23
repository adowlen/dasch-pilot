"""Step 7: one figure per unexplained event (plus the Indus check): whole history, and a close-up with the comparison stars' own scatter on the same plates."""
import sys,os,pickle,json,glob as _glob,pathlib,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'WORK/shallow'); from common import *
exec(open(os.environ['CS_PLUGINS']+'/claude-science/skills/sci-core-figure-style/kernel.py','rb').read())
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C,SER=pickle.load(open(OUT+'cache/curves.pkl','rb')); inv={v:str(k) for k,v in SER.items()}; S=pd.read_pickle(OUT+'cache/stars.pkl'); os.makedirs(OUT+'figures',exist_ok=True)
MK=['o','s','^','D','v','P','X']; CL=['#0072B2','#D55E00','#009E73','#CC79A7','#8A6D00','#4B0092','#333333']
def zeroed(s): c=C[s]; e,nv,z,sg,_=run(c,1,0,1,99,full=True); return pd.DataFrame(dict(t=c['tn'][c['night']],key=c['key'],ser=[inv[k] for k in c['ser']],y=c['x']-z[c['ser']])).dropna()
def flagged(s,a,b):
    i=S.index[S.ref_text==s][0]; F=pd.read_pickle(OUT+f'cache/raw_{S.field[i]}.pkl'); F['ser']=F.ser.astype(str); F['t']=2000+(F.jd-2451545)/365.25; z=F[F.use].groupby(['star','ser']).m.agg(['median','size']).reset_index(); F=F.merge(z[z['size']>=20],on=['star','ser']); F['dm']=F.m-F['median']
    ids=set(S.index[S.ref_text.isin(C[s]['comps'])]); G=F[F.t.between(a,b)&F.dm.notna()&(F.dm.abs()<3)&(np.hypot(F.raoff,F.deoff)<20)]; k=['ser','plate','mos','exp']; m=G[G.star.isin(ids)].groupby(k).dm.agg(['median','size']).reset_index(); o=G[(G.star==i)&~G.use].merge(m[m['size']>=6].rename(columns={'median':'cm','size':'n'}),on=k); o['y']=o.dm-o.cm; return o
def fig(s,ev0,ev1,a,b,title,fn):
    d=zeroed(s); w=d[d.t.between(a,b)]; f=flagged(s,a,b); order=[x for x in d[d.t.between(ev0-.01,ev1+.01)].ser.value_counts().index]; order+=[x for x in pd.concat([w.ser,f.ser]).value_counts().index if x not in order]; order=order[:7]
    cs=[zeroed(x) for x in C[s]['comps'] if x in C]; cs=pd.concat([x[x.key.isin(set(w.key))] for x in cs[:12]]) if cs else w.iloc[:0]
    apply_figure_style(sizes=(9,8,7)); F,ax=plt.subplots(2,1,figsize=(7.2,5.0),layout='constrained')
    ax[0].scatter(d.t,d.y,s=3,color='#777777',lw=0); ax[0].axvspan(ev0,ev1 if ev1-ev0>.6 else ev0+.6,color='#D55E00',alpha=.25,lw=0); lo,hi=np.nanmin(d.y),np.nanmax(d.y)
    ax[0].set_ylim(min(hi,2.4)+.1,max(lo,-1.6)-.1); ax[0].set_ylabel('Fainter by (mag)'); ax[0].set_title(title+' — all plates; shaded: the event')
    ax[1].scatter(cs.t,cs.y,s=5,color='#BBBBBB',lw=0,label='Comparison stars',zorder=1)
    for k,x in enumerate(order):
        q=w[w.ser==x]; g=f[f.ser==x]
        if len(q): ax[1].scatter(q.t,q.y,s=22,marker=MK[k],color=CL[k],lw=0,label=x.upper()+' camera',zorder=3)
        if len(g): ax[1].scatter(g.t,g.y,s=24,marker=MK[k],facecolor='none',edgecolor=CL[k],lw=.9,label=x.upper()+', flagged',zorder=2)
    ax[1].axhline(0,color='#999999',lw=.6,zorder=0); ax[1].axvspan(ev0,ev1,color='#D55E00',alpha=.10,lw=0,zorder=0); y=np.r_[w.y,f.y,cs.y,1.0,-.6]; ax[1].set_ylim(min(np.nanmax(y),2.4)+.12,max(np.nanmin(y),-1.6)-.12); ax[1].set_xlim(a,b)
    ax[1].set_ylabel('Fainter by (mag)'); ax[1].set_xlabel('Year'); ax[1].ticklabel_format(useOffset=False); F.legend(*ax[1].get_legend_handles_labels(),loc='outside lower center',ncols=4,columnspacing=1.2,handletextpad=.3)
    # Shows: light curve of one star against its comparison stars: year across, magnitudes fainter than usual down. Top whole record, bottom close-up by camera.
    # Methods:
    # 1. Star's magnitude minus its own usual value on that camera, minus the median change of 6 to 12 similar comparison stars on the plate.
    # 2. Wrong-date and blind plates, rows with a solution number above 0 and meteor cameras left out.
    # 3. Grey points: the comparison stars measured the same way. Open markers: detections that the quality cuts reject, shown for reference only.
    p=OUT+'figures/'+fn+'.png'; F.savefig(p,dpi=200); check_figure(F,p,final_width_in=7.2,min_pt=7,pictures=False); plt.close(F)
if __name__=='__main__':
    fig('T936703801',1952.66,1953.03,1951,1954.3,'T936703801 (Mensa)','one_camera_T936703801')
    fig('APASS_J165749.7-815018',1931.55,1932.58,1930.4,1934,'APASS J165749.7-815018 (Apus)','one_camera_J165749')
    fig('APASS_J204157.8-202505',1939.63,1940.37,1938.7,1941.4,'APASS J204157.8-202505 (Capricornus)','one_camera_J204157')
    fig('APASS_J114545.5+653205',1948.24,1948.91,1947.3,1950,'APASS J114545.5+653205 (Ursa Major)','one_camera_J114545')
    fig('APASS_J110240.6+551427',1943.16,1943.91,1941.8,1945.3,'APASS J110240.6+551427, known semi-regular variable','known_variable_J110240')
    fig('APASS_J220044.7-542312',1904.4,1909.5,1894,1926,'Indus star, not recovered','indus_check')
