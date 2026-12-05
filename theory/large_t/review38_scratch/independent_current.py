"""Recompute the trace norms with source/destination kernel coordinates."""
import gzip
import json
from collections import Counter, defaultdict
from functools import lru_cache
from math import ceil, factorial, prod
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'scratch38'
STEPS = ((1,0),(-1,0),(0,1),(0,-1))
S = 10**14


@lru_cache(maxsize=160000)
def size(m):
    return prod(factorial(k) for k in Counter(m).values())


def trace_lines(path):
    with gzip.open(path,'rt') as f:
        entries = json.load(f)
    # Represent a coefficient by its endpoints and its polynomial at source
    # zero. Kernel translation moves both endpoints and every mark together.
    column = {(x,y,tuple(map(tuple,m))):c for x,y,m,c in entries}
    assert len(column) == len(entries) and all(c and tuple(sorted(m))==m
                                              for (_,_,m),c in column.items())
    left, right = defaultdict(int), defaultdict(int)
    for (x,y,m),a in column.items():
        for u,v in STEPS:
            # H b at (x+u,y+v; 0); b H uses its old source (u,v).
            left[x+u,y+v,m] -= 1000*a
            right[x+u,y+v,tuple((p+u,q+v) for p,q in m)] -= 1000*a
        for accumulator,site in ((left,(x,y)),(right,(0,0))):
            accumulator[x,y,tuple(sorted((*m,site)))] += 2309*a
            power = m.count(site)
            if power:
                j = m.index(site)
                accumulator[x,y,m[:j]+m[j+1:]] += 2309*a*power
    left[1,0,()] -= 1000*S
    left[-1,0,()] += 1000*S
    norm = sum((v-right.pop((x,y,m),0))**2*size(m) for (x,y,m),v in left.items())
    norm += sum(v*v*size(m) for (_,_,m),v in right.items())
    vector = sum(v*v*size(m) for (_,_,m),v in column.items())
    return len(column),ceil(Q(10**12*norm,(1000*S)**2)),ceil(Q(12*10**12*vector,S**2))


if __name__ == '__main__':
    expected = {p:tuple(map(int,values)) for p,*values in
                (row.split() for row in (HERE/'current.out').read_text().splitlines())}
    for path in sorted(HERE.glob('corrector*.gz')):
        result = trace_lines(path)
        assert result==expected[path.name]
        print(path.name,*result,flush=True)
