"""Referee checks for REPORT35. Exact rational and symbolic arithmetic."""
from fractions import Fraction as F
from sympy import Matrix, Rational, eye, expand, prod, symbols


def exp_bracket(x, terms=100):
    """Enclose exp(x) for nonnegative rational x via its positive series."""
    term = total = F(1)
    for k in range(1, terms + 1):
        term *= x / k
        total += term
    first_omitted = term * x / (terms + 1)
    return total, total + first_omitted / (1 - x / (terms + 2))


def inequalities():
    x = 10**7
    small = 9_500_000
    hi = F(81, 5)
    assert exp_bracket(F(16))[1] < small < x < exp_bracket(hi)[0]
    assert 4 * (x // 40 + 1) <= F(x, 4)
    assert 12 * hi + 19 < F(x, 1000)
    assert 2 * hi + 19 < (16 - F(24, 25)) * x
    assert 19 * F(1, 40) == F(19, 40)
    assert F(12, 25) - F(19, 40) == F(1, 200)
    assert 18 * F(x, 40) + 29 < F(54, 100) * x
    assert 160**8 < x**3
    assert 1152 * 2 < x**23
    assert 32**2 * (x // 40 + 1) < F(x, 2)**2
    assert 1600 * x * x < x**3
    assert F(11, 2) * 40 + 12 == 232
    assert F(10000) * hi / x < F(13, 100)**2
    assert F(10000, 41 * 32) > F(15, 2)
    assert (1 - 2*hi/x)**2 * (1 - F(3, x))**2 / (1 + 2*hi/x)**2 > F(95, 100)
    assert F(95, 100) * F(3, 4) / 8 > F(1, 16)
    assert 25**40 < x**31
    assert (1 + F(4, 5) * F(8, 7))**3 < 8
    assert 2 * (1 + F(8, 7) * F(8, 5)) < 6
    assert 1 + 3 + 6 + 144 * 6 < 900
    assert 900 * 8 < 100**2
    assert 32 < 6**2
    assert 2 * 4**(2*3-1) == 2048
    assert small > 35100 * hi**2
    assert 9 * hi + F(small, 80) < small - F(small, 30)
    assert F(small**2, 200) - F(small**2, 16) + 6*hi + F(small, 80) < -F(small, 30)
    assert -F(small, 16) + 6*hi + F(small, 80) < -F(small, 30)
    assert (F(175, 4) - 6 - 25) * 16 > 2
    assert F(small, 30) > 25 * hi + 3
    assert 20 * (F(small, 40) + 2) / small < F(3, 5)
    assert 5*hi/small + F(8, small**2) < F(143, 1000) - F(1, 8)
    assert 14**2 > 4 * F(11, 4)**2 * F(44, 7)
    assert exp_bracket(F(1, 20))[0] > F(22, 21)


def adjacent(x, y):
    return sum(abs(a-b) for a, b in zip(x, y)) == 1


def matrix(sites, diagonals):
    return Matrix([
        [diagonals[x] if x == y else -int(adjacent(x, y)) for y in sites]
        for x in sites
    ])


def seam(n):
    # Work in units of h after subtracting E. The four seam diagonals are
    # independent symbols. The two removed diagonals disappear in each check.
    height = 2
    sites = [(x, y) for x in range(2*n) for y in range(height)]
    seam_sites = [(x, y) for x in (n-1, n) for y in range(height)]
    exterior = [x for x in sites if x not in seam_sites]
    diagonal = {x: (n-1 if x[0] < n-1 else 1-n) for x in exterior}
    diagonal.update(zip(seam_sites, symbols("a b c d")))
    for row in range(height):
        ports = [(n-1, row), (n, row)]
        deletion = [x for x in sites if x not in ports]
        operator = matrix(deletion, diagonal)
        original_det = expand(operator.det(method="domain-ge"))
        assert original_det != 0 and not original_det.free_symbols
        left, right = [
            Matrix([int(adjacent(x, port)) for x in deletion]) for port in ports
        ]
        # For the rank-one update the determinant ratio is exactly g/h.
        assert expand((operator + right*left.T).det(method="domain-ge")) == 0
        # The determinant is the product of the bordering determinants.
        detached_dets = []
        for port, cols, far in [
            (ports[0], range(n), (0, row)),
            (ports[1], range(n, 2*n), (2*n-1, row)),
        ]:
            side = [x for x in deletion if x[0] in cols]
            survivor = next(x for x in seam_sites if x in side)
            local_matrix = matrix(side, diagonal)
            detached_dets.append(local_matrix.det(method="domain-ge"))
            response = local_matrix.inv() * Matrix([int(adjacent(x, port)) for x in side])
            derivative = response[side.index(far)].diff(diagonal[survivor])
            assert derivative in (-1, 1)
        assert original_det == prod(detached_dets)


def congruence():
    v = symbols("v:4")
    h = Rational(1, 7)
    before = Matrix([
        [v[i] if i == j else
         -h if abs(i-j) == 1 else h**(abs(i-j) + 2)
         for j in range(4)]
        for i in range(4)
    ])
    after = before
    congruence_matrix = eye(4)
    for i in range(2):
        shear = eye(4)
        for j in range(i+2, 4):
            shear[i+1, j] = -after[i, j] / after[i, i+1]
        congruence_matrix = congruence_matrix * shear
        after = (shear.T * after * shear).applyfunc(lambda a: a.cancel())
    scales = [1]
    for i in range(1, 4):
        scales.append((-h / (after[i-1, i] * scales[-1])).cancel())
    delta = Matrix.diag(*scales)
    chain = (delta * after * delta).applyfunc(lambda a: a.cancel())
    endpoint = congruence_matrix * delta
    for i in range(4):
        assert (chain[i, i].diff(v[i]) - scales[i]**2).cancel() == 0
        if i < 3:
            assert not chain[i, i].has(*v[i+1:])
        for j in range(i+1, 4):
            assert chain[i, j] == (-h if j == i+1 else 0)
    substitution = dict(zip(v, (2, 3, 4, 5)))
    inverse = chain.subs(substitution).inv()
    physical = before.subs(substitution).inv()
    assert physical == endpoint.subs(substitution)*inverse*endpoint.subs(substitution).T
    assert physical[0, 3] == scales[-1].subs(substitution)*inverse[0, 3]


if __name__ == "__main__":
    inequalities()
    for n in (2, 3):
        seam(n)
    congruence()
    print("Rational endpoint margins, symbolic cancellation for both rows and both lengths,")
    print("detached slopes, and the triangular congruence and endpoint factor passed.")
