"""Uniform decimal intervals from the signed remainders and positivity."""
from signedtail import terms,interval
from fractions import Fraction as Q
from pathlib import Path
from math import ceil,comb
s=[(int(i),Q(c)) for i,c in [r.split() for r in Path(__file__).with_name('taylor38.out').read_text().splitlines()]]
def polytop(coeff,t):
    # Bernstein control maximum on the entire interval [0,t].
    n=coeff[-1][0]
    return max(sum(c*t**j*Q(comb(k,j),comb(n,j)) for j,c in coeff if j<=k) for k in range(n+1))
def upper(pairs,coeff,t):
    return polytop(coeff,t)+interval(pairs,t)[1]
for n in (22,34,38):
    coeff=[(j,c) for j,c in s if j<=n];pairs=terms(n)
    # The maximum Bernstein coefficient cannot decrease upon interval expansion:
    # subdivision by de Casteljau gives convex combinations of the old controls.
    lo,hi=0,4000
    assert upper(pairs,coeff,Q(hi,1000))>Q(1,100)
    while hi-lo>1:
        mid=(lo+hi)//2
        if upper(pairs,coeff,Q(mid,1000))<=Q(1,100):lo=mid
        else:hi=mid
    print(n,lo,hi,ceil(upper(pairs,coeff,Q(lo,1000))*10**12),flush=True)
