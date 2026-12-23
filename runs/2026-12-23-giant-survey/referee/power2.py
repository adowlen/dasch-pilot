import numpy as np
from scipy.stats import binom,poisson
def pw(nd,npl,rd,rp,cd,cp,a=.01):
    p0=nd*cd/(nd*cd+npl*cp); md,mp=nd*rd*cd,npl*rp*cp; tot=0
    for kp in range(0,80):
        w=poisson.pmf(kp,mp)
        if w<1e-12 and kp>mp: break
        kd=next(k for k in range(0,200) if binom.sf(k-1,k+kp,p0)<a)
        tot+=w*poisson.sf(kd-1,md)
    return tot
for nd,npl in((400,400),(400,1600)):
  for cd,cp in((.3,.6),(.45,.45)):
    print(nd,npl,cd,cp,[round(100*pw(nd,npl,r,r/10,cd,cp),1) for r in(.001,.005,.01,.02,.05)])
# raw Fisher bias if equal true rates but unequal catch: dusty .3 plain .6 -> ratio needed
print('raw ratio seen if true ratio 10:', 10*.3/.6)
