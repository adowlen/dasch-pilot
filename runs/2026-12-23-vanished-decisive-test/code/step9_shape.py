"""Is the bulge at the star's place just the shape of every bright star on that plate? Rows: target field, lone twin (or glare analog), mean of isolated 10.5-13 mag stars."""
import sys,json,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from lib4 import *; from step6_measure import isolated
S=json.load(open('stars.json')); P=pd.read_csv('plates.csv'); X={'eri2':('twin','T804511171'),'hyi':('twin','APASS_J013617.3-594104'),'aps':('analog','S2100132195'),'cha':('analog','APASS_J072656.6-822145')}
f=sys.argv[1]; s=S[f]; c=census(f); k,n=X[f]; w=c[c.ref_text==n].iloc[0]; cs=isolated(c,(s['target'],s['nb'])); pmn=pmof(s['nb']); z=P[(P.star==f)&(P.group=='late')].sort_values('t'); H=48
if k=='analog':
    g=c[(c.stdmag<11.2)&(np.hypot((c.ra_deg-w.ra_deg)*np.cos(np.radians(w.dec_deg)),c.dec_deg-w.dec_deg)*3600<30)&(c.ref_text!=n)].iloc[0]
def crop(q,p,h=H):
    yy,xx=np.mgrid[-h:h+1,-h:h+1]; return nd.map_coordinates(q.d,[yy+p[1],xx+p[0]],order=1,mode='constant')
fig,ax=plt.subplots(6,len(z)//2*1,figsize=(len(z)//2*2.6,6*2.7)); 
for i,p in enumerate(z.itertuples()):
    r0,col=(0,i) if i<6 else (3,i-6); near=lambda a,d:cs[(np.hypot((cs.ra-a)*np.cos(np.radians(d)),cs.dec-d)*60<13)&(cs.stdmag<14.8)]
    q=Plate(f'cut/{f}_{p.key}.fits.gz',near(s['ra'],s['dec'])); t=q.xy(*move(s['ra'],s['dec'],s['pm'],p.t)); b=q.xy(*move(s['nra'],s['ndec'],pmn,p.t))
    u=Plate(f'cut/{f}{k}_{p.key}.fits.gz',near(w.ra_deg,w.dec_deg)); tb=u.xy(w.ra_deg,w.dec_deg) if k=='twin' else u.xy(g.ra_deg,g.dec_deg); tt=tb+(t-b) if k=='twin' else u.xy(w.ra_deg,w.dec_deg)
    st=[]
    for x in cs[(cs.stdmag>10)&(cs.stdmag<13.2)].itertuples():
        for Q in (q,u):
            e=Q.xy(x.ra,x.dec)
            if H+3<e[0]<Q.d.shape[1]-H-3 and H+3<e[1]<Q.d.shape[0]-H-3: a=crop(Q,e); st.append(a/a[H-2:H+3,H-2:H+3].mean())
    ims=[(crop(q,b),t-b,'target field'),(crop(u,tb),tt-tb,k),(np.median(st,0) if st else np.zeros((3,3)),t-b,f'mean of {len(st)} stars')]
    for r,(im,v,l) in enumerate(ims):
        A=ax[r0+r,col]; m=np.nanmax(im); A.imshow(im,cmap='gray_r',origin='lower',vmin=0,vmax=.75*m,extent=(-H-.5,H+.5,-H-.5,H+.5)); sg=(q.sig if r<2 else None); A.contour(np.linspace(-H,H,im.shape[0]),np.linspace(-H,H,im.shape[0]),nd.gaussian_filter(im,1.2),levels=np.array([.08,.2,.4,.6,.8])*m,colors='dodgerblue',linewidths=.7); A.plot(0,0,'+',color='cyan'); A.plot(*v,'x' if r!=2 and not(r==1 and k=='twin') else '+',color='red',ms=9); A.axis('off'); A.set_title((p.key[:-2]+f' {p.t:.1f} ' if r==0 else '')+l,fontsize=8)
fig.suptitle(f'{f}: cyan = bright star centre, red x = the star (red + = same place, nothing catalogued there)',fontsize=10); fig.tight_layout(); fig.savefig(f'look_{f}_shape.png',dpi=85)
