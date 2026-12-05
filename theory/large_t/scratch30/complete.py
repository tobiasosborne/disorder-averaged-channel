"""Conic selection and rational completion-of-squares verification; imports are selection-only."""
from fractions import Fraction as F
def fit(G,q,aa,cross,end):
 import clarabel as cl
 import numpy as np
 from scipy.sparse import coo_matrix,csc_matrix
 # x in units of .001, y in units of .001, c in units of .01.
 V=np.array([[float(z/E**2)*.001 for z in W] for _,W,E in end])
 a=np.array([float(z) for z in aa]);g=np.array([float(z) for z in G]);q=np.array([float(z) for z in q])
 n=len(V);size=n+14
 # c index n, lambda n+1, twelve y at n+2..n+13
 arr=[];rhs=[];cones=[]
 def row(vec,b):arr.append(vec);rhs.append(b)
 for i in list(range(n))+[n+1]:
  z=np.zeros(size);z[i]=-1;row(z,0)
 cones.append(cl.NonnegativeConeT(n+1))
 for j in range(12):
  # den*yy >= [a*(G-c-lambda*q)]^2. Normalize each SOC to a typical denominator.
  scale=max(.00001,abs(g[j]),q[j])
  den=np.zeros(size);den[:n]=V[:,j]/scale;den[n]=.01/scale
  y=np.zeros(size);y[n+2+j]=.001*scale
  z=np.zeros(size);z[n]=-.02*a[j];z[n+1]=-2*a[j]*q[j]
  row(-den-y,-g[j]/scale);row(-z,2*a[j]*g[j]);row(-den+y,-g[j]/scale)
  cones.append(cl.SecondOrderConeT(3))
 A=coo_matrix(np.array(arr)).tocsc();obj=np.ones(size)*.001;obj[n]=.01*(1-sum(a*a));obj[n+1]=2*float(cross)
 opts=cl.DefaultSettings();opts.verbose=False;opts.max_iter=120;opts.max_threads=1
 sol=cl.DefaultSolver(csc_matrix((size,size)),obj*1000,A,np.array(rhs),cones,opts).solve()
 v=sol.x
 return (F(round(v[n]*10**9),10**11),max(F(0),F(round(v[n+1]*10**9),10**9)),[max(0,F(round(x*10**11),10**14)) for x in v[:n]])
def check(G,q,upper,lower,cross,end,pr):
 from barrier import up
 c,lam,xx=pr;assert lam>=0 and all(x>=0 for x in xx) and len(xx)==len(end)
 gam=[g-c for g in G]
 den=[sum(x*w[j]/E**2 for x,(_,w,E) in zip(xx,end) if x)-z for j,z in enumerate(gam)]
 # If rounding made a denominator nonpositive, enlarge the identity multiplier.
 add=max(F(0),F(1,10**11)-min(den));cost=sum(xx)+add*end[0][2]**2
 upperbound=c+sum(z*(hi if z>=0 else lo)**2 for z,lo,hi in zip(gam,lower,upper))+2*lam*cross+cost
 return upperbound+sum((z-lam*qi)**2*hi**2/(d+add) for z,qi,hi,d in zip(gam,q,upper,den))
