"""Exact square-escape Taylor coefficients, restricted to orders below 44."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from math import factorial, prod, comb
import sys

def coefficients(order, disorder=2309, unit=1000):
    assert 22 <= order < 44 and order % 2 == 0
    values = {((0,0), ()): 1}
    recorded = {}
    totals = [0]*(order+1)
    for n in range(order-10):
        exterior = {k:v for k,v in values.items() if k[0][0]>=11}
        for m, old in list(recorded.items())+[(n,exterior)]:
            if m+n>order or (m-n)%2:
                continue
            terms = exterior if len(exterior)<len(old) else old
            other = old if terms is exterior else exterior
            inner = sum(v*other.get(k,0)*prod(factorial(c) for c in Counter(k[1]).values())
                        for k,v in terms.items() if k in other)
            totals[m+n] += (1 if n==m else 2)*(-1)**((n-m)//2)*comb(n+m,n)*inner
        if n<=order//2:
            recorded[n]=exterior
        if n==order-11:
            break
        new=defaultdict(int)
        def add(x,y,lamp,value):
            if n+1+11+abs(x-11)+abs(y)+len(lamp)<=order:
                new[((x,y),lamp)]+=value
        for ((x,y),lamps),v in values.items():
            for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                add(x+dx,y+dy,lamps,-unit*v)
            if disorder:
                site=(x,y)
                add(x,y,tuple(sorted(lamps+(site,))),disorder*v)
                k=lamps.count(site)
                if k:
                    i=lamps.index(site)
                    add(x,y,lamps[:i]+lamps[i+1:],k*disorder*v)
        values=new
        print(n+1,len(values),file=sys.stderr,flush=True)
    return {i:Q(4*totals[i],factorial(i)*unit**i) for i in range(22,order+1,2)}

if __name__=='__main__':
    order=int(sys.argv[1])
    a=coefficients(order)
    assert a[22]==Q(4,factorial(11)**2)
    for k,v in a.items(): print(k,v)
    clean=coefficients(order,0,1)
    for k,v in clean.items():
        expected=0
        for j in range(11,k//2+1):
            for r in range((k//2)-j+1):
                s=k//2-j-r
                expected+=Q(4*(-1)**(r+s),factorial(j+r)*factorial(r)*factorial(j+s)*factorial(s))
        assert v==expected
