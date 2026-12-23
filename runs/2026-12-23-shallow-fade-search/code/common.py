import ctypes,os,subprocess,numpy as np,pandas as pd
OUT='WORK/shallow/'; so=OUT+'search.so'
if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(OUT+'search.c'): subprocess.run(['gcc','-O3','-march=native','-shared','-fPIC','-o',so,OUT+'search.c','-lm'],check=True)
L=ctypes.CDLL(so); _d=np.ctypeslib.ndpointer(np.float64,flags='C'); _i=np.ctypeslib.ndpointer(np.int32,flags='C')
L.search.argtypes=[ctypes.c_int,_i,_d,_i,_d,_d,ctypes.c_double,ctypes.c_ulonglong,ctypes.c_int,ctypes.c_double,ctypes.c_int,_d,_i,ctypes.c_int,_d,_d,_d]; L.search.restype=ctypes.c_int
COL=['i','j','t0','t1','depth','score','nights','nagree','ndisagree','before','after','n_before','n_after','wander']
def run(c,sign=1,seed=0,want2=1,minscore=2.,maxev=6,mask=None,full=False):
    """c: dict night,tn,ser,x,csd. Returns event array (rows of COL)."""
    nn=len(c['tn']); o=np.zeros(14*maxev); mask=np.zeros(nn,np.int32) if mask is None else mask; nv=np.zeros(nn); z=np.zeros(64); s=np.zeros(64)
    n=L.search(len(c['x']),c['night'],c['tn'],c['ser'],c['x'],c['csd'],float(sign),seed,want2,minscore,maxev,o,mask,nn,nv,z,s); e=o[:14*n].reshape(n,14)
    return (e,nv,z,s,mask) if full else e
def make(jd,ser,x,csd):
    """sort plates by night (JD floor = noon UT, which falls in daytime at every DASCH site)"""
    k=np.argsort(jd,kind='stable'); jd=jd[k]; nt=np.floor(jd); u,inv=np.unique(nt,return_inverse=True); first=np.searchsorted(nt,u); tn=2000+(jd[first]-2451545)/365.25
    return dict(night=inv.astype(np.int32),tn=tn.astype(float),ser=ser[k].astype(np.int32),x=x[k].astype(float),csd=csd[k].astype(float)),k
