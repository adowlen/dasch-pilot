import numpy as np
from scipy.stats import binom, hypergeom, norm
def kcrit(nd,npl,kp,a=.01):
    # smallest dusty count with one-sided Fisher p<a given kp plain events
    for kd in range(0,nd+1):
        if hypergeom.sf(kd-1,nd+npl,nd,kd+kp)<a: return kd
    return nd+1
def power(nd,npl,rd,rp,c,cp=None,fd=0,fp=0):
    cp=c if cp is None else cp
    qd=rd*c+fd; qp=rp*cp+fp
    tot=0; kp=0; cum=0
    while cum<1-1e-9 and kp<=npl:
        w=binom.pmf(kp,npl,qp); tot+=w*binom.sf(kcrit(nd,npl,kp)-1,nd,qd); cum+=w; kp+=1
    return tot
R=[.001,.005,.01,.02,.05]
print('critical counts 400v400',[kcrit(400,400,k) for k in range(4)],'400v1600',[kcrit(400,1600,k) for k in range(5)],'400v1200',[kcrit(400,1200,k) for k in range(4)])
for nd,npl in [(400,400),(400,1200),(400,1600)]:
  print(nd,npl)
  for r in R: print('  %.1f%%'%(100*r),['%.4f'%power(nd,npl,r,r/10,c) for c in (.3,.45,.6)])
print('N per sample for 80% power, 1:1 and dusty N at 1:4')
for r in R:
  o=[]
  for ratio in (1,4):
    for c in (.3,.45,.6):
      lo,hi=10,200
      while power(hi,hi*ratio,r,r/10,c)<.8: lo=hi; hi*=2
      while hi-lo>max(2,hi*.01):
        m=(lo+hi)//2
        if power(m,m*ratio,r,r/10,c)<.8: lo=m
        else: hi=m
      o.append(hi)
  print('  %.1f%%'%(100*r),o)
print('expected detected in 400',[[round(400*r*c,2) for c in (.3,.45,.6)] for r in R])
print('P(at least one) c=.45',[round(1-(1-r*.45)**400,3) for r in R])
print('95%% upper limit for zero events: ',{c:round(100*(1-.05**(1/400))/c,2) for c in (.3,.45,.6)})
print('1600 plain',{c:round(100*(1-.05**(1/1600))/c,2) for c in (.3,.45,.6)})
from scipy.stats import beta
print('k: 95%% two-sided CI on rate, c=.45',{k:(round(100*beta.ppf(.025,k,401-k)/.45,2) if k else 0,round(100*beta.ppf(.975,k+1,400-k)/.45,2)) for k in (1,2,3,4,7)})
print('smallest true rate w 80% power at 400v400, 400v1600')
for npl in (400,1600):
  o=[]
  for c in (.3,.45,.6):
    for r in np.arange(.005,.2,.0005):
      if power(400,npl,r,r/10,c)>=.8: o.append(round(100*r,2)); break
  print(npl,o)
# false-positive from pulsation: no dust effect, dusty sample has extra false events
for f in (.005,.01,.02,.03): print('false fade rate dusty',f,'plain 0: P(p<.01)=%.3f'%power(400,400,0,0,.45,fd=f),' 1:4 %.3f'%power(400,1600,0,0,.45,fd=f))
# W4 contamination
print('K-W4 scatter: P(plain intrinsic .18 >.55) for W4 S/N',{sn:round(norm.sf((.55-.18)/np.hypot(1.0857/sn,.08)),4) for sn in (5,7,10,15,20)})
