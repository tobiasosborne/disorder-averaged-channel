"""Rational checks of the reset examples' cutoff and binary64 error margins."""
import csv
from fractions import Fraction as F
import math
from pathlib import Path
import numpy as np

def dyadic(s):
    return F(float(s))

source = Path(__file__).resolve().parent/'replay'/'reset.csv'
with source.open() as stream:
    rows = list(csv.DictReader(stream))
u = F(1,2**53)
gamma = 498*u/(1-498*u)
# 7.39 is a strict upper bound on e**2, by the Taylor series.
upper_e2 = sum(F(2)**k/math.factorial(k) for k in range(24))
upper_e2 += (F(2)**24/math.factorial(24))/(1-F(2,25))
assert upper_e2 < F('7.39')
assert 2*upper_e2*gamma < F('9e-13')
for row in rows:
    seed,L = int(row['seed']),int(row['L'])
    rng = np.random.default_rng(seed)
    t = dyadic(row['age'])
    assert F(float(rng.exponential()/float(row['rate']))) == t
    U = dyadic(row['uniform'])
    assert F(float(rng.random())) == U
    vs = [2.309*rng.standard_normal(1 if r == 0 else 8*r) for r in range(L+1)]
    maxv = max(F(float(np.max(np.abs(v)))) for v in vs)
    # Strictly bound the original implementation's M and slicing decision.
    M = math.ceil(4 + maxv)
    assert math.ceil(float(4 + maxv)) == M
    steps = math.ceil(M*t/2)
    assert math.ceil(float(M*t/2)) == steps
    assert M*t/steps <= 2
    tail = F(2)**27/math.factorial(27)
    assert steps*(F('9e-13')+tail) < F('0.0000005')
    cut = 6*t**(L+1)/math.factorial(L+1)
    assert cut < F('0.0000005')
    delta = steps*(F('1e-12')+tail)
    prefix_error = F('1e-6')+3*delta+2*(2*L+1)**2*u+F('1e-12')
    margin = min(U-dyadic(row['prefix_before']),dyadic(row['prefix_after'])-U)
    assert margin > prefix_error
    print(seed, L, steps, 'true cut bound below', float(cut), 'prefix error',float(prefix_error),
          'strict comparison margin',float(margin))
