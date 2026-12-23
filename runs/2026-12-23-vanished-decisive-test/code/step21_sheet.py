"""Final contact sheet per star: one tile per plate, 115 arcsec wide, stretch set by the bright star's own peak, contours show shoulders."""
import sys,json,os,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from lib4 import *; from step6_measure import isolated
S=json.load(open('stars.json')); P=pd.read_csv('plates.csv'); R=pd.read_csv('_for_sheet.csv').set_index(['star','plate']) if os.path.exists('_for_sheet.csv') else None; H=40; yy,xx=np.mgrid[-H:H+1,-H:H+1]; G=np.arange(-H,H+1)
NM={'eri2':'Eridanus (eri2)','hyi':'Hydrus (hyi)','aps':'Apus (aps)','cha':'Chamaeleon (cha)'}; GN={'early_listed':'early, listed','early_unlisted':'early, NOT listed','late':'late, not listed'}; CO={'early_listed':'#1b7837','early_unlisted':'#5b5b5b','late':'#b2182b'}
for f in sys.argv[1:] or list(S):
    s=S[f]; c=census(f); c=c[np.maximum(abs(((c.ra_deg-s['ra']+180)%360-180)*np.cos(np.radians(s['dec']))),abs(c.dec_deg-s['dec']))*60<9.6]; cs=isolated(c,(s['target'],s['nb'])); cs=cs[cs.stdmag<14.9]; pmn=pmof(s['nb']); fig,ax=plt.subplots(4,6,figsize=(16.5,14.2)); k={'early_listed':0,'early_unlisted':4,'late':12}
    for g,z in P[P.star==f].sort_values('t').groupby('group',sort=False):
        for i,p in enumerate(z.itertuples()):
            a=ax.ravel()[k[g]+i]; q=Plate(f'cut/{f}_{p.key}.fits.gz',cs); t=q.xy(*move(s['ra'],s['dec'],s['pm'],p.t)); b=q.xy(*move(s['nra'],s['ndec'],pmn,p.t)); m0=(t+b)/2; im=nd.gaussian_filter(nd.map_coordinates(q.d,[yy+m0[1],xx+m0[0]],order=1,mode='nearest'),.7); bv=b-m0; pk=nd.map_coordinates(nd.gaussian_filter(im,1),[[bv[1]+H],[bv[0]+H]],order=1)[0]; pk=max(pk,.6*np.percentile(im,99.7)); a.imshow(im,cmap='gray_r',origin='lower',extent=(-H-.5,H+.5)*2,vmin=-q.sig,vmax=pk*.95)
            a.contour(G,G,nd.gaussian_filter(im,.8),levels=pk*np.array([.1,.2,.35,.5,.65,.8]),colors='dodgerblue',linewidths=.6)
            v=t-m0
            for d in (0,90,180,270): w=np.array([np.cos(np.radians(d)),np.sin(np.radians(d))]); a.plot(*(v[:,None]+w[:,None]*np.array([5,11])),color='red',lw=1.8)
            for x in c[c.stdmag<17].itertuples():
                w=q.xy(x.ra_deg,x.dec_deg)-m0
                if x.ref_text!=s['target'] and abs(w).max()<H: a.add_patch(plt.Circle(w,8,fill=False,color='orange',lw=1.1))
            a.set_xlim(-H,H); a.set_ylim(-H,H); a.set_xticks([]); a.set_yticks([]); [sp.set_color(CO[g]) or sp.set_linewidth(2.2) for sp in a.spines.values()]
            r=R.loc[(f,p.key)] if R is not None else None; extra='' if r is None else f"\n{r.visual}; "+(f"{r.call} ({r.measured_mag:.1f})" if r.measured_mag==r.measured_mag else r.call); a.set_title(f"{p.key[:-2]}  {p.t:.1f}  {p.scale:.0f}\"/mm\n{GN[g]}"+(f' {p.m:.1f}' if p.m==p.m else '')+extra,fontsize=9,color=CO[g])
    fig.suptitle(f"{NM[f]}: red ticks = the star's place, orange circles = catalogued neighbours, blue = contours. Each tile is 115 arcsec wide. Usual magnitude {s['med']:.1f}.",fontsize=12); fig.tight_layout(rect=(0,0,1,.97),h_pad=1.6); fig.savefig(f'sheet_{f}.png',dpi=88); plt.close()
