"""Floating-point parameter search only. Never used as a certificate."""
import numpy as np
from scipy.special import gamma, hyp1f1
from scipy.optimize import minimize
for m in [5,6,7,8,9,10,11,12]:
 s=1-1/m
 c=2**(-s/2)*gamma((1-s)/2)/np.sqrt(np.pi)
 for x in np.arange(22,31,.1):
  lam=x**s/(4.7114*c)-.00002
  U=.65
  def f(z):
   return np.maximum(0,1-(hyp1f1(s/2,.5,-z*z/2)-(1-lam)*np.exp(-z*z/2-U*z/(m+1)))/lam)
  b=np.linspace(0,3,601)
  need=max((hyp1f1(s/2,.5,-b*b/2)-lam)*np.exp(b*b/2+U*b/(m+1)))
  u=U*((np.arange(100)+.5)/100)**m
  weights=m*U**(1/m)/(100*c*np.sqrt(2*np.pi))*np.exp(-u*u/2)
  def obj(par):
   k,a=par
   t=k*k/(x*x*u)
   return np.dot(weights,np.maximum(2*(1-max(.5,min(1,k)**s)), f(t+a)+f(np.maximum(t-a,0))))
  val=min(minimize(obj, init,bounds=[(.01,1),(0,10)],method="Nelder-Mead").fun for init in [[.8,0],[.85,.7],[1,2]])
  if val>need+.002:
   print(m,round(x,3),lam,val-need,flush=True)
   break
