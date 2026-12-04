"""Combine a completed normalized pivot test with an exact suffix bound.
For larger hopping the two pole distances grow at fixed resonance coordinate.
The signed loss (and its first-moment majorant) therefore still applies.
"""
from pathlib import Path
from time import monotonic
from fractions import Fraction
from mpmath import iv
import sys

start = monotonic()
root = Path(__file__).parent
walk = (root / "walk_long14.out").read_text().splitlines()[-1].split()
assert walk[0:2] == ["K","19"] and walk[4:6] == ["p","132"]
mu_integer = int(walk[walk.index("mu_upper_millionths") + 1])
iv.dps = 40
I = iv.mpf
mu = I(mu_integer) / 10**6
for file in sys.argv[1:] or ["pivot14.out"]:
    pivot = (root / file).read_text().split()
    assert pivot[0] == "parameters"
    sig, li, ui, m, n = map(int, pivot[1:6])
    assert int(pivot[pivot.index("loss_lower")+1]) >= int(pivot[pivot.index("required_upper")+1])
    s = 1 - 1 / I(m)
    cs = 2**(-s/2) * iv.gamma((1-s)/2) / iv.sqrt(iv.pi)
    def rate(w_millionths):
        return mu * cs * (10**6/I(w_millionths))**s * li / 10**6
    w = sig * 1000
    assert rate(w) < 1
    low, high = 1, w
    while low + 1 < high:
        mid = (low + high) // 2
        if rate(mid) < 1:
            high = mid
        else:
            low = mid
    print(file, "mu_millionths", mu_integer, "sigma_millionths", high,
          "q_upper_trillionths", int((rate(high)*10**12).b)+1, flush=True)
# Scale previously certified six-place lower bounds at the original 19-edge walk multiplier.
for line in (root / "obstruction14.out").read_text().splitlines()[:5]:
    row = line.split()
    q = Fraction(int(row[-1])*mu_integer, 2683147)
    directed = int(((1 + iv.sqrt(2))*int(row[-1])/(I(2683147)/10**6)).a)-1
    print(row[0], "obstruction_lower_millionths", q.numerator // q.denominator,
          "any_walk_multiplier_lower_millionths", directed)
print("seconds", round(monotonic()-start,3))
