"""Directed column transfer and spectral-mass certificate. J units."""
from fractions import Fraction as F
from collections import defaultdict
from math import comb
from mpmath import iv
from time import monotonic
start=monotonic();iv.dps=35;I=iv.mpf
def res(wstr):
 w=F(wstr);wi=I(wstr);M=1/iv.sqrt(2*iv.pi);total=I(0)
 # Lower masses in |standard normal| on positive bins by density at right endpoint.
 dz=I(1)/32
 weights=[2*dz*M*iv.exp(-(k*dz)**2/2) for k in range(1,161)]
 for j in range(1,61):
  e=F(j,20)
  # Deterministic U_n((E+A_y)/2) vector. Its coefficients in E and y
  # are nonnegative up to signs after factoring E powers: expansion of
  # 1/(1-(z+z^-1)t+t^2-Et) in Et/(1-zt)(1-t/z).
  free=[]
  for n in range(12):
   c=defaultdict(F)
   for k in range(n+1):
    for a in range(n-k+1):
     b=n-k-a;c[a-b]+=e**k*comb(a+k,k)*comb(b+k,k)
   free.append(sum(x*x for x in c.values()))
  L=[]
  for n in range(12):
   L.append(free[n]+w*w*sum(free[k]*L[n-1-k] for k in range(n)))
  # two exterior columns, far coefficient = L[d-1], near = L[d]
  Z=sum((1 if shell==0 else 8*shell)*(L[11-shell]+L[10-shell]) for shell in range(11))
  ei=I(e.numerator)/e.denominator
  # Boole + Gaussian rearrangement: |self-energy| stochastically <=8/(w|N(0,1)|).
  density=sum(weights[k-1]*M/wi*iv.exp(-(ei+8/(wi*((k-1)*dz)))**2/(2*wi**2)) for k in range(2,161))
  mass=density/10  # two reflected bins of width 1/20
  den=mass+M/(10*wi)*I(Z.numerator)/Z.denominator
  total+=mass**2/den
 exp=0
 while total*10**exp<1000:exp+=1
 return int((total*10**exp).a)-1,exp
for w in ('2.309','4','6','8','10'):print(w,res(w),flush=True)
print('seconds',round(monotonic()-start,2))
