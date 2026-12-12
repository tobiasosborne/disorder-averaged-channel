# exploratory design. Optimisation with loans split only among demanding sites.
from row import *
from collections import Counter
import itertools
def hist(p):
 h=Counter()
 for i in itertools.product(range(2),repeat=8):
    h[tuple(sorted([1+i[j]+i[j+4]+i[4+((j-1)%4)] for j in range(4)]))]+=p**sum(i)*(1-p)**(8-sum(i))
 return h
def loan(lam,b=.57,k=.015,wgt=.00015,delt=0,coef=.18,sl=.78):
 a=coef*(b/D)**2
 u=np.maximum(0,(b**2-(lam*cut)**2))
 rs=np.array([np.r_[u*a/(a*m+u),0] for m in range(1,5)])
 weights=np.array([1.])
 for j in range(4):
  weights=np.outer(weights,-np.diff([1]+list(probs)+[0])).ravel()
 g=D-b-(1+sqrt(3))*expm1(k)-delt
 Kc=(2*D*sl/g)**s*(1/tanh(.5*(k-wgt/s)))**(2-s)
 cost=0
 for ms,wt in hist(probs[np.searchsorted(cut,b/lam+1e-14)-1]).items():
  res=np.array([0])
  for m in ms: res=np.add.outer(res,rs[m-1]).ravel()
  B=np.sqrt(b**2+res)/lam
  bad=np.exp(-B**2/2)/(B*sqrt(2*pi))*(B**s*(2.68+(2/3)/B**2*(1.34+3.3))+ (1+(1+1/B**2)**(1/3))/B**s)
  cost+=wt*np.dot(weights,bad)
 return Kc*lam**s*cost,Kc
if __name__=='__main__':
 for b in [.54,.55,.56,.57,.58,.59]:
  k=.24*(D-b)
  for wgt in [.00015,.001,.002]:
   print(b,wgt,loan(.19,b,k,wgt),brentq(lambda lam:loan(lam,b,k,wgt)[0]-1,.1,.25))
