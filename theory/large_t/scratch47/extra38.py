"""Exact consequences conditional on the coefficients supplied in unrefereed REPORT38."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sympy as sp
path=Path(__file__).parent.parent/'scratch38'/'taylor38.out'
c=[F(r.split()[1]) for r in path.read_text().splitlines()]
a=[(-1)**i*v/c[0] for i,v in enumerate(c)]
m=[factorial(i)*v for i,v in enumerate(a)]
P=[F(6,29),-F(19,20),1]
u=sum(x*y*m[i+j] for i,x in enumerate(P) for j,y in enumerate(P))
print('squared time',float(u),float(a[2]-a[1]**2))
assert u < -F(179,10**6) and a[2]-a[1]**2 < -F(136,1000)
for label,vals in [('Stieltjes',[a[i]*F(factorial(22+2*i),factorial(22)) for i in range(len(c))]),('Laplace',[m[i]*F(factorial(22+2*i),factorial(22)) for i in range(len(c))])]:
    for k in (0,1):
        for d in range(1,1+(len(vals)-k+1)//2):
            A=sp.Matrix(d,d,lambda i,j:vals[k+i+j])
            print(label,k,d,sp.sign(A.det()))
assert F(162122,10**6)**10>F(2323478,10**9)**3
