"""Finite-volume integrators and outward error budgets for centre-site initial data."""
import math
from pathlib import Path
import sys

import numpy as np
from flint import acb, arb
from numba import njit

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "M01_reference_mc"))
import reference_mc as m01
from arithmetic import gamma, polynomial_arithmetic, tail_ball, upper_float, support_upper


def up(x):
    return np.nextafter(x, np.inf)


def down(x):
    return np.nextafter(x, -np.inf)


def spatial_bias(R, L, t):
    """Two legs of the weighted propagation bound, as in M10."""
    distance = 2 * L + 1 - R
    if distance <= 2 * t:
        return 1.0
    u = arb(math.acosh(distance / (2 * t)))
    return min(1., upper_float(8 * arb(t) * (2 * arb(t) * u.sinh() - distance * u).exp()))


def choose_L(R, t, tolerance):
    low = R - 1
    high = max(R, math.ceil(t + R))
    while spatial_bias(R, high, t) > tolerance:
        high = 2 * high + 1
    while low + 1 < high:
        middle = (low + high) // 2
        if spatial_bias(R, middle, t) > tolerance:
            low = middle
        else:
            high = middle
    return high


def escape_support(t, R):
    """Four one-coordinate Duhamel bounds, plus the interaction-picture cap."""
    m = R + 1
    axis = 4 * (arb(t)**m / math.factorial(m))**2
    return min(support_upper(t, R), upper_float(axis))


@njit(cache=True)
def direct(v, R, a, coefficients):
    """Return outside and inside probabilities of the same Dirichlet polynomial."""
    side = len(v)
    c = side // 2
    older = np.zeros_like(v)
    w = np.zeros_like(v)
    following = np.zeros_like(v)
    real = np.zeros_like(v)
    imag = np.zeros_like(v)
    w[c, c] = 1.
    real[c, c] = coefficients[0]
    for k in range(1, len(coefficients)):
        scale = (1. if k == 1 else 2.) / a
        target = real if k % 2 == 0 else imag
        limit = min(k, c - 1)
        for i in range(c - limit, c + limit + 1):
            span = min(k - abs(i - c), c - 1)
            for j in range(c - span, c + span + 1):
                value = scale * (v[i, j] * w[i, j] - w[i-1, j] - w[i+1, j]
                                 - w[i, j-1] - w[i, j+1]) - older[i, j]
                following[i, j] = value
                target[i, j] += coefficients[k] * value
        older, w, following = w, following, older
    outside = 0.
    inside = 0.
    for i in range(1, side - 1):
        for j in range(1, side - 1):
            power = real[i, j] ** 2 + imag[i, j] ** 2
            if max(abs(i-c), abs(j-c)) > R:
                outside += power
            else:
                inside += power
    return outside, 1. - inside


def projected_arithmetic(z, coeff, first):
    """M01 coefficient and stencil audit restricted to orders reaching the exterior."""
    degree = len(coeff)-1
    order = 2 ** math.ceil(math.log2(2*(degree+1)))
    phase = 2 * arb.pi() / order
    values = [(-acb(0, 1)*z*(phase*j).cos()).exp() for j in range(order//2+1)]
    transform = acb.dft(values + values[-2:0:-1])
    step_error = 6*gamma(8) + arb(2)**-900
    if not step_error*degree*(degree+1)/2 < 1:
        raise ValueError("Stencil error bound cannot close the induction")
    coeff_error = tail_ball(z, order-degree-1)
    recurrence_error = arb(0)
    mass = arb(0)
    for k in range(first, degree+1):
        stored = acb(float(coeff[k].real), float(coeff[k].imag))
        coeff_error += abs(stored-transform[k]*(1 if k == 0 else 2)/order)
        accumulated = step_error*k*(k+1)/2
        recurrence_error += abs(stored)*accumulated
        mass += abs(stored)*(1+accumulated)
    return coeff_error + recurrence_error + gamma(16*degree+64)*mass + arb(2)**-900


class Direct:
    def __init__(self, W, R, t, projected=False):
        self.W, self.R, self.t = W, R, t
        self.a = 4 + W / 2
        self.support = escape_support(t, R)
        self.K = m01.choose_degree(self.a * t)
        amplitude_tolerance = min(1e-13, math.sqrt(self.support)*1e-9)
        while m01.tail_bound(self.a*t, self.K) > amplitude_tolerance:
            self.K += 1
        self.L = max(R+1, choose_L(R, t, min(1e-15, self.support*1e-7)))
        self.size = 2 * self.L + 3
        self.c = self.L + 1
        c = m01.coefficients([t], self.a, self.K)[0]
        self.coefficients = np.where(np.arange(len(c)) % 2 == 0, c.real, c.imag)
        z = arb(self.a) * arb(t)
        grid = arb(t)*W*arb(2)**-51
        if projected:
            err = projected_arithmetic(z, c, R+1)
            # Below the first exit-capable order, both hopping Dyson series give zero.
            grid *= arb(support_upper(t, R)).sqrt()
        else:
            err, _, _ = polynomial_arithmetic(z, c)
        # Uniform grid coupling via Duhamel, valid also inside each dyadic sub-bin.
        self.amplitude_error = upper_float(err + tail_ball(z, self.K) + grid)
        self.power_relative = upper_float(gamma((2 * self.L + 1)**2 + 8))
        self.volume = spatial_bias(R, self.L, t)

    def evaluate(self, potential):
        return direct(potential, self.R, self.a, self.coefficients)

    def draw(self, rng):
        return m01.sample_potential(self.L, self.W, rng)

    def endpoints(self, x, weight=None):
        """Enclose the absolute probability, using the outside norm for numerical error."""
        lower = down(np.maximum(0., down(x - 2.**-900)) / up(1 + self.power_relative))
        upper = up(up(x + 2.**-900) / down(1 - self.power_relative))
        lo = np.maximum(0., down(down(np.sqrt(np.maximum(0., lower))) - self.amplitude_error))
        hi = up(up(np.sqrt(upper)) + self.amplitude_error)
        lo = np.maximum(0., down(down(lo * lo) - self.volume))
        hi = np.minimum(self.support, up(up(hi * hi) + self.volume))
        if weight is not None:
            lo = np.maximum(0., down(lo * down(weight)))
            hi = np.minimum(2 * self.support, up(hi * up(weight)))
        return lo, hi


@njit(cache=True)
def phase_edges(edge):
    """Rotate Chebyshev orders so a real GEMM handles both boundary components."""
    result = np.empty((len(edge), 2 * edge.shape[1]))
    for k in range(len(edge)):
        phase = k % 4
        for j in range(edge.shape[1]):
            z = edge[k, j]
            if phase == 1:
                result[k, 2*j], result[k, 2*j+1] = z.imag, -z.real
            elif phase == 2:
                result[k, 2*j], result[k, 2*j+1] = -z.real, -z.imag
            elif phase == 3:
                result[k, 2*j], result[k, 2*j+1] = -z.imag, z.real
            else:
                result[k, 2*j], result[k, 2*j+1] = z.real, z.imag
    return result


class Compact:
    def __init__(self, W, L, step=4):
        self.W, self.L, self.a, self.step = W, L, 4 + W / 2, step
        self.K, self.weights, c, self.audit = m01.compact_plan(self.a, step, L)
        self.last = c[-1]
        self.last_parts = np.where(np.arange(len(self.last)) % 2, self.last.imag, self.last.real)
        self.gauss = np.abs(c[:-1])
        # Do not discard the signs of J_k.
        for k in range(self.K + 1):
            self.gauss[:, k] = c[:-1, k].real if k % 2 == 0 else c[:-1, k].imag
            if k % 4 >= 2:
                self.gauss[:, k] *= -1

    def draw(self, rng, times, R=3, v=None, split=False):
        if v is None:
            v = m01.sample_potential(self.L, self.W, rng)
        psi = np.zeros_like(v, dtype=np.complex128)
        c = self.L + 1
        psi[c, c] = 1.
        psi_r, psi_i = psi.real.copy(), psi.imag.copy()
        t_to_i = {int(t/self.step): i for i, t in enumerate(times)}
        volume = arb(0)
        values, bounds = np.empty(len(times)), np.empty(len(times))
        window = slice(c-R, c+R+1)
        for j in range(1, max(t_to_i) + 1):
            if split:
                psi_r, psi_i, edge = real_stencil_step(v, psi_r, psi_i, 1/self.a, self.last_parts)
            else:
                psi, raw = m01.compact_step(v, psi, 1/self.a, self.last)
                edge = phase_edges(raw)
            projected = self.gauss @ edge
            flux = float(self.weights @ np.sum(projected ** 2, axis=1))
            volume += self.audit.slab_bound(flux, j)
            if j in t_to_i:
                i = t_to_i[j]
                qr, qi = (psi_r, psi_i) if split else (psi.real, psi.imag)
                values[i] = np.clip(1. - (qr[window, window] ** 2 + qi[window, window] ** 2).sum(), 0, 1)
                bounds[i] = min(1., upper_float(volume))
        return values, bounds


@njit(cache=True)
def real_stencil_step(v, psi_r, psi_i, inv_a, c):
    """Split real arithmetic for the compact stencil and write already rotated edges."""
    side = len(v)
    L = side // 2 - 1
    end = side - 2
    old_r = np.zeros_like(v)
    old_i = np.zeros_like(v)
    next_r = np.zeros_like(v)
    next_i = np.zeros_like(v)
    output_r = c[0] * psi_r
    output_i = c[0] * psi_i
    edge = np.empty((len(c), 16*L))
    w_r, w_i = psi_r.copy(), psi_i.copy()
    for k in range(len(c)):
        phase = k % 4
        if phase == 0:
            b_r, b_i, s_r, s_i = w_r, w_i, 1., 1.
        elif phase == 1:
            b_r, b_i, s_r, s_i = w_i, w_r, 1., -1.
        elif phase == 2:
            b_r, b_i, s_r, s_i = w_r, w_i, -1., -1.
        else:
            b_r, b_i, s_r, s_i = w_i, w_r, -1., 1.
        col = 0
        for y in range(1, end + 1):
            weight = math.sqrt(2.) if y == 1 or y == end else 1.
            edge[k, col] = s_r * weight * b_r[1, y]
            edge[k, col+1] = s_i * weight * b_i[1, y]
            edge[k, col+2] = s_r * weight * b_r[end, y]
            edge[k, col+3] = s_i * weight * b_i[end, y]
            col += 4
        for x in range(2, end):
            edge[k, col] = s_r * b_r[x, 1]
            edge[k, col+1] = s_i * b_i[x, 1]
            edge[k, col+2] = s_r * b_r[x, end]
            edge[k, col+3] = s_i * b_i[x, end]
            col += 4
        if k == len(c) - 1:
            break

        scale = inv_a if k == 0 else 2 * inv_a
        # The next term is real when k is odd. Multiplication by an
        # imaginary coefficient swaps the output components otherwise.
        a_k = c[k+1]
        if k % 2:
            acc_r, acc_i, imag_scale = output_r, output_i, a_k
        else:
            acc_r, acc_i, imag_scale = output_i, output_r, -a_k
        for x in range(1, end + 1):
            for y in range(1, end + 1):
                value_r = (v[x, y] * w_r[x, y] - w_r[x-1, y] - w_r[x+1, y]
                           - w_r[x, y-1] - w_r[x, y+1])
                value_i = (v[x, y] * w_i[x, y] - w_i[x-1, y] - w_i[x+1, y]
                           - w_i[x, y-1] - w_i[x, y+1])
                updated_r = scale * value_r - old_r[x, y]
                updated_i = scale * value_i - old_i[x, y]
                next_r[x, y] = updated_r
                next_i[x, y] = updated_i
                acc_r[x, y] += a_k * updated_r
                acc_i[x, y] += imag_scale * updated_i
        old_r, w_r, next_r = w_r, next_r, old_r
        old_i, w_i, next_i = w_i, next_i, old_i
    return output_r, output_i, edge
