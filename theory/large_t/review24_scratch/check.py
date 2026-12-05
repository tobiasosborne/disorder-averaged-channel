"""Independent checks for REVIEW24, with no sampled disorder."""

from itertools import product

import mpmath as mp
import sympy as sp
from sympy import Matrix, Rational as R, eye, zeros


SITES = list(product(range(2), repeat=2))
EDGES = [
    (x, y)
    for x, p in enumerate(SITES)
    for y, q in enumerate(SITES)
    if x < y and sum(abs(i - j) for i, j in zip(p, q)) == 1
]


def check_plateau():
    """Project onto the kernel of the full Liouville matrix, over Q."""
    h = sp.diag(*(2 * x + 4 * y for x, y in SITES))
    for x, y in EDGES:
        h[x, y] = h[y, x] = -1
    liouville = sp.kronecker_product(h, eye(4)) - sp.kronecker_product(eye(4), h)
    basis = Matrix.hstack(*liouville.nullspace())
    zero = basis * (basis.T * basis).inv() * basis.T
    sites = [5 * x for x in range(4)]
    pi = zero.extract(sites, sites)
    inverse = pi.inv() - eye(4)
    assert pi * sp.ones(4, 1) == sp.ones(4, 1)
    assert inverse[0, 3] == R(1, 16)

    z = sp.Symbol("z", positive=True)
    # A finite clean torus at momentum (pi/2, 0) has only gaps of modulus 2.
    energies = [-2, 0, 2, 0]
    squared_gaps = [(energies[i] - energies[i - 1]) ** 2 for i in range(4)]
    assert squared_gaps == [4] * 4
    t_symbol = sum(z**2 / (z**2 + gap) for gap in squared_gaps) / 4
    assert sp.simplify(1 / t_symbol - 1) == 4 / z**2
    print("Exact Liouville projection on a square: opposite-corner K =", inverse[0, 3])
    print("Exact singular 4x4 torus mode: T_s = s^2/(s^2+4), K_s = 4/s^2")


def check_walk():
    """Test the finite-patch q^2 coefficient by direct resolvent differentiation."""
    incidence = zeros(4)
    for i, (x, y) in enumerate(EDGES):
        incidence[i, x] = -1
        incidence[i, y] = 1
    z = R(1, 3)
    clean = z * eye(4) + incidence.T * incidence
    green = clean.inv()
    mean_first = zeros(4)
    mean_second = zeros(4)
    projected = zeros(4, 1)
    phi = Matrix([1, 2, -1, 0])
    field = incidence * phi
    # Three-node Gaussian quadrature, exact through degree five per site.
    nodes = [(0, R(2, 3)), (-1, R(1, 6)), (1, R(1, 6))]
    for sample in product(nodes, repeat=4):
        # The nonzero nodes are +/-sqrt(3). Only squared gaps occur here.
        gaps = [3 * (sample[x][0] - sample[y][0]) ** 2 for x, y in EDGES]
        weight = sp.prod(w for _, w in sample)
        first = incidence.T * sp.diag(*[-gap for gap in gaps]) * incidence
        second = incidence.T * sp.diag(*[gap**2 for gap in gaps]) * incidence
        mean_first -= weight * green * first * green
        mean_second += weight * green * (first * green * first - second) * green
        centered = sp.diag(*[gap - 2 for gap in gaps]) * field
        projected[0] += weight * (centered.T * incidence * green * incidence.T * centered)[0]
    inverse_first = -clean * mean_first * clean
    inverse_second = clean * (mean_first * clean * mean_first - mean_second) * clean
    assert (phi.T * inverse_first * phi)[0] == -2 * field.dot(field)
    coefficient = (phi.T * inverse_second * phi)[0]
    assert coefficient == 12 * field.dot(field) - projected[0]
    assert coefficient == R(6120, 91)
    print("Exact finite-square inverse walk coefficients:", (phi.T * inverse_first * phi)[0], coefficient)

    # Integrate out the second angle and quadrature the remaining integral.
    mp.mp.dps = 45
    integral = 2 / mp.pi * mp.quad(
        lambda u: (8 + 4 * (2 * u**2 - 1)) / mp.sqrt(2 - u**2), [0, 1]
    )
    assert abs(integral - (6 - 8 / mp.pi)) < mp.mpf("1e-42")
    print("Deterministic I(0) quadrature:", mp.nstr(integral, 24))


def check_bridge():
    """One-hop tail by Parseval minus the first N modes, and exact margins."""
    mp.mp.dps = 45
    # Full nonconstant occupation variance exponent at time s and b=1.
    for n in (1, 7, 100):
        tail_mean = mp.quad(lambda s: s * (1 - s), [0, 1])
        tail_mean -= sum(mp.mpf(1) / j**2 for j in range(1, n + 1)) / mp.pi**2
        tail_sum = mp.zeta(2, n + 1) / mp.pi**2
        assert abs(tail_mean - tail_sum) < mp.mpf("1e-42")
        assert 1 / (mp.pi**2 * (n + 1)) <= tail_mean <= 1 / (mp.pi**2 * n)
    # e^(1+2/pi^2) < 3/(1-2/9), using pi>3 and e<3.
    assert R(3) / (1 - R(2, 9)) < 4
    assert R(1, 8) - 384 * R(1, 100_000) > R(1, 10)
    # pi<22/7 implies pi^2<10, so 2/N^2 < 2/(pi^2*N) for N>=10.
    assert R(22, 7) ** 2 < 10
    print("Deterministic one-hop integrated tails and exact bridge margins passed")


def check_variance():
    """Finite-time Liouville solves on a fixed square, without averaging."""
    import numpy as np
    from scipy.linalg import expm

    j, nu = 0.3, 5.0
    hopping = np.zeros((4, 4))
    for x, y in EDGES:
        hopping[x, y] = hopping[y, x] = -j
    potential = np.diag([0, 3, 11, -9])
    coherence = np.eye(16)
    for i in range(4):
        coherence[5 * i, 5 * i] = 0
    launch = np.eye(16)[:, 0]

    def propagate(time, variance_factor):
        h = hopping + variance_factor * potential
        sz = -1j * (np.kron(h, np.eye(4)) - np.kron(np.eye(4), h))
        return expm(time * sz - nu * coherence) @ launch

    for time, r in [(np.sqrt(nu), 0.0)] + [
        (time, np.sqrt(1 - nu / time**2)) for time in (5.0, 20.0, 100.0)
    ]:
        error = np.linalg.norm(propagate(time, r) - propagate(time, 1))
        bound = ((4 + 2) * j * time + nu) * nu / ((1 + r) * time**2)
        assert error <= bound
        print(f"Deterministic variance replacement, t={time:.6g}: {error:.6g} <= {bound:.6g}")


if __name__ == "__main__":
    check_plateau()
    check_walk()
    check_bridge()
    check_variance()
