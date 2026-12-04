"""Independent checks of the requested identities on square-lattice walks."""

from collections import Counter
from itertools import product
from math import asin, factorial, log, pi, prod, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import jv, wofz
from scipy.stats import norm, qmc


def shell_check():
    # O,A,O,A,X versus O,B,X, ordered O,A,X,B on a plaquette.
    # A has a repeat and is ket-only. On each orthant condition on s,
    # with independent uniform Dirichlet fractions on the two sign sets.
    def positive_density(s, length):
        z = length - s
        result = 0.0
        for origin_sign, target_sign in product((-1, 1), repeat=2):
            plus = 1 + (origin_sign > 0) + (target_sign > 0)
            u_a = s / plus
            cross = s**2 / (plus * (plus + 1)) if origin_sign > 0 else 0
            sign_slice = s**2 / (factorial(plus - 1) * factorial(3 - plus))
            result += sign_slice * (u_a * z**2 / 2 + cross * z)
        return result

    for v in (1, 9 / 8, 2):
        length = 2 * v - 3 / 4
        shell = quad(positive_density, v, v + 1 / 8, args=(length,))[0]
        full = quad(positive_density, 0, length, args=(length,))[0]
        expected = length**6 / (factorial(4) * factorial(2))
        assert np.isclose(full, expected, rtol=1e-12, atol=0)
        assert shell < full
        print(f"shell {v:g}: positive shell={shell:.10g}, full={full:.10g}")

    s = 17 / 16
    u = np.array([s / 4, 3 * s / 4, -s / 2, -s / 2])

    def polynomial(u, length):
        z = length - np.maximum(u, 0).sum(axis=-1)
        return u[..., 1] * (z**2 / 2 + z * np.maximum(u[..., 0], 0))

    raw, majorant = polynomial(u, 1), polynomial(u, 5 / 4)
    assert raw < 0 and abs(raw) <= majorant
    print(f"explicit shell point: B(1)={raw:.12g}, B(5/4)={majorant:.12g}")

    samples = qmc.Sobol(5, scramble=True, seed=103).random_base2(12)
    ratios = []
    for v in (1, 9 / 8, 2):
        s = v + samples[:, 0] / 8
        for origin_sign, target_sign in product((-1, 1), repeat=2):
            signs = np.array([origin_sign, 1, target_sign, -1])
            u = -np.log(samples[:, 1:])
            for sign in (-1, 1):
                select = signs == sign
                u[:, select] *= sign * (s / u[:, select].sum(axis=1))[:, None]
            assert np.allclose(u.sum(axis=1), 0)
            exterior = np.abs(polynomial(u, 1))
            majorant = polynomial(u, 2 * v - 3 / 4)
            assert np.all(exterior <= majorant)
            assert np.all(np.sum(u**2, axis=1) >= v**2)
            ratios.append(np.max(exterior / majorant))
    print(f"sampled shell points: 49152, max |B(1)|/B(L)={max(ratios):.8f}")


def count_check():
    start = (0, 0)
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
    words = [(start,)]
    for length in range(1, 9):
        words = [
            word + ((i + di, j + dj),)
            for word in words
            for i, j in [word[-1]]
            for di, dj in directions
            if max(abs(i + di), abs(j + dj)) <= 2
        ]
        if length % 2:
            continue
        for target in (start, (1, 1)):
            classes = Counter(
                tuple(sorted(Counter(zip(word, word[1:])).items()))
                for word in words if word[-1] == target
            )
            for edges, observed in classes.items():
                sites = sorted({site for edge, _ in edges for site in edge})
                index = {site: i for i, site in enumerate(sites)}
                matrix = np.zeros((len(sites), len(sites)), dtype=int)
                for (i, j), count in edges:
                    matrix[index[i], index[j]] = count
                degree = matrix.sum(axis=1)
                laplacian = np.diag(degree) - matrix
                nonroot = [i for i, site in enumerate(sites) if site != target]
                tree_det = np.linalg.det(laplacian[np.ix_(nonroot, nonroot)])
                trees = round(tree_det)
                assert abs(tree_det - trees) < 1e-8
                numerator = trees * prod(
                    factorial(int(degree[i]) - 1 + (site == target))
                    for i, site in enumerate(sites)
                )
                denominator = prod(factorial(count) for _, count in edges)
                assert numerator == denominator * observed
            print(f"length {length} to {target}: {sum(classes.values())} words, "
                  f"{len(classes)} classes, exact count match")


def cone_check():
    # O,A,X versus O,B,X. B=1-s. Compute the unnormalized masses
    # of 1 and s, first by Fourier quadrature, then by a projected Gaussian.
    normalizer = (2 * pi)**1.5 / 2

    def integrand(q, signs, powers):
        zero = sqrt(pi / 2) * wofz(q / sqrt(2))
        moments = (zero, 1 + 1j * q * zero)
        return prod(moments[h] if sg > 0 else moments[h].conjugate()
                    for sg, h in zip(signs, powers)).real / pi

    zeroth = first = 0.0
    for sg_o, sg_x in product((-1, 1), repeat=2):
        signs = (sg_o, 1, sg_x, -1)
        zeroth += quad(integrand, 0, np.inf, args=(signs, [0] * 4))[0]
        for i, sign in enumerate(signs):
            if sign > 0:
                powers = [0] * 4
                powers[i] = 1
                first += quad(integrand, 0, np.inf, args=(signs, powers))[0]
    analytic = 1 / 4 + asin(1 / 3) / (2 * pi)
    assert abs(zeroth / normalizer - analytic) < 1e-9

    us = norm.ppf(qmc.Sobol(4, scramble=True, seed=710).random_base2(19))
    us -= us.mean(axis=1)[:, None]
    active = (us[:, 1] >= 0) & (us[:, 3] <= 0)
    projected_mass = np.maximum(us, 0).sum(axis=1)
    print(f"crossing cone mass: Fourier={zeroth / normalizer:.9f}, "
          f"exact={analytic:.9f}, projected={active.mean():.9f}")
    print(f"crossing first B term: Fourier={-first:.9f}, "
          f"projected={-normalizer * np.mean(active * projected_mass):.9f}")

    # Compare clipped disintegration with the four uniform jump times.
    uniforms = qmc.Sobol(4, scramble=True, seed=711).random_base2(19)
    p = np.sort(uniforms[:, :2], axis=1)
    q = np.sort(uniforms[:, 2:], axis=1)
    distance_sq = (p[:, 0] - q[:, 0])**2 + (p[:, 1] - p[:, 0])**2
    distance_sq += (q[:, 1] - p[:, 1])**2 + (q[:, 1] - q[:, 0])**2
    b = 9.0
    direct = np.mean(np.exp(-b * distance_sq / 2)) / 4
    clipped = normalizer * b**-1.5 * np.mean(
        active * np.maximum(1 - projected_mass / sqrt(b), 0)
    )
    uncut = b**-1.5 * (zeroth - first / sqrt(b))
    print(f"crossing b={b:g}: direct={direct:.9f}, clipped={clipped:.9f}, "
          f"uncut={uncut:.9f}")
    assert abs(direct - clipped) < 3e-5


def current_check():
    # The induced plaquette in the 5x5 patch, cyclically ordered O,A,X,B.
    # Integrate the tree-current density using independent tensor quadrature.
    a = 1.7
    values = np.array([0.6, -0.3, 1.1, -0.8])
    hamiltonian = np.diag(values)
    edges = [(i, (i + 1) % 4) for i in range(4)]
    for i, j in edges:
        hamiltonian[i, j] = hamiltonian[j, i] = -1
    nodes, weights = np.polynomial.legendre.leggauss(16)
    nodes, weights = (1 + nodes) / 2, weights / 2
    u, v, w = np.meshgrid(nodes, nodes, nodes, indexing="ij")
    ell = np.array([u, (1 - u) * v, (1 - u) * (1 - v) * w,
                    (1 - u) * (1 - v) * (1 - w)]).reshape(4, -1)
    mass = np.einsum("i,j,k->ijk", weights, weights, weights) * (1 - u)**2 * (1 - v)
    args = 2 * a * np.sqrt(ell * np.roll(ell, -1, axis=0))
    for root in (0, 2):
        inclusion = 0j
        optional = sorted(set(range(4)) - {0, root})
        for flags in product((False, True), repeat=len(optional)):
            keep = sorted({0, root} | {i for i, yes in zip(optional, flags) if yes})
            energy, states = eigh(hamiltonian[np.ix_(keep, keep)])
            inclusion += (-1)**(4 - len(keep)) * (
                states[keep.index(root)] * states[keep.index(0)]
            ) @ np.exp(-1j * a * energy)

        density = np.zeros(ell.shape[1], dtype=complex)
        for missing in range(4):
            tree = [edge for i, edge in enumerate(edges) if i != missing]
            attached = {root}
            divergence = np.zeros(4, dtype=int)
            while len(attached) < 4:
                for left, right in tree:
                    if (left in attached) == (right in attached):
                        continue
                    child, parent = (right, left) if left in attached else (left, right)
                    attached.add(child)
                    divergence[child] += 1
                    divergence[parent] -= 1
            q = -divergence
            q[0] += 1
            q[root] -= 1
            base = np.cumsum(q)
            per_tree = np.zeros_like(density)
            for cycle in range(-10, 11):
                flux = base + cycle
                per_tree += 1j**int(flux.sum()) * np.prod(jv(flux[:, None], args), axis=0)
            density += np.prod(ell**(q[:, None] / 2), axis=0) * per_tree
        by_current = (1j * a)**3 * np.sum(
            mass.ravel() * np.exp(-1j * a * (values @ ell)) * density
        )
        error = abs(by_current - inclusion)
        print(f"plaquette root {root}: currents={by_current:.10g}, "
              f"inclusion-exclusion={inclusion:.10g}, difference={error:.3g}")
        assert error < 1e-10


def constant_check():
    beta = 24 * (log(3) - 1)
    print(f"beta={beta:.12f}, tail prefactor={1 / (1 - 1 / 3):.12g}")
    print(f"low-range rate={21**2 / 25 - 16:.12g}, "
          f"finite shell value={16 - 6 - 2*12**2 / 25:.12g}, "
          f"finite shell slope={16 - 4*12**2 / 25:.12g}")


if __name__ == "__main__":
    shell_check()
    count_check()
    cone_check()
    constant_check()
    current_check()
