"""Independent integer witness and fixed-parameter checks of table roundings."""
import json
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import factorial, prod
from pathlib import Path

from mpmath import iv

iv.dps = 40
I = iv.mpf
ROOT = Path(__file__).resolve().parent.parent
ORIGIN = (0, 0)
SCALE = 10**14


def neighbors(site):
    x, y = site
    return ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))


def transform(site, swap, sx, sy):
    x, y = site[::-1] if swap else site
    return sx * x, sy * y


def witness():
    trial = defaultdict(int)
    for (i, j, monomial), coefficient in json.loads(
        (ROOT / 'scratch4' / 'return_witness.json').read_text()
    ):
        orbit = defaultdict(int)
        for action in product((False, True), (-1, 1), (-1, 1)):
            a = transform(i, *action)
            b = transform(j, *action)
            m = tuple(sorted((transform(v, *action), n) for v, n in monomial))
            orbit[a, b, m] += 1
            orbit[b, a, m] -= 1
        orbit = {row: multiplicity for row, multiplicity in orbit.items() if multiplicity}
        first = orbit[min(orbit)]
        assert all(abs(n) == abs(first) for n in orbit.values())
        for row, n in orbit.items():
            trial[row] += coefficient * (n // first)

    residual = defaultdict(int, {(ORIGIN, ORIGIN, ()): 1000 * SCALE})
    for (a, b, m), v in trial.items():
        assert trial.get((b, a, m), 0) == -v
        for p in neighbors(a):
            residual[p, b, m] += 1000 * v
        for p in neighbors(b):
            residual[a, p, m] -= 1000 * v
        for p, sign in ((a, -1), (b, 1)):
            n = dict(m).get(p, 0)
            for degree, factor in ((n + 1, 1), (n - 1, n)):
                if factor:
                    terms = {q: k for q, k in m if q != p}
                    if degree:
                        terms[p] = degree
                    residual[a, b, tuple(sorted(terms.items()))] += 2309 * v * sign * factor
    norm = Fraction(
        sum(v*v * prod(factorial(k) for _, k in m) for (_, _, m), v in residual.items()),
        (1000 * SCALE)**2,
    )
    assert Fraction('0.49032735') < norm < Fraction('0.49032736')
    print('Independent rational witness squared norm:', float(norm))


def probability_checks():
    rho0 = 1 / iv.sqrt(2 * iv.pi)

    def rho(x):
        return rho0 * iv.exp(-x*x/2)

    def tail(x):
        return rho(x) / x

    rows = (
        ('21', 4, '1.8', '.78', '2', 10, '1.25', 3, 18, '.0018694', '.94413'),
        ('12', 4, '2.1', '1.02', '2', 10, '1.34', 4, 23, '.0006720', '.96868'),
        ('6', 5, '2.5', '1.26', '2', 10, '1.28', 8, 69, '.00007190', '.98835'),
        ('4', 6, '3', '1.50', '.7', 10, '1.40', 13, 118, '.000006780', '.99867'),
        ('2.309', 8, '4', '2.25', '2', 22, '1.55', 20, 193, '7.27e-8', '.99999750'),
    )
    for sig, inv, edge, k, allowance, ell, vstar, b, cap, ret, esc in rows:
        h, s, e = 1/I(sig), 1-1/I(inv), I(edge)
        q = 4*h**s/I(k)
        r = (2-q+2*iv.sqrt(1-q))/q
        x = s/2
        gamma = x**x * (1-x)**(1-x)

        def mass(K):
            return rho(e)*e/(1+e*e)*(1-tail(e))**4-tail(K-4*h)

        def leak(K, radius):
            return 4*(K-e)*rho0*gamma / (iv.sqrt(1-q)*(r-1)*r**radius)

        K = e+4*h+I(allowance)
        tile = 1 if ell <= 10 else (2*((ell+10)//11)+1)**2
        upper = 1-2*(mass(K)-leak(K, ell))/tile
        assert upper < I(esc), (sig, upper, esc)
        K = e+4*h+1
        p = tail(I(vstar))
        mean = ((2*b+1)**2-1)*p
        assert mean < cap
        c = 1-(4*h/(e-I(vstar)))**2
        assert c > 0
        bad = iv.exp(cap-mean)*(mean/cap)**cap
        lower = 2*(c*c*mass(K)-leak(K, b)-2*p*bad)/cap
        assert lower > I(ret), (sig, lower, ret)
        print(sig, 'band escape upper', upper, 'sparse return lower', lower)

    s = I(6)/7
    # Recurrence for Gamma avoids evaluating it near zero.
    c = 2**(-s/2) * 14*iv.gamma(I(15)/14) / iv.sqrt(iv.pi)
    required = 1 - I(8)**s/(I('2.693851')*c)
    print('Required central loss at disorder 8', required)
    assert required > I('.609782')
    u = 2 + 21*iv.sqrt(2/iv.pi)
    rate = 2*iv.ln((u+iv.sqrt(u*u+4))/2)
    assert rate < I('5.86865')
    assert I('5.86865')/iv.ln(I('2.26')) < I('7.20')
    print('Upper inverse rate at 21', rate)


def column_floor_checks():
    # Use the exact Laurent coefficients from the report and evaluate the
    # five fixed time choices against the printed decimal endpoints.
    scope = {}
    source = (ROOT / 'scratch4' / 'column_moments.py').read_text()
    exec(source.split('for num,den in [(21,1)', maxsplit=1)[0], scope)
    iv.dps = 40
    for num, den, time, endpoint in (
        (21, 1, '.24', '6.32e-34'),
        (12, 1, '.42', '1.14e-28'),
        (6, 1, '.81', '1.78e-22'),
        (4, 1, '1.13', '2.97e-19'),
        (2309, 1000, '1.62', '1.10e-15'),
    ):
        co = scope['moments'](num, den)
        z = I(time)
        y = (z/den)**2
        poly = I(0)
        for n in range(14, -1, -2):
            poly = poly*y + I((-1)**(n//2)*co[n]*factorial(11))/factorial(11+n)
        align = poly + 1 - iv.exp(z*z/12)
        assert align > 0
        bound = 2*(align*z**11/factorial(11))**2/(1+I(441)**(I(1)/3))**3
        assert bound > I(endpoint), (num, den, bound, endpoint)
        print(num, den, 'column escape lower', bound)


if __name__ == '__main__':
    witness()
    probability_checks()
    column_floor_checks()
