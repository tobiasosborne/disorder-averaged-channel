"""Integer lower sums of the tilted numerator minus q times its denominator.
The cell integrals of |v-a|^{-s} are exact differences of primitives.
"""
from mpmath import iv
import numpy as np
iv.dps=34
I=iv.mpf
Q=10**7; N=80; M=8; A=16
# Signed primitive uses one extra grid subdivision to include the midpoint.
def floor(x):return int((x*Q).a)-1
def ceil(x):return int((x*Q).b)+1
def test(sig,si,ei,qi):
 h=1/I(sig);s=1-1/I(si);e=I(ei);q=I(qi); cs=2**(-s/2)*iv.gamma((1-s)/2)/iv.sqrt(iv.pi); dens=lambda x: iv.exp(-x*x/2)/iv.sqrt(2*iv.pi)
 ix=np.arange(-M*N,M*N); length=len(ix)
 pl=np.array([max(0,floor(((I(max(0,j))/(2*N))**(1-s))/(1-s))) for j in range(2*N*(A+M)+5)]);pu=pl+3
 # Lower/upper signed primitive in units 1/Q.
 def primitive(j,upper):return np.where(j<0,-(pl if upper else pu)[abs(j)],(pu if upper else pl)[abs(j)])
 # For a in [j/N,(j+1)/N], a+y lies in two adjacent mesh cells.
 # No shift-dependent singular quadrature is needed.
 w=[]; p=n=I(0); radius=(A+M)*N; offset=A*N+radius
 for j in range(-offset,offset+1):
  x=I(j)/N;y=I(j+2)/N;l=max(I(0),e-y)**s-q
  d0=dens(max(abs(x),abs(y)));d1=dens(max(I(0),x,-y));w.append(floor(l*(d0 if l>=0 else d1)))
  if -M*N<=j<M*N:
   if l>=0:p+=l*d0/N
   else:n+=l*d1/N
 w=np.array(w); worst=10**22; yj=np.arange(-radius,radius)
 lo=np.maximum(0,primitive(2*yj+2,False)-primitive(2*yj,True));hi=primitive(2*yj+2,True)-primitive(2*yj,False)
 for j in range(-A*N,A*N):
  ww=w[offset+j-radius:offset+j+radius];ints=np.where(ww>=0,lo,hi)
  assert int(np.max(abs(ww)))*int(np.sum(ints))<2**63
  worst=min(worst,int(ww@ints))
 tail=2**((1-s)/2)*cs*iv.exp(-I(M)**2/4)
 # For |a|>A use |a|^s/|v-a|^s <= 1+|v|^s/|v-a|^s.
 # |v|^s rho_sqrt2(v) <= 4 rho_2(v), as in REPORT2.
 outside=p/(1+I(M)/A)**s+n/(1-I(M)/A)**s-q*iv.sqrt(2)*iv.exp(-I(M)**2/4)*(1+4*2**(-s)*cs)
 low=I(worst)/Q**2-q*tail
 assert low>0 and outside>0 and 4*h**s/q<1,(sig,ei,qi,low,outside)
 print(sig,si,ei,qi,'inner residual >=',floor(low)/Q,'outer scaled residual >=',floor(outside)/Q,'Q <=',ceil(4*h**s/q)/Q,flush=True)
if __name__=='__main__':
 for args in [('21',4,'1.25','.45'),('12',4,'1.65','.64'),('6',5,'2.18','1.00'),('4',6,'2.64','1.28'),('2.309',8,'3.60','1.95'),('2.309',8,'4.0','2.25'),('4',6,'3.0','1.50'),('6',5,'2.5','1.26'),('12',4,'2.1','1.02'),('21',4,'1.8','.78')]:test(*args)
