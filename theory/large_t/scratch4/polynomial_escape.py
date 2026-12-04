"""Finite closed sums. A four-site exterior test divided by its vector DOS norm."""
from mpmath import iv
from math import comb,factorial
iv.dps=35;I=iv.mpf;d=11
for sig in ('21','12','6','4','2.309'):
 h=1/I(sig);M=I(0)
 for n in range(0,2*d+1,2):
  S=sum(comb(n,j)*I(factorial(d))**2/iv.sqrt(I(factorial(d-j))*factorial(d-n+j)) for j in range(max(0,n-d),min(n,d)+1))
  M+=S*comb(n,n//2)**2*h**n/factorial(n)
 # Test vector is the normalized sum of four axial endpoints. For its
 # spectral polynomial norm, quadratic-form Cauchy gives at most four times
 # the local DOS norm. Only the bad-state term uses this cost.
 den=((I(441))**(I(1)/3)+4**(I(1)/3))**3
 print(sig,'Hermite norm upper',M,'escape lower',4*h**(2*d)/(den*M))
