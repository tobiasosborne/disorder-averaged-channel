"""Small rational checks of constants in the deterministic clipping estimate. No samples."""
from fractions import Fraction as F
from math import factorial, comb

def exp_lower(a, n):
    return sum(a**j / factorial(j) for j in range(n + 1))

k, w, u = F(".13"), F(".001"), F("2.74")
p = u**3 - 6*u
C = 1 + k*k/2 + k**4/24 + 2*k**6/720
assert F("3.27") - F(".5") - F("2.7321") * C > F(".0145")
assert 1 / (1 - 16/p**2) < exp_lower(F("2.9"), 10)
assert 4 * (u**2 - 2) / p * (1 + F("2.9")/3) < F("10.5")
x = k - w*3/2
h = 1 + 2/(x + x*x/2 + x**3/6)
assert F("10.5") / (4*F(".0125")) * h**4 < 235**3
P = [100, 93, 89, 85, 80, 76, 71, 66, 61, 55, 50, 45, 39, 34, 29, 25, 21, 17]

def beta(j):
    total = F(17, 100)
    for i in range(4, 21):
        v = F(".5") - F(i, 40)
        t = 15 * F(".045") * v / (v + j * F(".045"))
        total += F(P[i-4] - P[i-3], 100) / exp_lower(t, 5)
    return total

bs = [beta(i) for i in range(1, 5)]
assert sum(comb(3, j) * F(".17")**j * F(".83")**(3-j) * bs[j]**4 for j in range(4)) < F(".245")
assert 235 * F(".0149") * F("1.134") * F(".245") < F(".98")
a, c, f = F(2, 5), F(1, 8), F(1, 26)
N = 1 + 4*a*a + 8*c*c + 4*f*f
D = 1 + 4*a**4 + 8*c**4 + 4*f**4
t2 = ((F("3.27")*N - 8*a - 16*a*c - 8*c*f)*5)**2 / D
assert F("8.3")**2 < t2 < F("8.36")**2
assert F(".342")**3 > F(".2")**2
assert F(".737")**3 > F(".4")
assert F(".295")**3 > F(".4")**4
assert F(".044") * exp_lower(F("3.125"), 15) > 1
assert F(".342") * F(".399") * F(".044") * F(".737") * (
    F("2.56") + F(2, 3) * F("4.60") / F("6.25") + F(".295")
) < F(".0149")
assert exp_lower(F(1,8), 4) + 2 * F(1,8)**5 / factorial(5) < F("1.134")
assert F("8.3")**2 / F("1.43") > 48
assert 2*a*a + D-1 < F(".43")
t = F("8.36")
assert 2 * F(".398") * exp_lower(F("37.5") - t*t/2, 6) * t / (1 + t*t) > F("1.10")
assert 224 < F(".01") * F("2.7")**10 * F("1.5")
for j, bound, mass in [(F(2,3), F("2.56"), 1), (F(5,3), F("3.32"), F(5,3))]:
    assert 3**9 * 2**6 * (j/F("2.718"))**int(6*j) * mass**3 < bound**9
print("MASS rational comparisons passed")
