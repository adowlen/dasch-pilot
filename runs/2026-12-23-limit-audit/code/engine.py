"""Fast reimplementation of both detectors (numba) and several injection models."""
import numpy as np, numba as nb
DUR=np.array([5.,8.,12.,16.,20.])
@nb.njit(cache=True)
def _med(a):
    return np.median(a)
@nb.njit(cache=True)
def v2(t,m,ser,nser):
    """detector v2 (no depth gate). returns merged spans."""
    n=len(t); out=[(0.,0.)]; out.pop()
    if n<100: return out
    order=np.argsort(m); ms=m[order]
    for L in DUR:
        a=np.floor(t[0]*2)/2
        while a+L<=t[-1]+1e-9:
            b=a+L; i=np.searchsorted(t,a); j=np.searchsorted(t,b); nw=j-i
            if nw>=8 and n-nw>=20:
                no=n-nw; k1=(no-1)//2; k2=no//2; c=0; v1=0.; vv=0.
                for q in range(n):
                    w=order[q]
                    if w<i or w>=j:
                        if c==k1: v1=ms[q]
                        if c==k2: vv=ms[q]; break
                        c+=1
                mo=(v1+vv)/2; W=m[i:j]; mi=np.median(W); dep=mi-mo
                if dep>=1.0:
                    ny=1; gap=0.
                    for q in range(i+1,j):
                        if np.floor(t[q])!=np.floor(t[q-1]): ny+=1
                        gap=max(gap,t[q]-t[q-1])
                    ff=(W>mo+.5).mean()
                    if ny/L>=.5 and gap<=2.5 and ff>=.7:
                        om=np.concatenate((m[:i],m[j:])); so=1.4826*np.median(np.abs(om-mo)); si=1.4826*np.median(np.abs(W-mi))
                        se=np.sqrt((1.2533*si)**2/nw+(1.2533*so)**2/no)
                        if dep/max(se,.02)>=8:
                            g=0
                            for s in range(nser):
                                mm=W[ser[i:j]==s]
                                if len(mm)>=2 and np.median(mm)-mo>=.7: g+=1
                            if g>=2: out.append((a,b))
            a+=.5
    return out
@nb.njit(cache=True)
def miss(t,ser,deep,norm,nser):
    out=[(0.,0.)]; out.pop(); n=len(t); N=np.zeros((nser,n+1)); K=np.zeros((nser,n+1)); al=np.zeros(n+1)
    for q in range(n):
        for s in range(nser): N[s,q+1]=N[s,q]; K[s,q+1]=K[s,q]
        al[q+1]=al[q]
        if deep[q]:
            N[ser[q],q+1]+=1
            if norm[q]: K[ser[q],q+1]+=1; al[q+1]+=1
    good=np.zeros(nser,np.bool_); ng=0
    for s in range(nser):
        if N[s,n]>=10: good[s]=True; ng+=1
    if ng<2: return out
    for L in DUR:
        a=np.floor(t[0]*2)/2
        while a<t[-1]-L:
            i=np.searchsorted(t,a); j=np.searchsorted(t,a+L); E=0.; ks=0.; cam=0
            for s in range(nser):
                if not good[s]: continue
                nn=N[s,j]-N[s,i]; k=K[s,j]-K[s,i]; no=N[s,n]-nn
                if no>=5:
                    e=nn*(K[s,n]-k)/no; E+=e; ks+=k
                    if e>=2 and k<=.5*e: cam+=1
            if E>=8 and ks<=.3*E and cam>=2 and al[i]>=5 and al[n]-al[j]>=5:
                y=-1.; ny=0
                for q in range(i,j):
                    if deep[q] and np.floor(t[q])!=y: y=np.floor(t[q]); ny+=1
                if ny>=.5*L: out.append((a,a+L))
            a+=.5
    return out
def merge(ev):
    o=[]
    for a,b in sorted(ev):
        if o and a<o[-1][1]: o[-1][1]=max(o[-1][1],b)
        else: o.append([a,b])
    return o
def hit(ev,st,en,L,frac=.5): return max([min(en,b)-max(st,a) for a,b in ev],default=0)>=frac*L
