"""Shared helpers: read a cutout, find the plate's small position offset, aperture sums, glare ring."""
import json,glob,gzip,csv,io,numpy as np,pandas as pd,warnings
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd
warnings.filterwarnings('ignore'); PX=1.44
def census(f):
    c=pd.DataFrame(json.load(open(glob.glob(f'REPO/runs/2026-12-23-dimming-batch*/{f}/census.json')[0]))['sources'].values())
    for k in ('ra_deg','dec_deg','stdmag','color'): c[k]=pd.to_numeric(c[k],errors='coerce')
    return c
def pmof(n):
    r=json.load(gzip.open(f'lc/{n}.json.gz')); h=r[0].split(','); i,j=h.index('pm_ra_masyr'),h.index('pm_dec_masyr')
    v=[(float(x[i]),float(x[j])) for x in csv.reader(r[1:]) if x[i] and x[j]]; return tuple(np.median(v,0)) if v else (0.,0.)
def move(ra,dec,pm,t): return ra+pm[0]/3.6e6*(t-2000)/np.cos(np.radians(dec)),dec+pm[1]/3.6e6*(t-2000)
class Plate:
    def __init__(s,fn,cen):
        h=fits.open(fn)[0]; d=h.data.astype(float); s.w=WCS(h.header); s.bad=(d<=0)|~np.isfinite(d)
        lo,med,hi=np.percentile(d[~s.bad],[.5,50,99.5]); s.sign=1  # archive cutouts: stars are high values
        d[s.bad]=med; bg=nd.zoom(nd.median_filter(d[::8,::8],31),8,order=1)[:d.shape[0],:d.shape[1]]
        if bg.shape!=d.shape: bg=np.pad(bg,((0,d.shape[0]-bg.shape[0]),(0,d.shape[1]-bg.shape[1])),mode='edge')
        s.d=s.sign*(d-bg); s.sig=1.4826*np.median(abs(s.d-np.median(s.d))); s.bgv=med; s.raw=d; s.off=np.zeros(2); s.noff=0
        s.align(cen)
    def xy(s,ra,dec): return np.array(s.w.all_world2pix(ra,dec,0))+s.off
    def align(s,cen):
        """offset = median (centroid - predicted) over isolated catalogue stars brighter than 13.5"""
        for box in (14,8):
            o=[]
            for x in cen.itertuples():
                p=s.xy(x.ra,x.dec); i,j=int(round(p[1])),int(round(p[0]))
                if not(20<i<s.d.shape[0]-20 and 20<j<s.d.shape[1]-20): continue
                q=nd.gaussian_filter(s.d[i-box-4:i+box+5,j-box-4:j+box+5],1.5)[4:-4,4:-4]
                if q.max()<5*s.sig: continue
                m=q>.5*q.max(); L,_=nd.label(m); k=L==L[np.unravel_index(q.argmax(),q.shape)]; yy,xx=np.where(k); v=q[k]; o.append(((xx*v).sum()/v.sum()+j-box-p[0],(yy*v).sum()/v.sum()+i-box-p[1]))
            if len(o)>=3: o=np.array(o); s.off=s.off+np.median(o,0); s.noff=len(o); s.offsc=1.4826*np.median(abs(o-np.median(o,0)))*PX
    def ap(s,p,r):
        i,j=int(round(p[1])),int(round(p[0])); R=int(np.ceil(r))+1
        if i-R<0 or j-R<0 or i+R+1>s.d.shape[0] or j+R+1>s.d.shape[1]: return np.nan
        yy,xx=np.mgrid[i-R:i+R+1,j-R:j+R+1]; k=np.hypot(yy-p[1],xx-p[0])<=r; return s.d[i-R:i+R+1,j-R:j+R+1][k].mean()
