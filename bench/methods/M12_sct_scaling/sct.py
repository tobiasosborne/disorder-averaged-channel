"""SCBA transport inputs and lattice self-consistent diffusion for initial state A."""
from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.optimize import brentq
from scipy.special import comb, ellipe, ellipk, elliprd, elliprf, roots_legendre


@lru_cache(maxsize=None)
def gauss(n):
    x, w = roots_legendre(n)
    return (1 + x) / 2, w / 2


def clean_resolvent(z):
    m = (4 / z) ** 2
    complementary = 1 - m
    k = elliprf(0, complementary, 1)
    e = k - m * elliprd(0, complementary, 1) / 3
    return 2 * k / (np.pi * z), -2 * e / (np.pi * (z * z - 16))


def scba_edge(variance):
    z_edge = brentq(lambda z: 1 + variance * clean_resolvent(z)[1], 4 + 1e-10, 4 + 4 * np.sqrt(variance))
    return z_edge + variance * clean_resolvent(z_edge)[0]


def scba_parameters(disorder, energies, transport_nodes=48):
    variance = disorder**2 / 12
    energies = np.asarray(energies, dtype=float)
    gamma0 = brentq(lambda gamma: gamma + variance * clean_resolvent(1j * gamma)[0].imag,
                    1e-10, 4 + 4 * np.sqrt(variance))
    root = 1j * gamma0
    roots = []
    previous_energy = 0.0
    for energy in energies:
        root += (energy - previous_energy) / (1 + variance * clean_resolvent(root)[1])
        for _ in range(60):
            g, derivative = clean_resolvent(root)
            residual = root + variance * g - energy
            if abs(residual) < 3e-14 * (1 + energy):
                break
            step = residual / (1 + variance * derivative)
            fraction = 1.0
            while fraction > 1e-9:
                candidate = root - fraction * step
                if candidate.imag > 0 and abs(candidate + variance * clean_resolvent(candidate)[0] - energy) < abs(residual):
                    root = candidate
                    break
                fraction *= 0.5
            else:
                raise RuntimeError(f"SCBA line search failed at W={disorder}, E={energy}")
        else:
            raise RuntimeError(f"SCBA Newton iteration failed at W={disorder}, E={energy}")
        roots.append(root)
        previous_energy = energy

    z = np.asarray(roots)[:, None]
    gamma = z.imag
    density = gamma / (np.pi * variance)
    u, weights = gauss(transport_nodes)
    diffusion = np.zeros_like(energies)
    for lower, upper in ((-4, 0), (0, 4)):
        start = np.arctan((lower - z.real) / gamma)
        span = np.arctan((upper - z.real) / gamma) - start
        theta = start + span * u
        epsilon = z.real + gamma * np.tan(theta)
        complement = (epsilon / 4) ** 2
        m = 1 - complement
        phi = (4 / np.pi**2) * (ellipe(m) - complement * elliprf(0, complement, 1))
        diffusion += np.sum(span * weights * phi * np.cos(theta)**2 / (gamma * np.pi * density), axis=1)
    tau = 1 / (2 * gamma[:, 0])
    mean_free_path = np.sqrt(2 * diffusion * tau)
    return density[:, 0], diffusion, tau, mean_free_path


def energy_grid(disorder, n, transport_nodes=48):
    edge = scba_edge(disorder**2 / 12)
    u, w = gauss(n)
    theta = (np.pi / 2) * u
    energies = edge * np.sin(theta)
    density, diffusion, tau, ell = scba_parameters(disorder, energies, transport_nodes)
    weights = w * np.pi * edge * np.cos(theta) * density
    return edge, energies, weights, density, diffusion, tau, ell


@dataclass
class DiffusionLoop:
    density: float
    diffusion: float
    cutoff: float
    nodes: int = 32

    def __post_init__(self):
        u, w = gauss(self.nodes)
        self.lambdas = self.cutoff * u
        m = self.lambdas * (8 - self.lambdas) / 16
        self.rho0 = 1 / (4 * np.pi)
        rho = ellipk(m) / (2 * np.pi**2)
        self.weights = self.cutoff * w * (rho - self.rho0)
        self.prefactor = 1 / (np.pi * self.density)

    def integral(self, y):
        return (self.rho0 * self.log_term(y)
                + np.sum(self.weights / (np.asarray(y)[..., None] + self.lambdas), axis=-1))

    def log_term(self, y):
        z = self.cutoff / y
        if np.iscomplexobj(z):
            # Preserve the small real part without rounding 1 + z first.
            return 0.5 * np.log1p(2 * z.real + abs(z)**2) + 1j * np.arctan2(z.imag, 1 + z.real)
        return np.log1p(z)

    def diffusion_and_slope(self, y):
        denom = y[:, None] + self.lambdas
        integral = self.rho0 * self.log_term(y) + np.sum(self.weights / denom, axis=-1)
        diffusion = self.diffusion - self.prefactor * integral
        slope_times_y = self.prefactor * (
            self.rho0 * self.cutoff / (y + self.cutoff)
            + np.sum(self.weights * y[:, None] / denom**2, axis=-1)
        )
        return diffusion, diffusion + slope_times_y

    def log_mass(self):
        rhs = self.diffusion / self.prefactor

        def residual(log_y):
            # Keeping the logarithm explicit allows lengths beyond the float range.
            if log_y < -40:
                value = self.rho0 * (np.log(self.cutoff) - log_y)
                value += np.sum(self.weights / self.lambdas)
                return value - rhs
            return self.integral(np.exp(log_y)) - rhs

        lower = min(-50.0, np.log(self.cutoff) - rhs / self.rho0 - 20)
        upper = np.log(self.cutoff) + np.log1p(1 / (4 * np.pi * rhs)) + 2
        return brentq(residual, lower, upper, xtol=2e-13)

    def solve(self, s):
        # The real upper bound is also a good Newton seed at complex frequency.
        total_weight = self.cutoff * self.rho0 + np.sum(self.weights)
        s = np.asarray(s, dtype=complex)
        y = (s + self.prefactor * total_weight) / self.diffusion
        for _ in range(100):
            diffusion, slope = self.diffusion_and_slope(y)
            residual = y * diffusion - s
            # Near the stationary pole, D0 and its loop correction nearly cancel.
            roundoff = 4e-15 * abs(y) * self.diffusion
            done = abs(residual) <= 2e-14 * abs(s) + roundoff
            if np.all(done):
                return y
            step = np.where(done, 0, residual / slope)
            fraction = np.ones(s.shape)
            for _ in range(12):
                candidate = y - fraction * step
                positive = candidate.real > 0
                trial_diffusion = self.diffusion - self.prefactor * self.integral(
                    np.where(positive, candidate, y)
                )
                trial = abs(candidate * trial_diffusion - s)
                bad = ~done & (~positive | (trial >= abs(residual)))
                if not np.any(bad):
                    break
                fraction[bad] *= 0.5
            # The fixed-point map (s + A*y*I(y))/D0 keeps Re(y) positive.
            candidate[bad] = y[bad] - residual[bad] / self.diffusion
            y = candidate
        worst = np.argmax(abs(residual) / abs(s))
        raise RuntimeError(f"SCT solver failed at s={s[worst]}, y={y[worst]}, "
                           f"D0={self.diffusion}, nu={self.density}, cutoff={self.cutoff}, "
                           f"residual={residual[worst]}")


@lru_cache(maxsize=None)
def box_nodes(n, radii):
    u, w = gauss(n)
    panels = np.array([0, 0.007, 0.05, 0.25, 1.0, np.pi])
    delta = np.diff(panels)
    q = (panels[:-1, None] + delta[:, None] * u).ravel()
    weight = (delta[:, None] * w / np.pi).ravel()
    dirichlet = np.array([1 + 2 * np.cos(q[:, None] * np.arange(1, r + 1)).sum(axis=1)
                          for r in radii])
    return 4 * np.sin(q / 2)**2, weight, dirichlet


def box_mass(y, radii, n=18):
    """Mass of the lattice resolvent y/(y+lambda(q)) in each square."""
    y = np.atleast_1d(y)
    lam, weight, dirichlet = box_nodes(n, radii)
    a = y[:, None] + lam
    delta = np.sqrt(a) * np.sqrt(a + 4)
    ratio = 2 / (2 + a + delta)
    delta_ratio = -(a + delta) / (2 + a + delta)
    g00 = 2 * elliprf(0, y * (y + 8) / (y + 4)**2, 1) / (np.pi * (y + 4))
    use_subtraction = abs(y) < 1e-3
    out = []
    for r, kernel in zip(radii, dirichlet):
        width = 2 * r + 1
        if r == 0:
            out.append(y * g00)
            continue
        # The polynomial is (sum_{j=1}^r ratio**j - r) / (ratio - 1).
        polynomial = np.full_like(ratio, 1)
        for coefficient in range(2, r + 1):
            polynomial = polynomial * ratio + coefficient
        difference = 2 * delta_ratio * polynomial
        direct = kernel * (width + difference)
        correction = (kernel - width) * width + kernel * difference
        numerator = np.where(use_subtraction[:, None], correction, direct)
        integral = np.sum(numerator * weight / delta, axis=1)
        out.append(y * (integral + np.where(use_subtraction, width**2 * g00, 0)))
    return np.stack(out, axis=-1)


def euler_nodes(times, shift, first, order):
    k = np.arange(first + order + 1)
    s = (shift / 2 + 1j * np.pi * k) / times[:, None]
    # Binomial average of partial sums ending at first through first+order.
    binomial = comb(order, np.arange(order + 1)) * 2.0**(-order)
    coefficients = np.ones_like(k, dtype=float)
    coefficients[first:] = np.cumsum(binomial[::-1])[::-1]
    coefficients *= (-1.0)**k
    coefficients[0] *= 0.5
    scale = np.exp(shift / 2) / times
    return s, scale[:, None] * coefficients


def invert_inside(times, radii, energy_data, cutoff_scale, inversion, box_order=18, loop_order=32):
    _, _, weights, density, diffusion, _, ell = energy_data
    s, coefficients = euler_nodes(times, *inversion)
    transformed = np.zeros(s.shape + (len(radii),), dtype=complex)
    stationary = np.zeros(len(radii))
    log_lengths = []
    for weight, nu, d0, path in zip(weights / weights.sum(), density, diffusion, ell):
        loop = DiffusionLoop(nu, d0, min(2.0, (cutoff_scale / path)**2), loop_order)
        log_y = loop.log_mass()
        log_lengths.append(-0.5 * log_y)
        # When y underflows, its box mass is far below double-precision resolution.
        if log_y > -680:
            stationary += weight * box_mass(np.exp(log_y), radii, box_order)[0]
        y = loop.solve(s.ravel())
        transformed += weight * box_mass(y, radii, box_order).reshape(transformed.shape) / s[..., None]
    finite_time = np.einsum("tk,tkr->tr", coefficients, transformed.real)
    return finite_time, stationary, np.array(log_lengths)
