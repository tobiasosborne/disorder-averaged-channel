"""Fraction-only endpoint and site-count checks using the record, not REPORT43 code."""
from fractions import Fraction as Q
from math import ceil, factorial
from pathlib import Path
import re

root = Path(__file__).resolve().parents[3]
nodes = root / "nodes"
early = (nodes / "z-finite-time.tex").read_text()
early = early.split(r"\textbf{(b) Upper endpoints.}")[1].split(r"\textbf{(c)")[0]
rows = [
    (Q(t), Q(mantissa) * Q(10) ** int(power or 0))
    for t, mantissa, power in re.findall(
        r"^\$(1|2|3)\$ *& *\$([.\d]+)(?:\\cdot10\^\{(-\d+)\})?\$", early, re.M
    )
]
late = (nodes / "ft-enclosure.tex").read_text().split(r"\textbf{(a) Upper endpoints.}")[1]
late = late[late.index(r"\begin{tabular}"):].split(r"\end{center}")[0]
rows += [(Q(t), Q(y)) for t, y in re.findall(r"^\$([.\d]+)\$ *& *\$([.\d]+)\$", late, re.M)]
ceiling = Q(re.search(r"all times\s*&\s*\$([.\d]+)\$", early)[1])
assert len(rows) == 17 and rows == sorted(rows), rows
assert all(earlier[1] < later[1] for earlier, later in zip(rows, rows[1:]))
assert rows[-1][1] < ceiling

def minus_exp_bounds(y):
    """Alternating Taylor bracket at y/32, then the 32nd power."""
    x = y / 32
    assert 0 <= x < 1
    lower = sum((-x) ** j / factorial(j) for j in range(24))
    upper = lower + x**24 / factorial(24)
    return lower**32, upper**32

def interval(rate, data, final):
    lower = upper = data[0][1]
    successors = [u for _, u in data[1:]] + [final]
    for (time, value), successor in zip(data, successors):
        left, right = minus_exp_bounds(rate * time)
        lower += (successor - value) * left
        upper += (successor - value) * right
    return lower, upper

for rate in (Q(1), Q("0.1"), Q("0.01"), Q("0.001"),
             Q(2), Q("0.2"), Q("0.02"), Q("0.002")):
    low, high = interval(rate, rows, ceiling)
    thou = ceil(high * 10**9)
    assert ceil(low * 10**9) == thou
    print(f"clock rate/J {rate!s:>6}; height/J {rate/2!s:>6}; upper 0.{thou:09d}; "
          f"exact bracket at scale 10^15 [{(low*10**15).__floor__()}, {ceil(high*10**15)}]")
    # Display by integer arithmetic as well as prove by exact arithmetic.
    assert 0 <= thou < 10**9
low, high = interval(Q(1), [rows[3]], Q(1))
assert high < Q(".018")
print("Cheaper bound < 0.018 at rate J, using only tJ=4.25 and 1")

def atan_bracket(inv):
    x = Q(1, inv)
    low = sum((-1)**j * x**(2*j+1) / (2*j+1) for j in range(18))
    return low, low + x**37 / 37

pi = (16*atan_bracket(5)[0]-4*atan_bracket(239)[1],
      16*atan_bracket(5)[1]-4*atan_bracket(239)[0])

def positive_exp_bounds(x):
    term = value = Q(1)
    for k in range(1, 100):
        term *= x/k
        value += term
    next_term = term*x/100
    assert x < 100
    return value, value + next_term/(1-x/101)

def sqrt_log_bracket(target):
    lo, hi = 0, 10**7
    while hi - lo > 1:
        mid = (lo + hi) // 2
        x = Q(mid, 10**6)
        left, right = positive_exp_bounds(x*x/2)
        if right < target:
            lo = mid
        elif left > target:
            hi = mid
        else:
            raise ArithmeticError("Increase exp precision")
    return Q(lo, 10**6), Q(hi, 10**6)

e = positive_exp_bounds(Q(1))
assert positive_exp_bounds(Q("7.600902"))[1] < 2000 < positive_exp_bounds(Q("7.600903"))[0]
for time in (7, 70, 700, 7000):
    radius = 3*time + 10
    size = (2*radius+1)**2
    v, w = sqrt_log_bracket(16000*size)
    frequency = Q("2.309")*time
    low = ceil(v*(frequency+v)/(2*pi[1]))
    high = ceil(w*(frequency+w)/(2*pi[0]))
    assert low == high
    low_h = ceil(e[0]*frequency**2+2*Q("7.600902"))
    high_h = ceil(e[1]*frequency**2+2*Q("7.600903"))
    assert low_h == high_h
    print(f"JT={time}, L={radius}, N={size}, V bracket numerators "
          f"[{v*10**6}, {w*10**6}]/10^6, grid {2*high+1}, Hermite {high_h}")
