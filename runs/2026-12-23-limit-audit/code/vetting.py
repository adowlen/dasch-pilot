"""If a real fade is flagged only by the missing-plate search, would the viewing rule (normal on >=2 of the plates viewed -> false alarm) throw it out?
Assumes 4 plates drawn at random from the deep plates in the merged flagged window."""
import sys; sys.path.insert(0,'AUDIT')
import inject as J, engine as E, numpy as np, pandas as pd
from scipy.stats import hypergeom
ks=sorted(k for k in J.D if k in J.S.index)[::8]; o=[]
for i,k in enumerate(ks):
    p=J.prep(J.D[k]); t,ser,lim,m,st,ns=p; tu=t[st==2]
    if len(tu)<100: continue
    rng=np.random.default_rng([99,i]); L=rng.uniform(5,20); dp=rng.choice(J.DEP); s=tu[0]+3+rng.random()*(tu[-1]-tu[0]-6-L); w=(t>=s)&(t<s+L)
    med=np.median(m[st==2]); deep=np.isfinite(lim)&(lim>=med+.75)&(st!=1); nr=(st==2)&(abs(m+dp*w-med)<.5); ev=E.merge(E.miss(t,ser,deep,nr,ns)); b=[e for e in ev if min(s+L,e[1])-max(s,e[0])>=.5*L]
    if not b: continue
    a,b_=b[0]; g=deep&(t>=a)&(t<b_); n=g.sum(); q=(g&~w).sum(); sh=max(0,(s+L)-s)
    o.append((L,dp,n,q,1-hypergeom.cdf(1,n,q,min(4,n)),b_-a))
X=pd.DataFrame(o,columns='L dp deep outside p_dismiss window'.split()); print(len(X),'caught; share with >=2 truly normal plates in flagged window',(X.outside>=2).mean(),'mean chance that 4 random plates include >=2 normal ones',X.p_dismiss.mean()); print(X.groupby(pd.cut(X.L,[5,8,12,16,20])).p_dismiss.mean())
