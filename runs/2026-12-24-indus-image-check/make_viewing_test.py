import numpy as np, pandas as pd, io, base64, json
from astropy.wcs import WCS
from PIL import Image, ImageDraw
from scipy.ndimage import map_coordinates
D='/tmp/indus/'; K=pd.read_csv(D+'key_plates.csv',dtype={'series':str}); M=pd.read_csv(D+'measurements.csv',dtype={'series':str}); S=pd.read_csv(D+'key_stars.csv')
P0={1:(330.186246,-54.386707),2:(329.337334,-54.508866)}; sb=pd.read_csv(D+'stars_blind.csv').merge(S[['sid','ref_text','stdmag','color']],on='sid')
def comps(f):
    a,d=P0[f]; q=sb[sb.field==f].copy(); q['r']=np.hypot((q.ra-a)*np.cos(np.radians(d)),q.dec-d)*3600; own=q[q.r<5].stdmag.min(); print('field',f,'target mag',own); c=q[(q.r.between(35,170 if f==1 else 400))&q.stdmag.between(own+.2,own+1.2)].sort_values('r'); print(c[['ref_text','stdmag','color','r']].head(8).to_string()); return c
C={f:comps(f) for f in (1,2)}
import sys
if len(sys.argv)<2: sys.exit()
pick={1:sys.argv[1].split(','),2:sys.argv[2].split(',')}; pos={f:[tuple(sb[(sb.field==f)&(sb.ref_text==n)][['ra','dec']].iloc[0]) for n in pick[f]] for f in (1,2)}
AB=K[K.series.isin(['a','b'])&(K.code.isin(M.code))]; r=np.random.default_rng(int.from_bytes(__import__('os').urandom(8),'little'))
deep=AB[AB.yr.between(1905.3,1906.6)]; out=AB[(AB.yr<1904.4)&(AB.yr>1897)|(AB.yr>1910)&(AB.yr!=1922)]; out=out[out.lim>=deep.lim.min()-.3]; print('deep',len(deep),'outside',len(out)); o=out.sample(9,random_state=5)
T=[('star, fade',1,c) for c in deep.code]+[('star, other years',1,c) for c in o.code]+[('control, fade plates',2,c) for c in deep.code]; T+=[T[i] for i in r.choice(len(T),3,replace=False)]; T=[T[i] for i in r.permutation(len(T))]
N=560; imgs=[]; key=[]
for n,(what,f,c) in enumerate(T,1):
    H={1:150,2:410}[f]; z=np.load(f'{D}blind/{c}_{f}.npz'); im=z['im'].astype(float); w=WCS(str(z['wcs'])); a,d=P0[f]; k=int(r.integers(8)); th=(k%4)*np.pi/2; fl=-1 if k>3 else 1
    u=(np.arange(N)-N/2+.5)/(N/2)*H; X,Y=np.meshgrid(u,-u); x=(X*np.cos(th)-Y*np.sin(th))*fl; y=X*np.sin(th)+Y*np.cos(th); ra=a+x/3600/np.cos(np.radians(d)); de=d+y/3600; px,py=w.all_world2pix(ra.ravel(),de.ravel(),0); v=map_coordinates(im,[py,px],order=1,mode='constant',cval=np.nan).reshape(N,N)
    med=np.nanmedian(v); sd=1.4826*np.nanmedian(abs(v-med)); g=np.nan_to_num((v-med)/sd,nan=0); hi=max(12,np.percentile(g,99.8)); sgn=1; g=np.clip((g+2)/(hi+2),0,1); A=Image.fromarray((255*(1-g)).astype('uint8')).convert('RGB'); dr=ImageDraw.Draw(A)
    def xy(s): 
        x=(s[0]-a)*3600*np.cos(np.radians(d)); y=(s[1]-d)*3600; x*=fl; X=x*np.cos(th)+y*np.sin(th); Y=-x*np.sin(th)+y*np.cos(th); return (X/H+1)*N/2,(1-Y/H)*N/2
    def ring(p,R,col,lab=None):
        dr.ellipse([p[0]-R,p[1]-R,p[0]+R,p[1]+R],outline=col,width=3)
        if lab: dr.text((p[0]+R*.75,p[1]-R-6),lab,fill=col,font_size=22)
    ring(xy((a,d)),{1:34,2:20}[f],(196,60,20)); [ring(xy(s),{1:34,2:20}[f],(30,80,170),l) for s,l in zip(pos[f],'12')]
    b=io.BytesIO(); A.save(b,'PNG'); imgs.append(base64.b64encode(b.getvalue()).decode()); q=K[K.code==c].iloc[0]; key.append(dict(n=n,what=what,series=q.series,plate=q.platenum,year=q.yr,code=c)); A.save(f'im{n:02d}.png')
pd.DataFrame(key).to_csv('KEY_do_not_open.csv',index=False); json.dump(imgs,open('imgs.json','w')); W=6; sh=Image.new('RGB',(W*210,5*210)); [sh.paste(Image.open(f'im{i+1:02d}.png').resize((205,205)),((i%W)*210,(i//W)*210)) for i in range(len(T))]; sh.save('sheet.png'); print(len(T),'images',sum(map(len,imgs))//1000,'KB')
