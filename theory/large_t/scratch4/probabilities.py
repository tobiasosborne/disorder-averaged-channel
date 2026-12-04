"""Scalar interval computations. Lengths in lattice units and energies in sigma units."""
from mpmath import iv
iv.dps=35; I=iv.mpf
rho=1/iv.sqrt(2*iv.pi)
# Simple Mills bounds, and a short positive local integral for the central band.
def gausstail(x,lower):return rho*iv.exp(-x*x/2)*(x/(1+x*x) if lower else 1/x)
def dn(x):return float(x.a)*.999999999 if x>0 else 0
def erf01(x):  # alternating series at small nonnegative x
 a=I(1);v=I(1)
 for j in range(1,70):
  a*=-x*x/j;v+=a/(2*j+1)
 return 2*x*v/iv.sqrt(iv.pi)+I(['0','1e-32'])
for sig,m,E,q in [('21',4,'1.8','.78'),('12',4,'2.1','1.02'),('6',5,'2.5','1.26'),('4',6,'3','1.50'),('2.309',8,'4','2.25')]:
 h=1/I(sig);s=1-1/I(m); E=I(E);q=4*h**s/I(q);rr=(1-q/2+iv.sqrt(1-q))/(q/2); B=iv.sqrt(1-q); g=(s/2)**(s/2)*(1-s/2)**(1-s/2)
 best0=best10=0
 # Weyl supplies the IDS tail upper bound at K. Isolated high sites supply
 # the lower bound at E; summing both disjoint bands is legitimate.
 for t in ('.4','.7','1','1.5','2'):
  K=E+4*h+I(t);p=gausstail(E,True); mass=2*(p*(1-gausstail(E,False))**4-gausstail(K-4*h,False))
  for l in range(1,81):
   retained=mass-2*(K-E)*rho*g*4*rr**(-l-1)/(B*(1-1/rr));pp=dn(retained)
   zero=dn(retained/(2*l+1)**2); ten=pp if l<=10 else dn(retained/(2*((l+10)//11)+1)**2)
   if zero>best0:best0=zero;cfg0=(t,l)
   if ten>best10:best10=ten;cfg10=(t,l)
 # If leakage in the central band is small, every eigenvector in that band
 # must pay a deterministic propagation cost in at least one exterior site.
 bestlo=0
 for ia in range(1,51):
  a=h*ia/10
  for ib in range(21,51):
   b0=h*ib/10;K=a+b0
   mass=2*a*rho*iv.exp(-a*a/2)*(1-4*h*h/(b0*b0));coef=2+(K+2*rho)/h; root=(coef+iv.sqrt(coef**2+4))/2
   # recurrence has boundary Z_0=Z_{-1}=1; prefactor 1+1/root works.
   z=(1+1/root)*root**11*(1+8*root/(root-1)**2)
   # optimize Markov threshold 3z/(2m) leaving m/3.
   prob=dn((mass/3)/(1+(3*z/(2*mass))**2))
   if prob>bestlo:bestlo=prob;cfglo=(ia,ib)
 # Explicit single-bond rational trial for the return upper endpoint.
 b=iv.sqrt(10)*h;B1=iv.sqrt(iv.pi)/(2*b)*iv.exp(b*b/4)*(1-erf01(b/2));Bm=iv.sqrt(iv.pi/2)/b*iv.exp(b*b/2)*(1-erf01(b/iv.sqrt(2)))
 upper=1-8*h*h*B1/(1+11*h*h*Bm)
 print(sig,'return lower',best0,cfg0,'retained lower',best10,cfg10,'escape lower',bestlo,cfglo,'bond return upper',float(upper.b)+1.e-12,flush=True)
