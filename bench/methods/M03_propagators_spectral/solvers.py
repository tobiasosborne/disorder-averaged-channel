"""One-particle propagators and bounds in exact arithmetic."""

import math
import sys
from ctypes import CDLL, c_double, c_int
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.fft import dct, dstn
from scipy.linalg import eigh_tridiagonal
from scipy.sparse.linalg import splu
from scipy.special import gammaln, jv

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import apply_H, cheb_box_moments  # noqa: E402


def box(array, radius):
    center = array.shape[0] // 2
    selection = slice(center - radius, center + radius + 1)
    return array[selection, selection]


def delta(side, dtype=float):
    state = np.zeros((side, side), dtype=dtype)
    state[side // 2, side // 2] = 1
    return state


def escape(amplitude):
    return float(1 - np.vdot(amplitude, amplitude).real)


def probability_error(amplitude, error):
    """Use the exact amplitude's norm bound of one."""
    norm = np.linalg.norm(amplitude)
    return float((1 + norm) * error)


def tail(z, degree):
    """Contour Bessel bound, including the factor of two in the propagator."""
    first = degree + 1
    if first <= z:
        return np.inf
    if z == 0:
        return 0.0
    shift = np.arccosh(first / z)
    return float(2 * np.exp(z * np.sinh(shift) - first * shift) / -np.expm1(-shift))


def order(z, tolerance=1e-12):
    degree = int(z)
    while tail(z, degree) > tolerance:
        degree += 1
    return degree


def coeffs(z, degree):
    indices = np.arange(degree + 1)
    coefficients = 2 * (-1j) ** (indices % 4) * jv(indices, z)
    coefficients[0] *= 0.5
    return coefficients


def small_moments(v, radius, degree, a):
    """Finite Dirichlet moments; some degrees may reach the boundary."""
    side = v.shape[0]
    if side >= 128:
        return fused_moments(v, radius, degree, a)
    if degree <= 2 * (side // 2 - radius) + 1:
        return cheb_box_moments(v, delta(2 * radius + 1), radius, degree, a)
    return unrestricted_moments(v, radius, degree, a)


@lru_cache(maxsize=1)
def native_recurrence():
    routine = CDLL(str(Path(__file__).with_name("stencil.so"))).projected_moments
    pointer = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    routine.argtypes = [pointer] * 5 + [c_int] * 3 + [c_double]
    routine.restype = None
    return routine


def fused_moments(v, radius, degree, a):
    side = v.shape[0]
    moments = np.empty((degree + 1, 2 * radius + 1, 2 * radius + 1))
    vectors = np.zeros((3, side, side))
    native_recurrence()(np.ascontiguousarray(v), moments, *vectors, side, radius, degree, a)
    return moments


def unrestricted_moments(v, radius, degree, a):
    shape = (degree + 1, 2 * radius + 1, 2 * radius + 1)
    moments = np.empty(shape)
    previous = delta(v.shape[0])
    moments[0] = box(previous, radius)
    if degree == 0:
        return moments
    current = apply_H(previous, v) / a
    moments[1] = box(current, radius)
    work = np.empty_like(previous)
    for k in range(2, degree + 1):
        apply_H(current, v, out=work)
        work *= 2 / a
        work -= previous
        moments[k] = box(work, radius)
        previous, current, work = current, work, previous
    return moments


def transform(moments, coefficients):
    combined = coefficients @ moments.reshape(len(moments), -1)
    return combined.reshape(moments.shape[1:])


def boundary_error(a, t, halfwidth, radius):
    # A path from 0 to a box site via the outside needs at least 2(L+1)-R hops.
    return min(2.0, 2 * tail(a * t, 2 * (halfwidth + 1) - radius - 1))


def hopping_matrix(side):
    axis = sparse.diags([-1., -1.], [-1, 1], shape=(side, side), format="csc")
    return sparse.kronsum(axis, axis, format="csc"), sparse.eye(side * side, format="csc")


def tridiagonal(v, state, length, keep_basis=False):
    """Hermitian three-term recursion. Returns the last link for the defect."""
    current = state / np.linalg.norm(state)
    previous = np.zeros_like(current)
    diagonal, links, basis = [], [], []
    for _ in range(length):
        if keep_basis:
            basis.append(current.ravel())
        work = apply_H(current, v)
        if links:
            work -= links[-1] * previous
        alpha = np.vdot(current, work).real
        work -= alpha * current
        beta = np.linalg.norm(work)
        diagonal.append(alpha)
        links.append(beta)
        if beta == 0:
            break
        previous, current = current, work / beta
    return np.asarray(diagonal), np.asarray(links), np.asarray(basis)


def lanczos(v, t, steps, dimension, a):
    side = v.shape[0]
    state = delta(side, complex)
    h = t / steps
    posterior, prior = 0.0, min(2.0, 2 * steps * tail(a * h, dimension - 1))
    for _ in range(steps):
        diagonal, links, basis = tridiagonal(v, state, dimension, keep_basis=True)
        eigenvalues, vectors = eigh_tridiagonal(diagonal, links[:-1])
        reduced = vectors @ (np.exp(-1j * h * eigenvalues) * vectors[0])
        norm = np.linalg.norm(state)
        state = (norm * (reduced @ basis)).reshape(side, side)
        if links[-1]:
            m = len(diagonal)
            posterior += norm * np.exp(m * np.log(h) + np.log(links).sum() - gammaln(m + 1))
    return state, prior, min(2.0, posterior)


def split_commutator_bound(sequence, p, w):
    """Coefficient for h**(p+1) from the right-trivialized product defect."""
    from itertools import combinations_with_replacement

    sizes = {"T": 4.0, "V": w / 2}
    total = 0.0
    for j, (base, coefficient) in enumerate(sequence):
        for choices in combinations_with_replacement(range(j), p):
            innermost = sequence[choices[-1]][0]
            if innermost == base:
                continue
            next_inner = sequence[choices[-2]][0]
            norm = 4 * w**2 if next_inner == "V" else 32 * w
            norm *= abs(coefficient)
            for index in choices:
                norm *= abs(sequence[index][1])
            for index in choices[:-2]:
                norm *= 2 * sizes[sequence[index][0]]
            for index in set(choices):
                norm /= math.factorial(choices.count(index))
            total += norm
    return total / (p + 1)


def split(v, t, steps, p, w):
    side = v.shape[0]
    dispersion = -2 * np.cos(np.pi * np.arange(1, side + 1) / (side + 1))
    kinetic = dispersion[:, None] + dispersion
    state = delta(side, complex)
    h = t / steps
    if p == 2:
        sequence = [("V", 0.5), ("T", 1.0), ("V", 0.5)]
        constant = (4 * w**2) / 24 + (32 * w) / 12
    else:
        f = 1 / (2 - 2 ** (1 / 3))
        g = 1 - 2 * f
        sequence = [
            ("V", f / 2), ("T", f), ("V", (f + g) / 2), ("T", g),
            ("V", (g + f) / 2), ("T", f), ("V", f / 2),
        ]
        constant = split_commutator_bound(sequence, p, w)
    factors = [
        (operator, np.exp(-1j * h * coefficient * (kinetic if operator == "T" else v)))
        for operator, coefficient in sequence
    ]
    for _ in range(steps):
        for operator, factor in factors:
            if operator == "T":
                state = dstn(factor * dstn(state, type=1, norm="ortho"), type=1, norm="ortho")
            else:
                state *= factor
    return state, min(2.0, steps * h ** (p + 1) * constant)


def cayley(v, t, steps, a, hopping, identity):
    side = v.shape[0]
    h = t / steps
    hamiltonian = hopping + sparse.diags(v.ravel(), format="csc")
    factor = splu(identity + 0.5j * h * hamiltonian)
    state = delta(side, complex).ravel()
    for _ in range(steps):
        state = 2 * factor.solve(state) - state
    x = a * h
    return state.reshape(side, side), min(2.0, steps * (x - 2 * np.arctan(x / 2)))


def taylor(v, t, steps, p, a):
    state = delta(v.shape[0], complex)
    h = t / steps
    work = np.empty_like(state)
    x = a * h
    local = x ** (p + 1) / math.factorial(p + 1)
    # RK4 equals Taylor-4 for a constant linear Hamiltonian.
    stable_rk4 = p == 4 and x <= 2 * np.sqrt(2)
    for _ in range(steps):
        term = state.copy()
        for k in range(1, p + 1):
            apply_H(term, v, out=work)
            work *= -1j * h / k
            state += work
            term, work = work, term
    bound = steps * local if stable_rk4 else np.expm1(steps * np.log1p(local))
    return state, bound


def jackson(degree):
    # With d = degree+1, the coefficient at degree is zero.
    d = degree + 1
    k = np.arange(d)
    theta = np.pi / d
    return ((d - k) * np.cos(k * theta) + np.sin(k * theta) / np.tan(theta)) / d


def jackson_bound(z, weights, coefficients):
    angular = (z + z*z) * (1 - weights[1])
    modal = np.abs(coefficients * (1 - weights)).sum() + tail(z, len(weights) - 1)
    return min(2.0, angular, modal)


def jackson_theta_density(moments):
    """DCT-III samples of pi times the density in the angle variable."""
    return dct(moments, type=3)


def bare_recursion(diagonal, links, times):
    values, vectors = eigh_tridiagonal(diagonal, links[:-1])
    return np.exp(-1j * np.outer(times, values)) @ (vectors[0] ** 2)


def surface_resolvent(z, coupling):
    # This branch gives the Stieltjes transform of the semi-infinite chain.
    return 2 / (z + np.sqrt(z - 2 * coupling) * np.sqrt(z + 2 * coupling))


def terminated_recursion(diagonal, links, z, coupling):
    resolvent = surface_resolvent(z, coupling)
    for alpha, beta in zip(diagonal[::-1], links[::-1]):
        resolvent = 1 / (z - alpha - beta**2 * resolvent)
    return resolvent


def frequency_grid(cutoff, spacing):
    return spacing * np.arange(-round(cutoff / spacing), round(cutoff / spacing) + 1)


def density_fourier(resolvent, energies, spacing, eta, times, center):
    """Fourier-transform the spectral discontinuity, with regularized tails."""
    density = -resolvent.imag / np.pi
    lorentzian = eta / (np.pi * (energies**2 + eta**2))
    density[:, center] -= lorentzian
    fourier = spacing * (np.exp(-1j * np.outer(times, energies)) @ density)
    fourier[:, center] += np.exp(-eta * times)
    return fourier


def quadrature_bound(a, cutoff, spacing, eta, t):
    period = 2 * np.pi / spacing
    if period <= t:
        return np.inf
    aliases = (np.exp(-eta * (period - t)) + np.exp(-eta * (period + t)))
    aliases *= 2 / (-np.expm1(-eta * period))
    outside = 2 * eta * a / (np.pi * (cutoff - a)**2)
    return float(np.exp(eta * t) * (aliases + outside))


def retarded_fourier(resolvent, energies, spacing, eta, times, initial, h_initial):
    """Factorized retarded-advanced transform after two analytic subtractions."""
    z = energies + 1j * eta
    integrand = resolvent - initial / z[:, None] - h_initial / z[:, None]**2
    fourier = 1j * spacing / (2 * np.pi) * (np.exp(-1j*np.outer(times, energies)) @ integrand)
    fourier += np.exp(-eta * times[:, None]) * (initial - 1j * times[:, None] * h_initial)
    return fourier


def retarded_quadrature_bound(a, cutoff, spacing, eta, t):
    period = 2 * np.pi / spacing
    if period <= t:
        return np.inf
    q = np.exp(-eta * period)
    tail = a**2 / (2*np.pi*(cutoff - a)**2)
    return float((2 + a*t) * q/(1-q) + a*period*q/(1-q)**2 + np.exp(eta*t)*tail)
