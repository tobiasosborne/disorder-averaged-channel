"""Referee: EXACT counterexample to 'inputs confined to the boundary row give only field-even drift'
(REPORT59 summary item 5 and 2A <1>3).  psi = (delta_(0,0)+delta_(1,0))/sqrt2 on the wall row of the
half-plane, alpha = 1/3.  Rational arithmetic only.

 (1) clean Taylor coefficients of d0(u) through degree N=25 (box so large that no pair of walks of
     total length <= 25 sees its walls): d0(u) = sqrt3 * sum_k S_k u^k, S_3 = 1/6, all R_k = 0.
 (2) Lagrange remainder |d0 - T_N| <= 2*8^N u^(N+1)/(N+1)!   (velocity derivative bound 2*8^k).
 (3) Gaussian comparison of 10A <1>1 (checked by the referee): |d^lam - d0| <= (4/3) lam^2 u^3.
 Hence a rational lower bound for the averaged displacement at u = 1/2, lam <= 1/5.
"""
from fractions import Fraction as Q
from math import factorial, isqrt
import ref2_row_exact as E
N=25
Rr,Sr=E.coeffs(1,N=N,R=20)
assert all(x==0 for x in Rr), Rr
assert Sr[3]==Q(1,6) and Sr[1]==0 and Sr[2]==0
print('S_k (d0 = sqrt3 * sum S_k u^k):',[str(x) for x in Sr[:12]],'...')
u=Q(1,2)
d=10**40; lo=Q(isqrt(3*d*d),d); hi=Q(isqrt(3*d*d)+1,d)
poly=sum(Sr[k]*u**k for k in range(N+1))
assert poly>0
low=poly*lo - Q(2*8**N,factorial(N+1))*u**(N+1)
print('clean d0(1/2) >= %.9f  (Taylor remainder <= %.2e)'%(float(low),float(Q(2*8**N,factorial(N+1))*u**(N+1))))
lam=Q(1,5)
low_dis=low-Q(4,3)*lam**2*u**3
print('averaged d^lam(1/2) >= %.9f for every 0 <= lam <= 1/5, at alpha=+1/3; equal and opposite at alpha=-1/3'%float(low_dis))
assert low_dis>Q(2,100)
