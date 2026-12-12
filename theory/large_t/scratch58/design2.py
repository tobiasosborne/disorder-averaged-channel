# exploratory design. Tabulate effect of a conservative upper tail on all neighbouring site laws
from design import *
from scipy.special import comb
s=2/3
def th(s,A):
 u=(2*(s/np.e)**s)**s*gamma(1+s)**(1-s)/(1-s)
 return np.exp(-A**2/2)/(A*np.sqrt(2*np.pi))*(u*(A+0.8)**s+ 2*gamma(1+s)/A**s)
def test(lam, b, probs=[0,0,0,0],cut=[1.5,2,2.5,3],gamma=.18):
 a=gamma*(b/D)**2
 res=np.array([0])
 weights=np.array([1.])
 t=1.
 u=np.maximum(0,(b**2-(lam*np.array(cut))**2)/4)
 r=u*a/(a+u)
 for j in range(4):
  res=np.add.outer(res,np.r_[r,0]).ravel()
  weights=np.outer(weights,-np.diff([1]+probs+[0])).ravel()
 Kc=K(s,b)
 return Kc*lam**s*np.dot(weights,th(s,np.sqrt(b**2+res)/lam))
for p in [[0,0,0,0],[.5,.25,.12,.04],[.7,.45,.2,.08],[1,.65,.3,.1],[1,.8,.4,.15]]:
 for b in [.54,.56,.58,.60]:
  print(p,b,brentq(lambda lam:test(lam,b,p)-1,.1,.25))
