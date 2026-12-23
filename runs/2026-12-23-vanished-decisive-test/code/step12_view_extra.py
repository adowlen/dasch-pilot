import json,numpy as np,pandas as pd,matplotlib,sys; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from lib4 import *; from step6_measure import isolated
S=json.load(open('stars.json')); X=pd.read_csv('plates_extra.csv'); P=pd.read_csv('plates.csv'); H=33
f=sys.argv[1]; s=S[f]; c=census(f); cs=isolated(c,(s['target'],s['nb'])); cs=cs[(np.maximum(abs((cs.ra-s['ra'])*np.cos(np.radians(s['dec']))),abs(cs.dec-s['dec']))*60<9.6)&(cs.stdmag<14.9)]; z=pd.concat([X[X.star==f],P[(P.star==f)&P.series.isin(['b','mf'])]]).sort_values('t'); pmn=pmof(s['nb']); C=6; n=int(np.ceil(len(z)/C)); fig,ax=plt.subplots(2*n,C,figsize=(C*2.6,2*n*2.75),squeeze=False); [a.axis('off') for a in ax.ravel()]
for i,p in enumerate(z.itertuples()):
    q=Plate(f'cut/{f}_{p.key}.fits.gz',cs); t=q.xy(*move(s['ra'],s['dec'],s['pm'],p.t)); b=q.xy(*move(s['nra'],s['ndec'],pmn,p.t)); yy,xx=np.mgrid[-H:H+1,-H:H+1]; im=nd.map_coordinates(q.d,[yy+b[1],xx+b[0]],order=1,mode='nearest'); im=nd.gaussian_filter(im,.8); v=t-b; m=im.max(); a=ax[2*(i//C),i%C]; e=(-H-.5,H+.5,-H-.5,H+.5)
    a.imshow(im,cmap='magma',origin='lower',extent=e,vmin=0,vmax=m); a.contour(np.arange(-H,H+1),np.arange(-H,H+1),im,levels=m*np.arange(.1,1,.1),colors='white',linewidths=.5); a.plot(*v,'x',color='cyan'); a.plot(0,0,'+',color='lime'); a.set_title(f'{p.key[:-2]} {p.t:.1f} lim {p.lim:.1f} {p.group}',fontsize=8)
    a=ax[2*(i//C)+1,i%C]; u=v/np.hypot(*v); k=np.arange(-H,H+1); g=lambda w:nd.map_coordinates(im,[k*w[1]+H,k*w[0]+H],order=1); a.axis('on'); a.plot(k*PX,g(u),'r',lw=1.5); a.plot(k*PX,g(-u),'k--',lw=1); w=np.array([-u[1],u[0]]); a.plot(k*PX,g(w),'b:',lw=1); a.axvline(np.hypot(*v)*PX,color='r',lw=.5); a.set_xlim(0,48); a.tick_params(labelsize=6)
fig.tight_layout(); fig.savefig(f'look_{f}_sharp.png',dpi=80)
