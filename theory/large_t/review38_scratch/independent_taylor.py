"""Compute degrees 22–30 with ordinary monomials and Gaussian moments."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 30
ORIGIN = (0, 0)
DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))
gaussian = {2*k: factorial(2*k) // (2**k * factorial(k)) for k in range(5)}


@lru_cache(maxsize=25000)
def mark_info(marks):
    return tuple(site for site, k in Counter(marks).items() if k % 2)


def retain(position, marks, actions):
    # Odd sites in a partial monomial must each occur again. The two
    # remaining legs form a route from position to the right half-plane
    # and then to the launch, visiting all these odd sites.
    odd = mark_info(marks)
    x, y = position
    if actions + 11 + abs(x-11) + abs(y) + len(odd) > N:
        return False
    xs = [x, 0, 11] + [p[0] for p in odd]
    ys = [y, 0] + [p[1] for p in odd]
    return (actions + len(odd) + 2*(max(xs)-min(xs) + max(ys)-min(ys))
            - abs(x) - abs(y) <= N)


def gaussian_dot(first, second):
    total = 0
    for marks, a in first:
        for more, b in second:
            weight = 1
            for k in Counter(marks + more).values():
                weight *= gaussian[k]
            total += a*b*weight
    return total


def coefficients():
    vectors = []
    level = {(ORIGIN, ()): 1}
    totals = defaultdict(int)
    for n in range(N-10):
        exterior = defaultdict(list)
        for (p, marks), c in level.items():
            if p[0] >= 11:
                exterior[p, mark_info(marks)].append((marks, c))
        vectors.append(exterior)
        for m in range(11, n+1):
            if (n+m) % 2 or n+m > N:
                continue
            other = vectors[m]
            dot = sum(gaussian_dot(block, other[key])
                      for key, block in exterior.items() if key in other)
            sign = (-1)**((n-m)//2)
            totals[n+m] += (1 if n == m else 2) * sign * comb(n+m, n) * dot
        if n == N-11:
            break
        following = defaultdict(int)
        for (p, marks), c in level.items():
            x, y = p
            for dx, dy in DIRECTIONS:
                q = x+dx, y+dy
                if retain(q, marks, n+1):
                    following[q, marks] -= 1000*c
            more = tuple(sorted(marks+(p,)))
            if retain(p, more, n+1):
                following[p, more] += 2309*c
        level = following
    return [Q(4*totals[j], factorial(j)*1000**j) for j in range(22, N+1, 2)]


def determinants(c):
    normalized = [a/c[0] for a in c]
    a, b, d, e, f = [(-1)**k*factorial(k)*x for k,x in enumerate(normalized)]
    det2 = a*d-b*b
    det3 = a*(d*f-e*e)-b*(b*f-d*e)+d*(b*e-d*d)
    p = [Q(6,29), -Q(19,20), 1]
    square = sum(p[i]*p[j]*[a,b,d,e,f][i+j] for i in range(3) for j in range(3))
    stieltjes = normalized[2] - normalized[1]**2
    assert a == 1 and det2 > 0 and det3 < 0 and square < -Q(179,10**6)
    assert stieltjes < -Q(136,1000)
    print('Laplace principal minors:',det2,det3)
    print('Laplace tested square:',square)
    print('Stieltjes determinant:',stieltjes)


if __name__ == '__main__':
    c = coefficients()
    archived = [Q(row.split()[1]) for row in (ROOT/'scratch38/taylor38.out').read_text().splitlines()]
    assert c == archived[:len(c)]
    for j,a in zip(range(22,N+1,2),c):
        print(j,a)
    determinants(c)
    from math import ceil
    for t in (Q('2.539'), Q('2.394'), Q('2.317'), Q('3.734375')):
        print('ft-positivity',t,ceil(c[0]*t**22*10**18),'units of 1e-18')
