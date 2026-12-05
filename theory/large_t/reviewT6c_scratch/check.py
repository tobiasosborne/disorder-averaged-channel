"""Independent deterministic checks of the T6c formulas. Run with Python 3 and SymPy."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, factorial, prod

import sympy as s


def strip():
    eye = s.eye(2)
    J = s.Rational(2, 3)
    z = s.I
    old = s.Matrix([[2, -J], [-J, 0]])
    row = s.Matrix([[1, -J], [-J, -1]])
    g = (old - z * eye).inv()
    gp = (row - z * eye - J**2 * g).inv()
    full = (old.row_join(-J * eye).col_join((-J * eye).row_join(row))
            - z * s.eye(4)).inv()
    a = g[:, 0]
    A = J * gp
    assert (full[2:, 0] - A * a).applyfunc(s.simplify).is_zero_matrix
    m = a * a.H
    # Positive field F(Y) = I + Y*Y distinguishes evaluation at the two surfaces.
    def field(Y):
        return eye + Y.H * Y
    F = field(gp)
    assert s.simplify(s.trace(F*A*m*A.H) - s.trace(A.H*F*A*m)) == 0
    assert s.simplify(s.trace((F-field(g))*A*m*A.H)) != 0
    assert ((A.H*F.T*A).T - A*F*A.H).applyfunc(s.simplify).is_zero_matrix
    sigma = s.Rational(7, 5)
    D = (row/sigma - z/sigma*eye)/(J/sigma)
    assert ((D-J*g).inv()-A).applyfunc(s.simplify).is_zero_matrix


def polynomial_bounds():
    # Compare exact unweighted monomial Gram matrices to the coefficient
    # estimate in two scaled coordinates. The Gaussian minimum is analytic.
    for r, m in product([s.Rational(1, 3), s.Rational(4, 3)], range(1, 5)):
        indices = [p for p in product(range(m), repeat=2) if sum(p) < m]
        def moment(k):
            return 0 if k % 2 else 2*r**(k+1)/(k+1)
        gram = s.Matrix([[prod(moment(i+j) for i, j in zip(p, q))
                          for q in indices] for p in indices])
        denom = (factorial(m-1) * len(indices) * ((2*m-1)/(2*r))**2
                 * (3*max(1, 1/r))**(2*(m-1)))
        weights = s.diag(*(prod(map(factorial, p)) for p in indices))
        diff = gram - weights / denom
        if m == 1:
            assert diff.is_zero_matrix
        else:
            assert all(diff[:k, :k].det() > 0 for k in range(1, len(indices)+1))


def exp_partial(x, n):
    return sum(x**k / factorial(k) for k in range(n+1))


def budgets():
    for T, L, a, V, micro, steps in [
        (7, 28, Q(3, 4), Q(21, 5), 738, 1520616),
        (70, 167, Q(43, 100), Q(5), 1065, 181025600),
        (700, 1456, Q(11, 50), Q(29, 5), 1943, 20998969600),
    ]:
        d0 = 2*sum(a**k/factorial(k) for k in range(1, 14, 2))
        d1 = d0 + 2*a**15/factorial(15)/(1-a*a/(16*17))
        y = a*L - T*d1
        assert y > 0
        upper = 16/(d0*exp_partial(y, 48))
        assert ceil(10**6*upper) == micro and upper < Q(1, 400)
        N = (2*L+1)**2
        assert exp_partial(V**2/2, 50) > 2*N
        cost = 8*Q(2309, 1000)*T**2*V
        assert ceil(400*cost) == steps and upper + cost/steps < Q(1, 200)
        print(T, micro, steps)


def identities():
    v, D, sigma, beta, u, x = s.symbols("v D sigma beta u x", real=True)
    assert s.expand(-(v+s.I*sigma*D)**2/2 - sigma**2*D**2/2
                    + v**2/2 + s.I*sigma*v*D) == 0
    ratio = s.exp(-sigma**2*((D+u*beta)**2-D**2)/2)
    assert s.diff(ratio, u).subs(u, 0) == -sigma**2*D*beta
    assert s.diff(x*s.exp(x), x).expand() == (s.exp(x)*(1+x)).expand()
    E, b, lam = s.symbols("E b lambda", real=True)
    assert s.cancel(s.I/(b+s.I*(lam-E)) - 1/(lam-E-s.I*b)) == 0


if __name__ == "__main__":
    strip()
    polynomial_bounds()
    budgets()
    identities()
    print("All exact checks passed.")
