"""Exact cubic path counts and interval postprocessing of the successful row."""
from itertools import product
from math import comb
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"review4_scratch"))
from certificate_audit import gamma_inverse_integer
from mpmath import iv

def counts(function, q, n):
    directions=[tuple(s*int(i==j) for j in range(q)) for i in range(q) for s in (-1,1)]
    start=(0,)*q
    visits={start}
    def dfs(x,steps):
        if steps==0:
            return int(function(x))
        count=0
        for direction in directions:
            y=tuple(a+b for a,b in zip(x,direction))
            if y not in visits:
                visits.add(y)
                count+=dfs(y,steps-1)
                visits.remove(y)
        return count
    return dfs(start,n)
for D,d in product([1,2,3],range(1,5)):
    axis=(d,)+(0,)*(D-1)
    assert counts(lambda x:x==axis,D,d+2)==(D-1)*d*(d+1)
    assert counts(lambda x:x[0]>=d and x!=axis,D,d+1)==1+2*(D-1)*(d+1)
    axial=set(tuple(s*d*int(i==j) for i in range(D)) for j in range(D) for s in (-1,1))
    cube_factor=2*D*(1+2*(D-1)*(d+1)) if d>=2 else 2*D+8*comb(D,2)
    assert counts(lambda x:max(map(abs,x))>=d and x not in axial,D,d+1)==cube_factor
print("Exact path counts passed for D = 1, 2, 3 and distances 1 through 4.")
iv.dps=35
I=iv.mpf
s=I(8)/9
c=2**(-s/2)*gamma_inverse_integer(18)/iv.sqrt(iv.pi)
critical=(I("4.7114")*I(".542")*c)**(1/s)
endpoint=I("26.644219")
assert critical<endpoint and endpoint<I("26.65")
print("Open threshold for this row:",critical)
print("Closed endpoint contraction:",(critical/endpoint)**s)
