# exploratory design. Second pass surrounding a site with high amplitude.
import numpy as np
from math import *
from itertools import product
D=(3-sqrt(3))/2
s=2/3
def test(lam=.20,b=.575,k=.014,wgt=.00015,delt=0,coef=.1829,sl=.76,fine=True,C=2.6):
 a=coef*(b/D)**2
 if fine:
  probs=np.array([93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8,6,5,3])/100
  cut=np.arange(.5,3.26,.125)
 else:
  probs=np.array([93,86,77,67,56,46,35,26,18,11,7,4])/100
  cut=np.arange(.5,3.26,.25)
 pp=-np.diff([1]+list(probs)+[0])
 ph=probs[np.searchsorted(cut,b/lam+1e-12)-1]
 nth=sum(cut<=b/lam+1e-12)
 z0=np.r_[np.maximum(0,(b**2-(lam*cut[:nth])**2)),0]
 pp=np.r_[pp[:nth],ph]
 def tr(a1): return a*a1/(a+a1)
 yc={}
 for perm in product([0,1],repeat=3):
  os=np.array([0.]);wts=np.array([1.]);cnt=np.array([1])
  for v in perm:
   os=np.add.outer(os,tr(z0/4)*v).ravel()
   wts=np.outer(wts,pp).ravel()
   cnt=np.add.outer(cnt,np.r_[np.zeros(nth),1]).ravel()
  X=tr((os[:,None]+z0[None,:-1])/cnt[:,None])
  r=np.exp(-X/(2*lam**2))@pp[:-1]
  yc[perm]=((r*r)@wts)
 av={}
 for l,r in product(range(2),repeat=2):
  av[l,r]=0
  for zz in product(range(2),repeat=5):
   hwt=ph**sum(zz)*(1-ph)**(5-sum(zz))
   vz=[zz[0]+zz[1]+zz[2],zz[1]+zz[3]+l,zz[2]+zz[4]+r]
   av[l,r]+=hwt*yc[tuple(int(v==0) for v in vz)]
 total=0
 for hh in product(range(2),repeat=4):
  total+=ph**sum(hh)*prod(sqrt(av[hh[i-1],hh[(i+1)%4]]) for i in range(4) if not hh[i])
 g=D-b-(1+sqrt(3))*expm1(k)-delt
 Kc=(D*sl/g)**s*(1/tanh(.5*(k-wgt/s)))**(2-s)
 B=b/lam
 bad=np.exp(-B**2/2)/(B*sqrt(2*pi))*(B**s*C+1/B**s)
 return Kc*lam**s*bad*total,Kc,total
if __name__=='__main__':
 for b in [.54,.55,.56,.57,.575,.58,.59,.60]:
  k=.24*(D-b)
  for fine in [True,False]:
   print(b,fine,test(.2,b,k,.00015,fine=fine))
