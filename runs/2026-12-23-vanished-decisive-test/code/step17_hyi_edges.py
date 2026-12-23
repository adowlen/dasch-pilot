"""Row per plate: bright star with the target, then the three lone twins, same scale. Contours show the outer edge; red x = the target's place."""
import sys,json,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from lib4 import *; from step6_measure import isolated
f=sys.argv[1]; TW={'eri2':['T804511171','T804509981','T804509491'],'hyi':['APASS_J013617.3-594104','APASS_J013046.2-593934','APASS_J013002.4-593024']}[f]
S=json.load(open('stars.json')); s=S[f]; P=pd.read_csv('plates.csv'); c=census(f); cs=isolated(c,(s['target'],s['nb'])); pmn=pmof(s['nb']); H=36; Z=P[(P.star==f)&(P.group=='late')].sort_values('t'); G=np.arange(-H,H+1)
fig,ax=plt.subplots(6,8,figsize=(8*2.1,6*2.25)); 
for i,p in enumerate(Z.itertuples()):
    v=None
    for j,(n,fn) in enumerate([(s['nb'],f'cut/{f}_{p.key}.fits.gz')]+[(n,f'cut/{f}twin{"" if k==0 else k+1}_{p.key}.fits.gz') for k,n in enumerate(TW)]):
        x=c[c.ref_text==n].iloc[0]; fl=cs[(np.maximum(abs((cs.ra-x.ra_deg)*np.cos(np.radians(x.dec_deg))),abs(cs.dec-x.dec_deg))*60<9.6)&(cs.stdmag<14.9)]; q=Plate(fn,fl); b=q.xy(*move(x.ra_deg,x.dec_deg,pmn if j==0 else (0,0),p.t))
        if j==0: v=q.xy(*move(s['ra'],s['dec'],s['pm'],p.t))-b
        yy,xx=np.mgrid[-H:H+1,-H:H+1]; im=nd.gaussian_filter(nd.map_coordinates(q.d,[yy+b[1],xx+b[0]],order=1,mode='nearest'),1); m=np.percentile(im,99.5); a=ax[i%6,j+4*(i//6)]; a.imshow(im,cmap='gray_r',origin='lower',extent=(-H-.5,H+.5)*2,vmin=0,vmax=m*1.1); a.contour(G,G,im,levels=m*np.array([.15,.35,.55,.75,.9]),colors=['dodgerblue']*4+['orange'],linewidths=.8); a.plot(0,0,'+c'); a.plot(*v,'xr' if j==0 else '+r'); a.set_xticks([]); a.set_yticks([]); a.set_title((f'{p.key[:-2]} {p.t:.1f} star' if j==0 else f'lone twin {x.stdmag:.1f}'),fontsize=8,color='darkred' if j==0 else 'k')
fig.tight_layout(); fig.savefig(f'look_{f}_twins.png',dpi=85)
