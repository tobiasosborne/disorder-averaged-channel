"""Discretized trigonometric moment problem with continuous dual verification."""
from functools import lru_cache
from math import factorial
from warnings import catch_warnings, filterwarnings

from flint import arb, fmpq as Q, fmpq_poly
import numpy as np
from scipy.optimize import OptimizeWarning, linprog

from certificates import decimal_rational
from moments import derivative_sign, gap_moments, integrate, principal


def solve_lp(*args, options=None, **data):
    with catch_warnings():
        filterwarnings("ignore", "Unrecognized options detected", OptimizeWarning)
        return linprog(*args, options={"threads": 1, "parallel": False, **(options or {})}, **data)


@lru_cache(maxsize=None)
def chebyshev(k):
    if k < 2:
        return fmpq_poly([1] if k == 0 else [0, 1])
    return fmpq_poly([0, 2])*chebyshev(k-1)-chebyshev(k-2)


@lru_cache(maxsize=None)
def short_samples(w, samples):
    moments = gap_moments(w)
    rules = principal(moments, False), principal(moments, True)
    intervals = []
    for j in range(1, samples+1):
        z = Q((8+w)*j, samples)
        if derivative_sign(len(moments), z):
            # For n=11 and a positive derivative of order 12, Gauss underestimates.
            gauss, lobatto = [sum(weight*(arb(z)*x.sqrt()).cos() for x, weight in zip(*rule))
                              for rule in rules]
        else:
            gauss, lobatto = cosine_moment_bounds(z, tuple(moments))
        lo = max(Q(0), decimal_rational(gauss, False, 32))
        hi = min(Q(1), decimal_rational(lobatto, True, 32))
        assert lo <= hi
        intervals.append((lo, hi))
    return intervals


def rational_float(value):
    return Q(*float(value).as_integer_ratio())


def minimum_polynomial(poly, left):
    stationary = poly.derivative()
    # Isolate all roots over Q. Keeping possible complex roots near the real axis
    # is harmless, and overlap with an endpoint never causes a candidate to be lost.
    roots = stationary.numer().complex_roots() if stationary.degree() > 0 else []
    if stationary.degree() > 0:
        assert sum(multiplicity for _, multiplicity in roots) == stationary.degree()
    nodes = [arb(left), arb(1)]
    for root, _ in roots:
        a = root.real
        if root.imag.contains(0) and not a < arb(left) and not a > 1:
            nodes.append(a)
    coefficients = list(poly)
    values = []
    for point in nodes:
        value = arb(0)
        for coefficient in reversed(coefficients):
            value = value*point+arb(coefficient)
        values.append(value.lower())
    return min(values)


def clip_interval(lo, hi):
    return lo.max(arb(0)), hi.min(arb(1))


@lru_cache(maxsize=None)
def cosine_moment_bounds(z, moments):
    """Use a Bessel residual dual where the Hermite derivative changes sign."""
    a = arb(z)
    n = len(moments)-1
    end = 32
    coefficients = [a.bessel_j(0)] + [2*(-1)**k*a.bessel_j(2*k) for k in range(1, end+1)]
    cheb_mom = [integrate(chebyshev(k)(fmpq_poly([-1, 2])), moments) for k in range(n+1)]
    head = sum(c*arb(m) for c, m in zip(coefficients, cheb_mom))
    scale = abs(coefficients[n+1]).upper()
    tail = [c/scale for c in coefficients[n+1:]]
    representative = [c.mid().fmpq() for c in tail]
    error = sum(abs(c-arb(q)) for c, q in zip(tail, representative))
    first = 2*(a/2)**(2*end+2)/factorial(2*end+2)
    ratio = (a/2)**2/((2*end+3)*(2*end+4))
    assert ratio < 1
    error += first/(1-ratio)/scale
    nodes = np.linspace(0, np.pi, 6145)
    matrix = np.cos(np.arange(n+1)[:, None]*nodes)
    objective = np.array([float(c) for c in representative]) @ np.cos(
        np.arange(n+1, end+1)[:, None]*nodes)
    tail_poly = sum((c*chebyshev(k) for k, c in enumerate(representative, n+1)),
                    fmpq_poly())
    bounds = []
    for sign in (1, -1):
        fit = solve_lp(sign*objective, A_eq=matrix, b_eq=[float(m) for m in cheb_mom],
                       method="highs-ds", options={"time_limit": 8})
        if not fit.success:
            raise RuntimeError(f"Short-time moment LP z={z}: {fit.message}")
        dual = [rational_float(v) for v in fit.eqlin.marginals]
        residual = sign*tail_poly
        for k, c in enumerate(dual):
            residual -= c*chebyshev(k)
        low = minimum_polynomial(residual, Q(-1))+arb(sum(c*m for c, m in zip(dual, cheb_mom)))
        bounds.append(low-error)
    return head+scale*bounds[0], head-scale*bounds[1]


def band(w, samples, times, use_support, grid_size):
    bounds = short_samples(w, samples)
    theta_max = min(arb.pi().upper(), arb(Q(8+w, samples))) if use_support else arb.pi().upper()
    left = (decimal_rational(theta_max.cos(), False, 28)
            if use_support and theta_max < arb.pi() else Q(-1))
    # scipy sees a finite atomic grid. The verified dual below sees the full arc.
    theta = np.linspace(0, np.arccos(float(left)), grid_size)
    data = np.cos(np.arange(1, samples+1)[:, None]*theta)
    inequalities = np.concatenate((data, -data))
    rhs = [hi for _, hi in bounds] + [-lo for lo, _ in bounds]
    equality = np.ones((1, grid_size))
    out = {}
    for time in times:
        k = time*samples
        signed_estimates = []
        verified = []
        allowance = []
        for sign in (1, -1):
            objective = sign*np.cos(k*theta)
            for padding in (1e-9, 1e-8, 1e-7, 1e-6):
                result = solve_lp(objective, A_ub=inequalities,
                                 b_ub=[float(b)+padding for b in rhs],
                                 A_eq=equality, b_eq=[1], method="highs-ds",
                                 options={"dual_feasibility_tolerance": 1e-8,
                                          "primal_feasibility_tolerance": 1e-8,
                                          "time_limit": 8})
                if result.success:
                    break
            if not result.success:
                raise RuntimeError(f"Fourier LP W={w}, {samples=}, {time=}: {result.message}")
            multipliers = [rational_float(min(0, v)) for v in result.ineqlin.marginals]
            residual = sign*chebyshev(k)
            for j in range(samples):
                residual -= (multipliers[j]-multipliers[j+samples])*chebyshev(j+1)
            lower = minimum_polynomial(residual, left)
            certified = lower+arb(sum(u*v for u, v in zip(multipliers, rhs)))
            verified.append(certified.lower().max(arb(-1)))
            signed_estimates.append(float(result.fun))
            allowance.append(max(0, float(result.fun)-float(verified[-1])))
        return_lo, return_hi = verified[0], -verified[1]
        p_lo, p_hi = clip_interval(1-return_hi, 1-return_lo)
        out[time] = dict(lo=p_lo, hi=p_hi, raw_lo=float(return_lo), raw_hi=float(return_hi),
                         grid_lo=signed_estimates[0], grid_hi=-signed_estimates[1],
                         max_repair=max(allowance),
                         max_input_width=float(max(hi-lo for lo, hi in bounds)))
    return out
