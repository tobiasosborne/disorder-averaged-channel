# exploratory design. Optimize one certification row using analytic absolute bounds.
from design2 import *
import math
B0=(1+np.sqrt(3))/2
xx=np.array(np.cos(np.arange(10000)*np.pi/5000))
u=2*xx[::10,None]+2*xx[None,::10]
P=6*B0-B0**3
print(P,3*B0**2-6)
m0=( (-6*B0/(u+P) - ((3*B0**2-6)/(u+P))**2)/-3).mean()**.5
print('m0',m0,D*m0)
def star(lam, b, probs,cut):
 a=.18*(b/D)**2
 res=np.array([0])
 weights=np.array([1.])
 t=1.
 u=np.maximum(0,(b**2-(lam*np.array(cut))**2)/4)
 r=u*a/(a+u)
 for j in range(4):
  res=np.add.outer(res,np.r_[r,0]).ravel()
  weights=np.outer(weights,-np.diff([1]+probs+[0])).ravel()
 g=D-b; k=np.log1p(.66*g/(1+np.sqrt(3)))
 Kc=(2*D*.90/(.34*g))**s*(1/np.tanh(.5*k*.99))**(2-s)
 # by |z|≤|z-v|+|v| for v>A, use .8 or improved (z²+1)^1/2
 B=np.sqrt(b**2+res)/lam
 u=(2*(s/np.e)**s)**s*gamma(1+s)**(1-s)/(1-s)
 printlam=False
 bad=np.exp(-B**2/2)/(B*np.sqrt(2*np.pi))*(u*(B+1/B)**s+ 3/B**s)
 return Kc*lam**s*np.dot(weights,bad)
for P,X in [([.8,.60,.4,.21,.10],[1,1.5,2,2.5,3]),([.85,.65,.45,.25,.12],[1,1.5,2,2.5,3]),([.79,.58,.37,.2,.08],[1,1.5,2,2.5,3]),([.99,.75,.50,.30,.15],[1,1.5,2,2.5,3])]:
 for b in [.565,.57,.575,.58]:
  print(P,b,brentq(lambda lam:star(lam,b,P,X)-1,.1,.25),star(.17,b,P,X))
