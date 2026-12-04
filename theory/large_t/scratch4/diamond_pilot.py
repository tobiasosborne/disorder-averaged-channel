import numpy as np
from scipy.special import ndtr
from math import sqrt,pi,exp
from scipy.optimize import minimize
for sig,m,E,k in [(21,4,1.8,.78),(12,4,2.1,1.02),(6,5,2.5,1.26),(4,6,3,1.5),(2.309,8,4,2.25),(2.309,8,3.6,1.95)]:
 h=1/sig;s=1-1/m;q=4*h**s/k;best=(0,None)
 for l in range(1,8):
  sites=[(x,y) for x in range(-l-1,l+2) for y in range(-l-1,l+2) if 1<=abs(x)+abs(y)<=l+1];inside=[i for i in sites if sum(map(abs,i))<=l];outside=sorted(set(sites)-set(inside));dist=lambda i,j:abs(i[0]-j[0])+abs(i[1]-j[1]); A=np.array([[dist(i,j)==1 for i in inside] for j in inside]);T=np.array([[dist(i,j)==1 for i in inside] for j in outside]);nb=np.array([sum(map(abs,i))==1 for i in inside]);B=sqrt(1-q);r=(1-q/2-B)/(q/2)
  for v in np.arange(.4,E-.2,.1):
   z=np.linalg.solve((E-v)*np.eye(len(inside))-h*A,h*nb);p=ndtr(v)**len(z)
   if np.min(z)<0 or p<1.e-5:continue
   res=(h*(T@z))**s; err=np.sum(res)/(k*(1-q));zz=np.linalg.norm(z)
   # Pointwise 2D ordinary-walk resolvent is at most the summed marginal over a coordinate. Also positive series, so a Manhattan-distance bound.
   er2=h**s/k*sum(res[f]*sum(min(q**dist(i,j)/(1-q),r**max(abs(i[0]-j[0]),abs(i[1]-j[1]))/B) for j in inside if sum(map(abs,j))==1) for f,i in enumerate(outside))
   for p1 in [.1,.2,.3,.4,.5,.6]:
    for p2 in [.1,.2,.3]:
     t=(err/(p*p1))**(1/s);b=(er2/(p*p2))**(1/s)
     val=2*ndtr(-E-b)*p*(1-p1-p2)/(1+(zz+t)**2)
     if val>best[0]:best=(val,(l,round(v,2),p1,p2,zz,t,b))
 print(sig,E,best,flush=True)
