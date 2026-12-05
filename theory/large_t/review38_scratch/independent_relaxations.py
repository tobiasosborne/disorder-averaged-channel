"""Recompute the countertrajectory and tagged barrier from frozen witnesses."""
from collections import defaultdict
from fractions import Fraction as Q
import gzip
import itertools
import json
from math import ceil, factorial, floor
import sys
from pathlib import Path
from independent_rows import HERE, OLD, AUTHOR, LINES, J, prefix


def counterexample(lo,E,W):
    slope = min(a for a,b in LINES)
    for start, x0, lengths in (
        (2,['.15','.11','.060','.025','.007'],[Q(33,8)]),
        (0,['.10','.25','.20','.111','.063','.026','.007','.001'],[Q(33,8),Q(29,8)]),
    ):
        x = tuple(map(Q,x0))
        for j,v in enumerate(x,start):
            assert lo[j]>v and any((lo[j]-v)**2*p[j]>=e*e for p,e in zip(W,E))
        m = sum(a*a for a in x)
        M = sum(j*j*a*a for j,a in enumerate(x,start))
        if start:
            assert 44*m<=Q(15,4)*slope
        else:
            assert 4*m<=slope and 16*m*M<=(Q(15,4)*slope)**2

        # Act on the last coordinate covector with the transpose chain.
        # The resulting coefficient vectors are integers independent of r.
        covector = [0]*(12-start)
        covector[-1] = 1
        series = []
        for n in range(63):
            series.append(sum(a*b for a,b in zip(x,covector))/factorial(n))
            covector = [right-left for left,right in zip([0]+covector[:-1],covector[1:]+[0])]
        for r in lengths:
            value = Q(0)
            for coeff in reversed(series):
                value = coeff + r*value
            lower = value-(2*r)**63/factorial(63)
            assert lower>0
            print('tail floor',start,r,floor(10**9*lower**2))
    print('minimum slope',slope)


def tagged_graph(path, lo, hi):
    exact_masses = defaultdict(int)
    for line in path.read_text().splitlines():
        if line.startswith('M '):
            _,tag,j,mass = line.split()
            tag,j,mass = int(tag),int(j),int(mass)
            occ = tuple(int(bool(tag & (3 << (2*i)))) for i in range(3))
            assert j in J and mass>=0
            exact_masses[occ,j] += mass
    assert exact_masses
    for j in J:
        total = Q(sum(m for (r,k),m in exact_masses.items() if k==j),2**96)
        assert lo[j]**2 <= total <= hi[j]**2
    return exact_masses


def tag_endpoint(stop,lo,hi,q,E,C,W,graph):
    with gzip.open(AUTHOR/'lift_111_18_6.json.gz','rt') as f:
        t,spec,count,degree,rates,raw,c,mu,X = json.load(f)
    T = Q(t)
    assert (T,spec,count,degree)==(6,[1,1,1],18,3)
    masses = tagged_graph(graph,lo,hi)
    tags = list(itertools.product(range(2),repeat=3))
    assert len(raw)==len(tags) and len(rates)==count+1 and min(rates)>=0
    table = dict(zip(tags,raw))
    duration = T-stop
    h = duration/count
    a,b = duration.as_integer_ratio()
    S = 10**11
    for r,V in table.items():
        assert len(V)==count*degree+1 and all(len(row)==12 for row in V)
        assert V[0] == [S*(j==11)-rates[0]*j*j for j in J]
        for j in range(3):
            other = tuple((1-x if i==j else x) for i,x in enumerate(r))
            assert all(A[j]==B[j] for A,B in zip(V,table[other]))
    correction = 0
    for k in range(count):
        matrices = []
        for V in raw:
            cell = V[degree*k:degree*(k+1)+1]
            for i,v in enumerate(cell):
                diag = [count*b*((degree-i)*(cell[i+1][j]-v[j]) if i<degree else 0)
                        +count*b*(i*(v[j]-cell[i-1][j]) if i else 0)
                        +a*rates[k+1]*j*j for j in J]
                off = [(a*(v[j+1]-v[j]))**2*(1+(j==0)) for j in range(11)]
                matrices.append((diag,off))

        def positive(s):
            for d,e2 in matrices:
                pivot = Q(d[0]+s)
                if pivot<=0:
                    return False
                for d0,e in zip(d[1:],e2):
                    pivot = d0+s-e/pivot
                    if pivot<=0:
                        return False
            return True

        lb,ub = 0,1
        while not positive(ub):
            ub *= 2
        while ub-lb>1:
            test = (lb+ub)//2
            if positive(test):
                ub = test
            else:
                lb = test
        correction += ub

    def cap(m):
        return min(s*m+i for s,i in LINES)

    charge = Q(rates[0],S)*cap(T*T)
    for k,r in enumerate(rates[1:]):
        p,v = T-k*h,T-(k+1)*h
        charge += Q(r,S)*h*cap((p*p+p*v+v*v)/3)
    c,mu = Q(c,10**14),Q(mu,10**12)
    x = [Q(t,10**15) for t in X]
    assert mu>=0 and min(x)>=0 and len(x)==len(E)
    G = {(r,j): Q(table[r][-1][j],S)+Q(correction,count*b*S)-c for r in tags for j in J}
    norm_charge = [sum(t*p[j]/e**2 for t,p,e in zip(x,W,E) if t) for j in J]
    reserve = max(0,*(Q(1,10**11)+g-norm_charge[j] for (_,j),g in G.items()))
    val = charge+c+sum(x)+reserve*E[0]**2+2*mu*C
    pure = charge
    for key,g in G.items():
        _,j = key
        p = Q(masses[key],2**96)
        val += p*(g+(g-mu*q[j])**2/(norm_charge[j]+reserve-g))
        pure += p*(g+c)
    bound = ceil(max(2*val,Q('.00002956604256144'))*10**9)
    assert (bound,ceil(2*pure*10**9))==(213645017,197090550)
    print('tagged barrier',bound,'trial plus charge',ceil(2*pure*10**9))


if __name__ == '__main__':
    stop,lo,hi,q,E,C,W = prefix('base',OLD/'refined.out')
    counterexample(lo,E,W)
    ged = Path(sys.argv[1]) if len(sys.argv)>1 else AUTHOR/'groups.out'
    tag_endpoint(stop,lo,hi,q,E,C,W,ged)
