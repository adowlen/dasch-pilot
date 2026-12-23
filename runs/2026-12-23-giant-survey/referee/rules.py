import numpy as np, csv, sys, time
rng=np.random.default_rng(20261223)
lc=[x for x in csv.DictReader(open('REPO/candidates/dim_ind_J220044_lightcurve.csv')) if x['use']=='True' and x['ser'] not in('dsr','dsy')]
t=np.array([float(x['t']) for x in lc]); s=np.array([x['ser'] for x in lc]); lim=np.array([float(x['lim']) for x in lc])
o=np.argsort(t); t,s,lim=t[o],s[o],lim[o]
keep=np.r_[True,np.diff(np.floor(t*365.25))>0]; t,s,lim=t[keep],s[keep],lim[keep]
su,si=np.unique(s,return_inverse=True); N=len(t); td=t*365.25
DUR=np.array([60,90,120,180,270,365,550,730,1095,1825,2920,3650])/365.25
WIN=[]
for i in range(N):
    for D in DUR:
        j=np.searchsorted(t,t[i]+D,'right')
        if j-i>=5 and t[j-1]-t[i]>=60/365.25 and i>=5 and N-j>=5 and len(set(si[i:j]))>=2: WIN.append((i,j))
WIN=sorted(set(WIN)); print('nights',N,'windows',len(WIN),flush=True)
def mad(x): return 1.4826*np.median(abs(x-np.median(x)))
LEN=np.array([t[j-1]-t[i] for i,j in WIN])*365.25
def plan(m):
    """plan's literal rule: median>=0.5 below usual, >=3x scatter, flanks normal(within .25). returns depth list"""
    base=np.median(m); sc=1.4826*np.median(abs(np.diff(m)))/2**.5
    c=np.array([np.median(m[i:j]) for i,j in WIN])-base
    ok=(c>=.5)&(c>=3*sc)
    r=[]
    for k in np.flatnonzero(ok):
        i,j=WIN[k]
        if abs(np.median(m[i-5:i])-base)<.25 and abs(np.median(m[j:j+5])-base)<.25: r.append((c[k],k))
    return r
F=1/np.geomspace(20,2500,4000)
def ls(tt,y,top=1):
    # normalised power on grid
    w=2*np.pi*np.outer(F,tt); C=np.cos(w);S=np.sin(w); y=y-y.mean()
    a=(C@y)**2/(C**2).sum(1)+(S@y)**2/(S**2).sum(1)
    return a/(y@y)
W=2*np.pi*np.outer(F,td); CW,SW=np.cos(W).astype('f4'),np.sin(W).astype('f4')
def longest(m,mask):
    y=m[mask]-np.median(m[mask]); y=np.clip(y,-3*mad(y)-1e-9,3*mad(y)+1e-9); y=y-y.mean()
    C,S=CW[:,mask],SW[:,mask]
    p=((C@y)**2/(C**2).sum(1)+(S@y)**2/(S**2).sum(1))/(y@y)
    thr=1-(1e-3/2000)**(2/(mask.sum()-3)) if mask.sum()>20 else 1
    pk=np.flatnonzero((p>thr)&(p>=.25*p.max()))
    return (1/F[pk]).max() if len(pk) else 0
def prop(m,cand):
    """proposed: extra tests on the plan's candidates"""
    out=[]
    for d,k in sorted(cand,reverse=True)[:25]:
        i,j=WIN[k]; mask=np.ones(N,bool); mask[max(0,i-0):j]=False
        base=np.median(m[mask]); 
        if LEN[k]<180: continue
        if np.percentile(m[i:j],25)<base+.25: continue      # bright quarter must also be faint
        P=longest(m,mask)
        if LEN[k]<1.5*P: continue
        # same-length windows elsewhere in the same star: excluded overlapping; depth must exceed 1.5x the deepest
        oth=[np.median(m[a:b])-base for a,b in WIN2.get(k,[]) ]
        out.append((d,k)); break
    return out
WIN2={}
def sr(P,pp,Q=6):
    # damped stochastic oscillator, sampled daily-ish by OU quadratures
    tau=Q*P; n=N; a=np.empty(n);b=np.empty(n); a[0],b[0]=rng.normal(size=2)
    r=np.exp(-np.diff(td)/tau)
    for i in range(1,n):
        q=(1-r[i-1]**2)**.5; a[i]=r[i-1]*a[i-1]+q*rng.normal(); b[i]=r[i-1]*b[i-1]+q*rng.normal()
    ph=2*np.pi*td/P
    return pp/3.2*(a*np.cos(ph)+b*np.sin(ph))   # rms so typical peak-to-peak ~pp
def lsp(P,pp):
    # dips: eclipse-like half of cycle, small jitter in depth per cycle
    ph=(td/P+rng.random()); c=np.floor(ph).astype(int); f=ph-c
    dep=dict(); A=np.array([dep.setdefault(x,max(0,rng.normal(1,.25))) for x in c])
    return pp*A*np.where(f<.6,np.sin(np.pi*f/.6),0)
def noise(): return rng.normal(0,.15,N)
U=lambda a,b: rng.uniform(a,b); L=lambda a,b: np.exp(rng.uniform(np.log(a),np.log(b)))
G={'constant':lambda:0*td,
 'small SR (0.1-0.3 mag, 20-60 d)':lambda:sr(L(20,60),U(.1,.3)),
 'SR (0.4-1.2 mag, 60-200 d)':lambda:sr(L(60,200),U(.4,1.2)),
 'SR + LSP (0.4-1.0 mag, 300-1500 d)':lambda:sr(L(60,150),U(.2,.6))+lsp(L(300,1500),U(.4,1.0)),
 'Mira (3-5 mag, 200-400 d)':lambda:U(1.5,2.5)*np.sin(2*np.pi*td/L(200,400)+U(0,6.28))+0*td}
def surrogate(m,nper=6):
    # shape-preserving: greedy periods with 2 harmonics, each component time-shifted at random; residual nights shuffled
    r=m-np.median(m); out=np.zeros(N)
    for _ in range(nper):
        y=r-r.mean(); p=((CW@y)**2/(CW**2).sum(1)+(SW@y)**2/(SW**2).sum(1))/(y@y)
        if p.max()<1-(1e-3/2000)**(2/(N-3)): break
        P=1/F[p.argmax()]
        X=lambda tt:np.column_stack([np.ones(N)]+[f(2*np.pi*h*tt/P) for h in(1,2) for f in(np.cos,np.sin)])
        c=np.linalg.lstsq(X(td),r,rcond=None)[0]; r=r-X(td)@c; out+=X(td+rng.uniform(0,P))@c
    return out+rng.permutation(r)
def inject(m,depth,yrs):
    for _ in range(50):
        t0=rng.uniform(t[0]+1,t[-1]-yrs-1); w=(t>=t0)&(t<=t0+yrs)
        if w.sum()>=5: break
    q=m.copy(); q[w]+=depth; return q,w
def hit(ev,w): 
    return any(w[WIN[k][0]:WIN[k][1]].mean()>.5 for _,k in ev)

_c={}
_plan=plan
def plan(m):
    key=m.tobytes()
    if _c.get('k')!=key: _c['k']=key; _c['v']=_plan(m)
    return _c['v']
def rule(m,k,bq=.25,minlen=180):
    r=[]
    for d,w in plan(m):
        i,j=WIN[w]
        if LEN[w]<minlen: continue
        out=np.r_[m[:i],m[j:]]
        if d<k*mad(out): continue
        if bq is not None and np.percentile(m[i:j],25)<np.median(out)+bq: continue
        r.append((d,w))
    return r
V={'plan(night scatter)':lambda m:plan(m),'total x3':lambda m:rule(m,3,None,60),'total x3+quarter+180d':lambda m:rule(m,3),'total x2.5+quarter+180d':lambda m:rule(m,2.5),'total x2+quarter+180d':lambda m:rule(m,2)}
n=int(sys.argv[1])
for name,g in list(G.items())[1:]:
    c={v:[0,0]+[0]*5 for v in V}
    for q0 in range(n):
        m=g()+noise()
        for v,f in V.items(): c[v][0]+=bool(f(m))
        for v,f in V.items(): c[v][1]+=bool(f(-m))
        if q0<n//2:
            for a,(dep,yr) in enumerate(((.5,3),(.75,3),(1,1),(1,3),(2,3))):
                q,w=inject(m,dep,yr)
                for v,f in V.items(): c[v][2+a]+=hit(f(q),w)
    print(name)
    for v,x in c.items(): print('   %-26s false fade %5.2f%%  false bright %5.2f%% | catch .5/3y .75/3y 1/1y 1/3y 2/3y:'%(v,100*x[0]/n,100*x[1]/n),[round(200*y/n) for y in x[2:]],flush=True)
