"""Referee recomputation of the finite sum of REPORT58 3A step 4 (bound on E_tilt exp(-R'/.08)).
Written from the text, not from branch.py.  Rational arithmetic for the budgets; the exponential
is enclosed with mpmath interval arithmetic (outward rounding), so the final number is a rigorous
upper bound given the certified tail list of 3B."""
from fractions import Fraction as Q
from itertools import product
import mpmath as mp
from mpmath import iv
iv.dps=40
tails=[93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8]   # P(|v|>j/8), j=4..23, percent
cutsj=list(range(4,24))
# classes: value j/8 (rounded up), mass; class 'H' high with mass 8%
mass=[Q(100-tails[0],100)]+[Q(tails[i-1]-tails[i],100) for i in range(1,20)]
assert sum(mass)==Q(92,100)
pH=Q(8,100)
b=Q(575,1000); a=Q(149,1000)
u=[b*b-(Q(2,10)*Q(j,8))**2 for j in cutsj]      # budgets of the low classes
assert u[-1]==0 and min(u)>=0
def L(m,x): return a*x/(m*a+x) if x>0 else Q(0)
def expup(x):   # rigorous upper bound of exp(-x/.08), x rational >=0
    return iv.exp(-iv.mpf([str(mp.mpf(x.numerator)/x.denominator*0+0),0])*0 - iv.mpf(x.numerator)/iv.mpf(x.denominator)/iv.mpf('0.08')).b
classes=list(range(20))+['H']
def cm(c): return pH if c=='H' else mass[c]
def cu(c): return Q(0) if c=='H' else u[c]
from functools import lru_cache
@lru_cache(None)
def inner(tests):
    # E over the three outer sites (classes) of ( sum_{c low} mass_c exp(-L_m(U)/.08) )^2
    tot=iv.mpf(0)
    for o in product(classes,repeat=3):
        m=1+sum(1 for c in o if c=='H')
        extra=sum((L(4,cu(c)) for c,t in zip(o,tests) if t and c!='H'),Q(0))
        val=iv.mpf(0)
        for c in range(20):
            val+=iv.mpf(mass[c].numerator)/iv.mpf(mass[c].denominator)*expup(L(m,u[c]+extra))
        w=cm(o[0])*cm(o[1])*cm(o[2])
        tot+=iv.mpf(w.numerator)/iv.mpf(w.denominator)*val*val
    return tot
def f2(l,r):
    tot=iv.mpf(0)
    for z in product((0,1),repeat=5):
        pz=Q(1)
        for zz in z: pz*= pH if zz else 1-pH
        tests=(z[0]+z[1]+z[2]==0, z[1]+z[3]+l==0, z[2]+z[4]+r==0)
        tot+=iv.mpf(pz.numerator)/iv.mpf(pz.denominator)*inner(tests)
    return tot
Dd={}
for l in (0,1):
    for r in (0,1):
        Dd[l,r]=iv.sqrt(f2(l,r))
        print('sqrt E f^2, flags',l,r,'<=',mp.nstr(Dd[l,r].b,12))
total=iv.mpf(0)
for hh in product((0,1),repeat=4):
    term=iv.mpf(1)
    for j in range(4):
        if hh[j]: term*=iv.mpf(8)/100
        else: term*=Dd[hh[j-1],hh[(j+1)%4]]
    total+=term
print('four-direction upper bound',mp.nstr(total.b,15),'  (report: < .02614; branch.py: .0261366057...)')
assert total.b<mp.mpf('0.02614')
