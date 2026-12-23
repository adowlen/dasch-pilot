"""Contact sheet per star. Each plate gets two crops: wide (4.5') and tight (100" half-width scaled to the neighbour's glare). Cross-hair gap marks the star, dashed circle the mirror point, circles the neighbours."""
import sys,numpy as np,pandas as pd,json,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from lib4 import *
S=json.load(open('stars.json')); P=pd.read_csv('plates.csv'); H=float(sys.argv[2]) if len(sys.argv)>2 else 90; only=sys.argv[1].split(','); tag=sys.argv[3] if len(sys.argv)>3 else 'tight'
for f in only:
    s=S[f]; c=census(f); pmt=s['pm']; pmn=pmof(s['nb']); z=P[P.star==f].copy(); z['o']=z.group.map({'early_listed':0,'early_unlisted':1,'late':2}); z=z.sort_values(['o','scale','t'])
    cb=c[(c.stdmag<13.5)&(c.stdmag>9.5)].rename(columns={'ra_deg':'ra','dec_deg':'dec'}); n=len(z); C=6; fig,ax=plt.subplots(int(np.ceil(n/C)),C,figsize=(C*3,int(np.ceil(n/C))*3.25)); ax=ax.ravel()
    [a.axis('off') for a in ax]
    for a,p in zip(ax,z.itertuples()):
        try: q=Plate(f'cut/{f}_{p.key}.fits.gz',cb)
        except Exception as e: a.set_title(p.key+' '+str(e)[:30],fontsize=7); continue
        t=q.xy(*move(s['ra'],s['dec'],pmt,p.t)); b=q.xy(*move(s['nra'],s['ndec'],pmn,p.t)); R=int(H/PX); cx,cy=(t+b)/2 if H<200 else t; i,j=int(cy),int(cx); y0,x0=max(i-R,0),max(j-R,0); im=q.d[y0:i+R+1,x0:j+R+1]
        a.imshow(im,cmap='gray_r',origin='lower',vmin=-2*q.sig,vmax=max(np.percentile(im,99.7),8*q.sig),interpolation='nearest',extent=(x0-.5,x0+im.shape[1]-.5,y0-.5,y0+im.shape[0]-.5))
        th=np.linspace(0,6.3,60)
        for k in (0,90,180,270): u=np.array([np.cos(np.radians(k)),np.sin(np.radians(k))]); a.plot(*(t[:,None]+u[:,None]*np.array([5,10]) if H<200 else t[:,None]+u[:,None]*np.array([8,18])),color='red',lw=1.2)
        for x in c[(c.stdmag<17)].itertuples():
            w=q.xy(x.ra_deg,x.dec_deg)
            if x.ref_text!=s['target'] and abs(w-[cx,cy]).max()<R: a.plot(w[0]+7*np.cos(th),w[1]+7*np.sin(th),color='dodgerblue',lw=.7)
        a.set_xlim(cx-R,cx+R); a.set_ylim(cy-R,cy+R); a.invert_xaxis() if False else None
        a.set_title(f"{p.key[:-2]} {p.t:.1f} {p.scale:.0f}\"/mm lim {p.lim:.1f}\n{p.group.replace('_',' ')}"+(f' listed {p.m:.1f}' if p.m==p.m else ''),fontsize=8,color={'late':'darkred','early_unlisted':'black','early_listed':'darkgreen'}[p.group]); print(f,p.key,'offset arcsec',np.round(q.off*PX,1),q.noff,'scatter',round(getattr(q,'offsc',9),1),'sign',q.sign,'sig',round(q.sig))
    fig.suptitle(f"{f}: red ticks = the star, blue circles = catalogue neighbours; {2*H:.0f} arcsec wide",fontsize=10); fig.tight_layout(); fig.savefig(f'look_{f}_{tag}.png',dpi=95); plt.close()
