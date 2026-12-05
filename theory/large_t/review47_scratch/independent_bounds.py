"""Independent exact evaluation of Gauss/Radau extremal values by determinants."""
from fractions import Fraction as Q
from math import floor, ceil, factorial
from pathlib import Path
import json

root = Path(__file__).parent
integers = [1] + [int(line.split()[2]) for line in (root/'independent_return.log').read_text().splitlines()]
assert len(integers) == 15
moments = [Q(c, 1000**(2*k)) for k, c in enumerate(integers)]
assert moments[:3] == [1, 8, 168+16*Q(2309, 1000)**2]


def determinant(rows):
    a = [r[:] for r in rows]
    det = Q(1)
    for i, row in enumerate(a):
        pivot = row[i]
        # All matrices evaluated here are nonsingular with these pivots.
        assert pivot
        det *= pivot
        for other in a[i+1:]:
            mult = other[i] / pivot
            for j in range(i+1, len(a)):
                other[j] -= mult * row[j]
    return det


def d(n, offset, s):
    G = [[s*moments[offset+i+j] + moments[offset+i+j+1]
          for j in range(n)] for i in range(n)]
    b = moments[offset:offset+n]
    # Put the Schur-complement row/column last to avoid a zero first pivot.
    border = [row+[value] for row, value in zip(G, b)] + [b+[Q(0)]]
    return -determinant(border) / determinant(G)


author = json.loads((root/'replay/certificate.json').read_text())[-1]
comparison = []
for k, rate in enumerate((Q(1), Q(3,10), Q(1,10))):
    s = rate**2
    low, high = s*d(7, 0, s), 1-d(7, 1, s)
    assert (low, high) == tuple(map(Q, author[1+2*k:3+2*k]))
    endpoints = floor(10**6*low), ceil(10**6*high)
    comparison.append(endpoints)
    print(rate, endpoints)
assert comparison == [(331734, 496239), (50619, 440237), (5999, 434563)]
a = Q(2323478, 10**9)
assert Q(162121, 10**6)**10 < a**3 < Q(162122, 10**6)**10

coefficients = list(map(Q, (root/'replay/escape30.log').read_text().splitlines()[:5]))
assert coefficients[0] == Q(4, factorial(11)**2)
assert coefficients[1]/coefficients[0] == -Q(23,144)-Q(11,156)*Q(2309,1000)**2
time_stieltjes = [(-1)**i * c/coefficients[0] for i, c in enumerate(coefficients)]
time_laplace = [factorial(i)*v for i, v in enumerate(time_stieltjes)]
abel_stieltjes = [Q(factorial(22+2*i), factorial(22))*v for i, v in enumerate(time_stieltjes)]
poly = [Q(6,29), -Q(19,20), Q(1)]
square = sum(p*q*time_laplace[i+j] for i,p in enumerate(poly) for j,q in enumerate(poly))
assert square < -Q(179,10**6)
assert time_stieltjes[2]-time_stieltjes[1]**2 < -Q(136,1000)
variance = abel_stieltjes[2] - abel_stieltjes[1]**2
assert variance == -Q(177405113808353917979,5323500000000000)
print("Laplace quadratic form, time Stieltjes variance, Abel Stieltjes variance")
print(square, time_stieltjes[2]-time_stieltjes[1]**2, variance)
