# exploratory design. Try refined growth estimates and cost of smaller CT decay.
from solve import *
probs=np.array([93,86,77,67,56,46,35,26,18,11,7,4])/100
cut=np.arange(.5,3.26,.25)
from math import *
for w in [2/3]:
 s=w
 print('constants')
 for j in [s,1+s]:
  print((2*(j/e)**j)**s*gamma(1+j)**(1-s)/(1-s))
 def row(lam,b=.57,k=.015,wgt=.00015,delt=0):
  a=.18*(b/D)**2
  u=np.maximum(0,(b**2-(lam*cut)**2)/4)
  r=u*a/(a+u)
  res=np.array([0])
  weights=np.array([1.])
  for j in range(4):
   res=np.add.outer(res,np.r_[r,0]).ravel()
   weights=np.outer(weights,-np.diff([1]+list(probs)+[0])).ravel()
  g=D-b-(1+sqrt(3))*expm1(k)-delt
  Kc=(2*D*.78/g)**s*(1/tanh(.5*(k-wgt/s)))**(2-s)
  B=np.sqrt(b**2+res)/lam
  bad=np.exp(-B**2/2)/(B*sqrt(2*pi))*(B**s*(2.68+(2/3)/B**2*(1.34+3.1))+ (1+(1+1/B**2)**(1/3))/B**s)
  return Kc*lam**s*np.dot(weights,bad),Kc
 for b in [.56,.565,.57,.575]:
  for wgt in [.00005,.00025,.0005,.001,.002]:
   print(b,wgt,row(.17,b,.015,wgt),brentq(lambda lam:row(lam,b,.015,wgt)[0]-1,.1,.25))
