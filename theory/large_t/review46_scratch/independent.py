"""Exact arithmetic checks, except the displayed real logarithms of integer counts."""
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, log2

def signed_count(nsites, m):
    # Deconvolution by the coordinatewise common part of two weak compositions.
    n = nsites - 1
    return sum((-1)**i * comb(n, i) * comb(m-i+n, n)**2
               for i in range(min(m, n)+1))

for nsites in range(1, 6):
    for m in range(5):
        vectors = product(range(-m, m+1), repeat=nsites)
        assert signed_count(nsites, m) == sum(
            sum(v) == 0 and sum(map(abs, v)) <= 2*m for v in vectors)

for t in (6, 64, 1000):
    m = round(F(2309, 1000)*t)
    c = signed_count(317, m)
    print(t, m, 'signed log2', '%.9f' % log2(c), 'bits', (c-1).bit_length(),
          'including joint ordered position labels', (317**2*c-1).bit_length(),
          'single log2', '%.9f' % log2(comb(316+m, m)))

loss = 2*F(2309,1000)**2*F(1,4)**6/9
print('Plaquette loss <=', loss)
assert loss < F(29,100000)

def exp_bounds(x, degree=24):
    assert 0 < x < degree+2
    term = total = F(1)
    for k in range(1, degree+1):
        term *= x/k
        total += term
    tail = (term*x/(degree+1))/(1-x/(degree+2))
    return total, total + tail

for T, L, a, V in [
    (7,28,F(3,4),F(21,5)),
    (70,167,F(43,100),F(5)),
    (700,1456,F(11,50),F(29,5)),
]:
    # exp(a) - 1/exp(a) encloses 2 sinh(a), exp(x/16)^16 bounds exp(x).
    low, high = exp_bounds(a)
    d0, d1 = low-1/low, high-1/high
    xlo = a*L-T*d1
    elo = exp_bounds(xlo/16)[0]**16
    err = 16/(d0*elo)
    upper_micro = ceil(err*10**6)
    assert err < F(1,400)
    n = (2*L+1)**2
    assert exp_bounds(V**2/16)[0]**8 > 2*n
    m = ceil(8*F(2309,1000)*T**2*V*400)
    assert 8*F(2309,1000)*T**2*V/m <= F(1,400)
    print('T L patch error upper (millionths) m', T, L, upper_micro, m)
