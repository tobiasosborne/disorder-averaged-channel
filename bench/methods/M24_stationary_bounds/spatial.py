"""Finite-distance Chebyshev trial vectors for the stationary spatial-rank bound."""
from math import factorial

from flint import arb, fmpq as Q

from krein import chebyshev


def shell_gram(data, radius, degree):
    """Only keep measured orbits up to radius 6, with their full multiplicities."""
    sites = [(x, y) for x in range(radius+1, 7) for y in range(x+1)]
    weights = {(x, y): (4 if y == 0 or y == x else 8) for x, y in sites}
    native = [[sum(multiplicity*data.raw.get((min(i, j), max(i, j), x, y), 0)
                   for (x, y), multiplicity in weights.items())
               for j in range(degree+1)] for i in range(degree+1)]
    polys = [[c*2**i for i, c in enumerate(chebyshev(n))] for n in range(degree+1)]
    return [[arb(sum(c*d*native[i][j] for i, c in enumerate(pi) for j, d in enumerate(pj)
                     if c and d)) for pj in polys] for pi in polys]


def rank_bound(data, radius):
    degree = data.max_degree
    gram = shell_gram(data, radius, degree)
    values = []
    for z in range(2, 15):
        ar = arb(z)
        end = 50
        first = ar.bessel_j(0)
        bessel = [first] + [2*ar.bessel_j(n) for n in range(1, end+1)]
        coefficients = [(-1)**(n//2)*bessel[n] for n in range(degree+1)]
        norm2 = sum(coefficients[i]*coefficients[j]*gram[i][j]
                    for i in range(degree+1) for j in range(i%2, degree+1, 2))
        tail = (sum(abs(c) for c in bessel[degree+1:])
                + 2*(ar/2)**(end+1)/(factorial(end+1)*(1-ar/(2*(end+2)))))
        finite_floor = (norm2.max(arb(0)).sqrt()-tail).max(arb(0))**2
        constant = (2*radius+2)**2
        values.append((finite_floor/constant, Q(2*z, data.w+8), finite_floor))
    return max(values, key=lambda x: x[0].lower())
