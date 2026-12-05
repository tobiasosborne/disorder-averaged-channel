"""Check strict interval domains and exact contraction tests for used band rows."""
import json
import sys
from fractions import Fraction as F
from functools import lru_cache
from math import comb
from pathlib import Path

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root / "author"))
from boole14 import I, cv, inverse, moments, rows

for w_text in ("2.309", "4", "6", "8", "10"):
    w = F(w_text)
    h = 1 / w
    mu = moments(w)
    inverses = [inverse([mu[i:i+d+1] for i in range(d+1)]) for d in range(5)]

    @lru_cache(None)
    def mass(i):
        x = F(i,20)**2
        upper = mu[0]
        for d, mat in enumerate(inverses):
            c = [sum(a*x**j for j, a in enumerate(row)) for row in mat]
            if all(sum(comb(j,k)*c[j]*x**(j-k) for j in range(k,d+1)) >= 0
                   for k in range(d+1)):
                upper = min(upper, 1/sum(a*x**j for j,a in enumerate(c)))
        return upper / 2

    eligible = rows[:]
    if w == F("2.309"):
        eligible += [(70,8,"1.925"), (80,8,"2.25")]
    if w >= 4:
        eligible += [(51,6,"1.263"), (60,6,"1.50")]
    if w >= 6:
        eligible += [(42,5,".956"), (50,5,"1.26")]
    tested, positive, first = 0, 0, None
    for i in range(30, 140):
        rates = [(4*cv(h)**(1-1/I(m))/I(k), m, F(k)) for j,m,k in eligible if j <= i]
        q, m, k = min(rates, key=lambda a: float(a[0].b))
        lhs, rhs = 4**m*h**(m-1), k**m
        assert lhs != rhs
        assert (lhs < rhs and q.b < 1) or (lhs > rhs and q.a > 1)
        if lhs > rhs:
            continue
        if first is None:
            first = F(i,20)
        for n in (2,5,10,20):
            if i+n > 140:
                continue
            for ai in range(1,21):
                a = F(ai,50)
                offs = [F(i,10)+a-4*h*h/F(j,20) for j in range(2,min(22,i),2)]
                assert all(cv(x).a > 0 or cv(x).b < 0 for x in offs)
                choices = [cv(mass(i-j))/(cv(F(i,10))+cv(a)-4*cv(h)**2/cv(F(j,20)))
                           for j,x in zip(range(2,min(22,i),2),offs) if x>0]
                G = cv(F(n,20))-cv(mass(i))/cv(a)-min(choices)
                assert G.a > 0 or G.b < 0
                tested += 1
                positive += int(G.a > 0)

    witness = json.loads((root / "author" / "matrix_witness.json").read_text())[w_text]
    for i,n,(m,k,ai,g,bi,r,ti,zi) in witness:
        assert 0<g<i and 0<bi<i and F(k)**m > 4**m*h**(m-1)
        s = 1 - 1/I(m)
        q = 4*cv(h)**s/I(k)
        assert q.b < 1
        e,delta,a = cv(F(i,20)), cv(F(n,20)), cv(F(ai,50))
        denom = 2*e+a-4*cv(h)**2/cv(F(g,20))
        assert denom.a > 0
        G = delta-cv(mass(i))/a-cv(mass(i-g))/denom
        assert G.a > 0
    print(w_text, "first contracting mesh edge", first, "strict scalar tests",
          tested, positive, "matrix rows", len(witness), flush=True)
