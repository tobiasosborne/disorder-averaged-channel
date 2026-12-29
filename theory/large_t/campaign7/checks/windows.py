"""Rational comparisons for notes/windows.md. No sampling or spectral assumptions."""
from fractions import Fraction as F
from math import factorial


def location():
    w, b0 = F(1, 20000), 1200000
    coefficient = 2 * (b0 + 4)
    assert w / (2 + w) == F(1, 40001)
    assert 24 * coefficient < 7600**2
    assert 100 * 7600 * 40001**2 < sum(F(35**j, factorial(j)) for j in range(81))
    assert 4 * 35 / w == 2800000
    upper = F("1.73206")
    assert upper**2 > 3
    inner_distance = (3 - upper) / 2 - F(".032")
    assert inner_distance > F(".6019") > F(".5079")
    assert F("3.24") - (1 + upper) > F(".5079")
    for distance, mass in [(".5079", ".28"), (".6019", ".296")]:
        assert (1 - 1 / (25 * F(distance)**2)) / 3 > F(mass)
    b, n = 1024, 10**6
    assert w * (3 * n - 1) > 149
    assert 8 * b * n * (8 * n + 1)**2 * b0 * 10**7 < 2**149
    assert F(3, n) < 3 * w
    assert F(4 * 25 + 1, 25) < 25


def lengths():
    assert (F(1, 2) + F(17, 128))**2 < 1
    assert 2 * 129**5 < 3 * 128**5
    assert 1024 == 2**10
    for ell in (128, 129, 256):
        n = 2**46 * ell**5 * 2**ell
        assert n > 10**6
        assert 2**ell * ell**5 == n // 2**46
    # Finite step tails. Check the layer integral exactly, including an
    # atom with no finite first pass, for several integer powers.
    distribution = {2: F(4, 9), 4: F(1, 3), 9: F(1, 9), None: F(1, 9)}
    assert sum(distribution.values()) == 1
    for q in (1, 2, 5):
        for z in (1, 2, 3, 4, 8, 10):
            integral = sum(a * (1 if u is None else min(1, F(u, z)**q))
                           for u, a in distribution.items())
            cuts = [0] + sorted(u for u in distribution if u and u < z) + [z]
            result = 0
            for lo, hi in zip(cuts, cuts[1:]):
                length = sum(a for u, a in distribution.items() if u is None or u > lo)
                result += length * F(hi**q - lo**q, z**q)
            assert result == integral


if __name__ == "__main__":
    location()
    lengths()
    print("Three-window onsets, mass, pass thresholds and first-passage integral passed.")
