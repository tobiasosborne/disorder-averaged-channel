"""Deterministic algebra and constants for REVIEW13."""

from fractions import Fraction

import mpmath as mp
import sympy as sp


def congruence_check():
    h = sp.Rational(1, 17)
    energy = sp.Rational(2, 19)
    sites = [(x, y) for x in range(5) for y in range(3)]
    segment = [(x, 1) for x in range(1, 5)]
    sites = segment + [site for site in sites if site not in segment]
    detunings = sp.symbols("v0:4")
    matrix = sp.diag(*detunings, *[sp.Rational(20+i, 7)-energy for i in range(11)])
    for i, (x, y) in enumerate(sites):
        for j, (a, b) in enumerate(sites[:i]):
            if abs(x-a) + abs(y-b) == 1:
                matrix[i, j] = matrix[j, i] = -h
    sea = matrix[4:, 4:]
    coupling = matrix[:4, 4:]
    path = matrix[:4, :4] - coupling * sea.inv() * coupling.T
    segment_map = sp.eye(4)
    for row in (0, 1):
        shear = sp.eye(4)
        for col in range(row+2, 4):
            shear[row+1, col] = -path[row, col] / path[row, row+1]
        segment_map *= shear
        path = (shear.T * path * shear).applyfunc(sp.cancel)

    scale = [sp.Integer(1)]
    for col in range(1, 4):
        scale.append(sp.cancel(-h/(path[col-1, col]*scale[-1])))
    scaling = sp.diag(*scale)
    segment_map *= scaling
    path = (scaling * path * scaling).applyfunc(sp.cancel)
    assert segment_map[0, :] == sp.eye(4)[0, :]
    assert segment_map[3, :] == scale[-1] * sp.eye(4)[3, :]
    for i in range(4):
        assert sp.cancel(sp.diff(path[i, i], detunings[i]) - scale[i]**2) == 0
        assert not path[i, i].free_symbols.intersection(detunings[i+1:])
        for j in range(i):
            assert path[i, j] == (-h if i-j == 1 else 0)


def threshold_checks():
    x = 10**5
    u = Fraction(x, 1000)
    log_ell = x**1000
    assert log_ell == 10**5000
    assert 100*(22+2*u) <= x
    # 11 exp(-L/64) <= 704/L, and x/1000+1 <= x here.
    assert 704*20*x*x < log_ell
    assert 256*40*150 < 10**7
    assert 256*40*150 < sum(Fraction(15)**n / sp.factorial(n) for n in range(30))


def numerical_constants():
    mp.mp.dps = 45
    correction = mp.exp((mp.log(2)-mp.euler)/200)
    truncated = mp.exp((mp.log(2)-mp.euler-mp.e1(8))/200)
    print("full / truncated lower / factor", *(mp.nstr(value, 16) for value in (
        correction, truncated, correction/truncated)))
    print("plateau prefactor", mp.nstr(mp.sqrt(3*mp.pi/8), 16))
    bridge_cdf = lambda z: sum((1-4*(j*z)**2)*mp.exp(-2*(j*z)**2) for j in range(-20, 21))
    median = mp.findroot(lambda z: bridge_cdf(z)-mp.mpf(".5"), (1.2, 1.3))
    print("half-time coefficient", mp.nstr(2*median/mp.sqrt(3), 16))
    for disorder in ("6", "4", "3", "2.309"):
        h = 1/mp.mpf(disorder)
        ell = mp.log(1/h)
        print(disorder, *(mp.nstr(value, 9) for value in (
            ell, min(1, 1/ell), 8*mp.sqrt(h), 4*h*ell/mp.sqrt(2*mp.pi),
            mp.exp(-(1+h**4)/2), (min(1, ell)/(2*ell))**2)))


if __name__ == "__main__":
    congruence_check()
    threshold_checks()
    print("Exact triangular congruence and threshold checks passed.")
    numerical_constants()
