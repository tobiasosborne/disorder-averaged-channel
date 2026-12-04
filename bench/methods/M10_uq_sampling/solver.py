"""Finite-volume Chebyshev propagation and deterministic error budgets."""

from functools import cached_property, lru_cache
import math

from flint import arb, ctx
from numba import njit
import numpy as np


def upper(ball):
    return math.nextafter(float(ball.upper()), math.inf)


@lru_cache(maxsize=None)
def spatial_bias(R, L, t):
    """Probability error from the four boundary bonds in the Duhamel formula."""
    distance = 2 * L + 1 - R
    if distance <= 2 * t:
        return 1.0
    weight = arb(math.acosh(distance / (2 * t)))
    return min(1.0, upper(8 * arb(t) * (
        2 * arb(t) * weight.sinh() - distance * weight
    ).exp()))


def finest_radius(R, t, tolerance=1e-8):
    L = R
    while spatial_bias(R, L, t) > tolerance:
        L += 1
    return L


def cheb_tail(z, order):
    """Bessel coefficient tail from Cauchy's bound on a circle of radius exp(s)."""
    if z == 0:
        return 0.0
    s = arb(math.acosh((order + 1) / z))
    return upper(2 * (arb(z) * s.sinh() - (order + 1) * s).exp() / (1 - (-s).exp()))


@njit(cache=True)
def advance(w, older, v, scale, next_w, first):
    n = len(v)
    for i in range(1, n - 1):
        for j in range(1, n - 1):
            value = v[i, j] * w[i, j]
            value -= w[i - 1, j]
            value -= w[i + 1, j]
            value -= w[i, j - 1]
            value -= w[i, j + 1]
            value *= scale
            if not first:
                value -= older[i, j]
            next_w[i, j] = value


@njit(cache=True)
def propagate(v, R, a, coefficients):
    """Return clipped escape from |0> on a Dirichlet square."""
    n = len(v)
    center = (n - 1) // 2
    older = np.zeros_like(v)
    w = np.zeros_like(v)
    next_w = np.zeros_like(v)
    w[center, center] = 1.0
    box_side = 2 * R + 1
    real = np.zeros((box_side, box_side))
    imag = np.zeros_like(real)
    real[R, R] = coefficients[0]
    for k in range(1, len(coefficients)):
        first = k == 1
        advance(w, older, v, (1.0 if first else 2.0) / a, next_w, first)
        older, w, next_w = w, next_w, older
        part = real if k % 2 == 0 else imag
        for i in range(box_side):
            for j in range(box_side):
                part[i, j] += coefficients[k] * w[center - R + i, center - R + j]
    inside = 0.0
    for i in range(box_side):
        for j in range(box_side):
            inside += real[i, j] ** 2 + imag[i, j] ** 2
    return min(1.0, max(0.0, 1.0 - inside))


@njit(cache=True)
def evaluate(samples, positions, R, L, a, W, coefficients):
    """Coordinates are sorted by radius and mapped to a zero-padded square."""
    outputs = np.empty(len(samples))
    side = 2 * L + 3
    potential = np.zeros((side, side))
    flat = potential.ravel()
    for i in range(len(samples)):
        for j in range(len(positions)):
            flat[positions[j]] = W * (samples[i, j] - 0.5)
        outputs[i] = propagate(potential, R, a, coefficients)
    return outputs


class Solver:
    def __init__(self, W, R, t):
        self.W = W
        self.R = R
        self.t = t
        self.a = 4 + W / 2
        self.L = finest_radius(R, t)
        z = self.a * t
        self.order = int(z)
        while cheb_tail(z, self.order) > 1e-11:
            self.order += 1
        self.tail = cheb_tail(z, self.order)
        self.coefficients, coefficient_error = self._coefficients(z)
        # Chebyshev recurrence error, inflated product/summation error, and
        # coefficient enclosure. See the report for the error analysis.
        K = self.order
        assert K <= 2000 and self.L <= 300
        u = 2.0 ** -53
        ell_one = math.sqrt(2 * (K + 1))
        recurrence = 2.0 ** -46 * K * (K + 1) / 2
        amplitude = (
            ell_one * recurrence
            + 2 * (K + 1) * coefficient_error
            + (8 * K + 32) * u * (ell_one + 1)
            + self.tail
        )
        self.numeric_bias = 1.001 * (
            (2 + amplitude) * amplitude + (32 * (2 * R + 1) ** 2 + 32) * u
        ) + 1e-15

    def _coefficients(self, z):
        coefficients = np.empty(self.order + 1)
        max_err = 0.0
        with ctx.workprec(128):
            for k in range(self.order + 1):
                value = (-1 if k % 4 >= 2 else 1) * (1 if k == 0 else 2) * arb(z).bessel_j(k)
                if value.rad() > arb(2.0 ** -65):
                    with ctx.workprec(2048):
                        value = (-1 if k % 4 >= 2 else 1) * (1 if k == 0 else 2) * arb(z).bessel_j(k)
                coefficients[k] = float(value.mid())
                max_err = max(max_err, upper(abs(value - arb(coefficients[k]))))
        assert max_err < 2.0 ** -51
        return coefficients, max_err

    @cached_property
    def coordinates(self):
        return sorted(
            ((i, j) for i in range(-self.L, self.L + 1) for j in range(-self.L, self.L + 1)),
            key=lambda ij: (abs(ij[0]) + abs(ij[1]), ij),
        )

    @lru_cache(maxsize=None)
    def positions(self, L):
        padded_side = 2 * L + 3
        return np.array([
            (i + L + 1) * padded_side + j + L + 1
            if max(abs(i), abs(j)) <= L else -1
            for i, j in self.coordinates
        ])

    def __call__(self, samples, L=None):
        L = self.L if L is None else L
        assert self.R <= L <= self.L
        positions = self.positions(L)
        if L != self.L:
            selected = positions >= 0
            samples = samples[:, selected]
            positions = positions[selected]
        return evaluate(samples, positions, self.R, L, self.a, self.W, self.coefficients)

    def bias(self, L=None):
        L = self.L if L is None else L
        return min(1.0, spatial_bias(self.R, L, self.t) + self.numeric_bias)

    @property
    def dimension(self):
        return (2 * self.L + 1) ** 2

    def site_work(self, L=None):
        L = self.L if L is None else L
        return self.order * (2 * L + 1) ** 2
