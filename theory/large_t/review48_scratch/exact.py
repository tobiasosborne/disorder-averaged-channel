"""Referee checks. Comparisons are integer comparisons; decimals are display only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, factorial

def first(test, start, end):
    return next(i for i in range(start, end) if test(i))

w = F(2309, 1000)
for T in map(F, ['4.7','6','7','8']):
    def box(L):
        k=2*L-8
        return 8*T**k/factorial(k)
    def old(L):
        return 6*T**(L+1)/factorial(L+1)
    L=first(lambda L: box(L)<=F(1,1000), 10, 100)
    print('square', T, L, box(L), 'previous', box(L-1),
          'majorant', first(lambda L: old(L)<=F(1,1000),10,100))
    if T==7:
        continue
    def exterior2(r):
        k=r+1
        return min(4*5**r*T**(2*k),5*(2*T)**(2*k))/factorial(k)**2
    r=first(lambda r: exterior2(r)*1024**2<=1,0,100)
    d=first(lambda k: (1024*(T*w)**k)**2<=factorial(k),1,1100)
    K=ceil(8*T)
    print('rank one, ratios squared (r-1,r)',r,*[float(1024**2*exterior2(i)) for i in (r-1,r)],
          'degree cutoff',d,'ring and site denominators',*[1024**2*(5*K)**2*j for j in (2*L,(2*L+1)**2-1)])
def shell(r):
    return {(x,y) for x in range(-r,r+1) for y in {r-abs(x),abs(x)-r}}
for r in range(49):
    inc={u:[v for v in ((u[0]+1,u[1]),(u[0]-1,u[1]),(u[0],u[1]+1),(u[0],u[1]-1)) if sum(map(abs,v))==r+1] for u in shell(r)}
    counts=Counter(v for L in inc.values() for v in L)
    assert sum(counts.values())==8*r+4
    assert max(sum(counts[v] for v in L) for L in inc.values())==(5 if r else 4)
print('shell incidence counts and Gram row maxima verified r=0,...,48')
print('beta(1/2), r=0,...,7')
for r in range(8):
    k=r+1
    print(r,min(1,F(4*5**r,4**k*factorial(k)**2),F(5,factorial(k)**2)))
# Hamiltonian powers in monic probabilists' Hermites. |0>, |1> have norm 1,
# so their coefficients agree with those in the normalized basis.
o=(0,0)
y=(1,0)
s={(o,()):F(1)}
for j in range(4):
    coefficient=s.get((o,(y,)),F(0))
    print('H power',j,'target coefficient',coefficient)
    assert coefficient==(w if j==3 else 0)
    out=defaultdict(F)
    for (p,l),amp in s.items():
        for h in ((1,0),(-1,0),(0,1),(0,-1)):
            out[((p[0]+h[0],p[1]+h[1]),l)]-=amp
        out[(p,tuple(sorted((*l,p))))]+=w*amp
        if p in l:
            ll=list(l)
            ll.remove(p)
            out[(p,tuple(ll))]+=w*l.count(p)*amp
    s=out
print('cubic coefficient / i',w/6)
assert 2*F(9,4096)+F(9,4096)**2 < F(5,1000)
assert 2*F(1,512)+F(1,512)**2 < F(4,1000)
print('probability charges', 2*F(9,4096)+F(9,4096)**2, 2*F(1,512)+F(1,512)**2)
