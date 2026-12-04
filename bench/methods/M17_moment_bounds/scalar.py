"""Outer certificates and exact-support witnesses for scalar moment problems."""
from dataclasses import dataclass
from math import ceil, factorial, pi
from warnings import catch_warnings, filterwarnings

from flint import arb, fmpq_poly
import numpy as np
from numpy.polynomial.chebyshev import chebval
from scipy.optimize import OptimizeWarning, linprog, minimize_scalar

from moments import Q, cheb_y, derivative_limit, integrate, principal, qvalue, solve_weights


def solve_lp(*args, options=None, **kwargs):
    # SciPy forwards these HiGHS settings even when its own option list omits them.
    settings = {"threads": 1, "parallel": False, **(options or {})}
    with catch_warnings():
        filterwarnings("ignore", "Unrecognized options detected", OptimizeWarning)
        return linprog(*args, options=settings, **kwargs)


@dataclass
class Bound:
    lo: arb
    hi: arb
    witness_lo: arb | None
    witness_hi: arb | None
    kind: str

    @property
    def width(self):
        return self.hi-self.lo


def mass(moments):
    return arb(moments[0])


def cheb_values(theta, n):
    return np.cos(2*np.arange(n+1)[:, None]*theta)


class Objective:
    def __init__(self, z, cheb_mom, full=False):
        self.z = z
        self.n = len(cheb_mom)-1
        self.offset = arb(0)
        self.remainder = arb(0)
        self.scale = arb(1)
        self.coeffs = [arb(0)]*(self.n+1)
        self.direct = full or z > 34
        if self.direct:
            return

        ball = arb(z)
        head = [(-1)**k*(1 if k == 0 else 2)*ball.bessel_j(2*k) for k in range(self.n+1)]
        self.offset = sum(c*arb(m) for c, m in zip(head, cheb_mom))
        first = 2*ball.bessel_j(2*self.n+2)
        self.scale = arb(max(abs(float(first)), 1e-250))
        k = self.n+1
        while True:
            self.coeffs.append((-1)**k*2*ball.bessel_j(2*k)/self.scale)
            j = 2*k+2
            ratio = (ball/2)**2/((j+1)*(j+2))
            if ratio < Q(1, 2):
                self.remainder = 2*(ball/2)**j/(factorial(j)*(1-ratio)*self.scale)
                if self.remainder < Q(1, 10**17):
                    break
            k += 1
        self.numeric_coeffs = np.array([float(v) for v in self.coeffs])

    def numeric(self, theta):
        if self.direct:
            return np.cos(float(self.z)*np.cos(theta))
        return chebval(np.cos(2*theta), self.numeric_coeffs)



def extrema_witness(moments, z, sign):
    """Prove exact membership of the moment vector on the cos=sign level set."""
    count = int(float(z)/pi)
    nodes_index = np.arange(0 if sign == 1 else 1, count+1, 2)
    if len(nodes_index) < len(moments):
        return False
    nodes = (nodes_index*pi/float(z))**2
    from numpy.polynomial.chebyshev import chebvander
    basis = chebvander(2*nodes-1, len(moments)-1).T
    target = [float(integrate(p, moments)) for p in cheb_y(len(moments)-1)]
    lp = solve_lp(np.zeros(len(nodes)), A_eq=basis, b_eq=target, method="highs-ds")
    if not lp.success:
        return False
    selected = nodes_index[np.flatnonzero(lp.x > 0)]
    if not len(selected):
        return False
    exact = [(int(k)*arb.pi()/arb(z))**2 if k else arb(0) for k in selected]
    if not all(x < 1 for x in exact):
        return False
    return checked_witness(exact, moments) is not None


def checked_witness(nodes, moments):
    """Get weights of an exact atomic measure, if the enclosure proves feasibility."""
    if len(nodes) > len(moments) or not nodes:
        return None
    try:
        weights = solve_weights(nodes, moments)
    except (ValueError, ZeroDivisionError):
        return None
    if len(nodes) < len(moments):
        # An interval containing zero would not prove the extra identities.
        return None
    if not all(v > 0 for v in weights):
        return None
    return weights


def cos_derivatives(a, z, trig):
    if trig:
        u = 2*z*a
        s, c = u.sin_cos()
        return c, -2*z*s, -(2*z)**2*c
    s, c = a.sin_cos()
    u = z*c
    v = -z*s
    su, cu = u.sin_cos()
    return cu, -su*v, -cu*v*v+su*u


def certify_sup(residual, third_derivative, tested_max, tol, grid_count):
    """Bound the continuum maximum using interval Taylor models on dyadic panels."""
    pi_half = arb.pi()/2
    tol = arb(float(tol))
    cap = (arb(float(tested_max)) + tol).upper()
    hull = cap
    panels = min(4096, max(16, grid_count//12))
    stack = [(j, j+1, panels) for j in range(panels)]
    while stack:
        i, j, den = stack.pop()
        value, slope, curvature = residual(pi_half*(i+j)/(2*den))
        h = pi_half*(j-i)/(2*den)
        a, b = abs(slope).upper(), curvature.upper()
        if b < 0 and not (a + b*h >= 0):
            quadratic = a*a/(-2*b)
        else:
            quadratic = a*h+b*h*h/2
        upper = (value + quadratic + third_derivative*h**3/6).upper()
        cap = max(cap, (value.upper()+tol).upper())
        if upper < cap:
            continue
        if den >= 2**27:
            # A failed tightness check still returns a safe outer bound.
            hull = max(hull, upper)
            continue
        stack.extend(((2*i, i+j, 2*den), (i+j, 2*j, 2*den)))
    return max(hull, cap).upper()


def polynomial_sup(coeffs):
    """Certify the maximum of a ball polynomial via exact rational critical points."""
    approx = []
    error = arb(0)
    for c in coeffs:
        num, den = float(c).as_integer_ratio()
        q = Q(num, den)
        approx.append(q)
        error += abs(c-arb(q))
    p = sum((c*b for c, b in zip(approx, cheb_y(len(approx)-1))), fmpq_poly())
    critical = [arb(0), arb(1)]
    if p.degree() > 0:
        critical.extend(x.real for x, _ in p.derivative().numer().complex_roots()
                        if x.imag.contains(0) and not (x.real < 0 or x.real > 1))
    upper = arb(0)
    for x in critical:
        value = arb(0)
        for c in reversed(list(p)):
            value = value*x+arb(c)
        upper = max(upper, value.upper())
    return (upper+error).upper()


def optimize(moments, z, sign, constraints, accuracy):
    """Maximize sign*cos, with optional lower bounds for cosine expectations."""
    n = len(moments)-1
    cm = [integrate(p, moments) for p in cheb_y(n)]
    obj = Objective(z, cm, full=bool(constraints))
    freqs = np.array([float(s) for s, _ in constraints])
    rhs = np.array([float(b) for _, b in constraints])

    def data(theta):
        return (sign*obj.numeric(theta), cheb_values(theta, n),
                np.cos(freqs[:, None]*np.cos(theta)) if len(freqs) else None)

    zmax = max(float(z), *map(float, freqs), 0.)
    dense_count = max(1201, ceil(8*zmax))
    dense = np.linspace(0, pi/2, dense_count)
    dense_obj, dense_eq, dense_ge = data(dense)
    theta = np.linspace(0, pi/2, max(321, min(1601, ceil(8*zmax))))
    last = None
    witness = None
    cost = np.r_[[float(v) for v in cm], -rhs]
    var_bounds = [(None, None)]*(n+1) + [(0, None)]*len(constraints)
    iterations = 14
    for iteration in range(iterations):
        target, eq, ge = data(theta)
        lhs = -eq.T if ge is None else np.c_[-eq.T, ge.T]
        solution = solve_lp(cost, A_ub=lhs, b_ub=-target, bounds=var_bounds, method="highs-ds",
                            options={"primal_feasibility_tolerance": 1e-9,
                                     "dual_feasibility_tolerance": 1e-9})
        if not solution.success:
            solution = solve_lp(cost, A_ub=lhs, b_ub=-target, bounds=var_bounds, method="highs-ipm")
        if not solution.success:
            if last is None:
                raise RuntimeError(f"LP at z={z}: {solution.message}")
            break
        dual = solution.x[:n+1]
        multipliers = np.maximum(0, solution.x[n+1:])
        if not constraints:
            theta_support = theta[np.flatnonzero(solution.ineqlin.marginals < 0)]
            nodes = [(arb(float(a)).cos())**2 if 0 < a < pi/2 else arb(int(a == 0))
                     for a in theta_support]
            weights = checked_witness(nodes, moments)
            if weights is not None:
                candidate = qvalue((nodes, weights), arb(z))
                if witness is None or sign*candidate > sign*witness:
                    witness = candidate
        values = dense_obj-dual@dense_eq
        if len(freqs):
            values += multipliers@dense_ge

        def numeric_residual(a):
            p = chebval(np.cos(2*a), dual)
            return (sign*obj.numeric(a)-p
                    + np.dot(multipliers, np.cos(freqs*np.cos(a))))

        peaks = np.r_[0, np.flatnonzero((values[1:-1] >= values[:-2])
                                       & (values[1:-1] >= values[2:]))+1, len(dense)-1]
        step = dense[1]
        best = [(values[0], 0.), (values[-1], pi/2)]
        if len(peaks) > 2:
            interior = peaks[1:-1]
            interior = interior[values[interior] > min(-100*accuracy, max(values)-0.02)]
            for j in interior:
                extremum = minimize_scalar(lambda a: -numeric_residual(a),
                                           bounds=(dense[j]-step, dense[j]+step), method="bounded",
                                           options={"xatol": 1e-14})
                best.append((-extremum.fun, extremum.x))
        tested_max = max(max(values), max(v for v, _ in best))
        cuts = [p for v, p in best if v > accuracy/4]
        score = float(cost@np.r_[dual, multipliers])+tested_max*float(moments[0])
        if last is None or score < last[0]:
            last = (score, dual, multipliers, tested_max)
        if not cuts or iteration == iterations-1:
            break
        theta = np.unique(np.r_[theta, cuts])

    _, dual, multipliers, tested_max = last

    p = [arb(float(v)) for v in dual]
    nonneg = [arb(float(v)) for v in multipliers]
    table = [(arb(s), arb(b), lam) for (s, b), lam in zip(constraints, nonneg) if lam > 0]

    terms = [(c, arb(k), True) for k, c in enumerate(p) if c and k <= n]
    terms = [(-c, k, is_trig) for c, k, is_trig in terms]
    terms.extend((lam, s, False) for s, _, lam in table)
    if obj.direct:
        terms.append((arb(sign), arb(z), False))
    else:
        terms.extend((sign*c, arb(k), True) for k, c in enumerate(obj.coeffs) if k > n)

    def residual(a):
        sums = [arb(0), arb(0), arb(0)]
        for c, k, trig in terms:
            for j, v in enumerate(cos_derivatives(a, k, trig)):
                sums[j] += c*v
        return sums

    if obj.direct:
        third = sum(abs(c)*((2*k)**3 if trig else k+3*k*k+k**3) for c, k, trig in terms).upper()
        slack = certify_sup(residual, third, tested_max, accuracy, dense_count)
    else:
        slack = polynomial_sup([-v for v in p] + [sign*c for c in obj.coeffs[n+1:]])
    certificate = (sign*obj.offset + obj.scale*(
        sum(c*arb(m) for c, m in zip(p, cm)) - sum(lam*b for _, b, lam in table)
        + mass(moments)*(slack+obj.remainder))).upper()

    return certificate, witness


class MomentProblem:
    def __init__(self, moments):
        self.moments = moments
        self.n = len(moments)-1
        self.rules = principal(moments, False), principal(moments, True)
        self.limit = derivative_limit(self.n+1)
        self.monotone = derivative_limit(self.n+1, True)
        self.delta = abs(sum(w*x**(self.n+1) for x, w in zip(*self.rules[1]))
                         - sum(w*x**(self.n+1) for x, w in zip(*self.rules[0])))

    def bound(self, z, constraints=(), accuracy=3e-7):
        z = Q(z)
        if not constraints and z <= self.limit:
            values = [qvalue(rule, arb(z)) for rule in self.rules]
            lo, hi = values if (self.n+1)%2 == 0 else values[::-1]
            return Bound(lo.lower(), hi.upper(), lo, hi, "principal")
        if not constraints and z >= 30:
            witnesses = [extrema_witness(self.moments, z, sign) for sign in (-1, 1)]
            if all(witnesses):
                m = mass(self.moments)
                return Bound(-m, m, -m, m, "exact extrema")
        upper, w_hi = optimize(self.moments, z, 1, constraints, accuracy)
        lower, w_lo = optimize(self.moments, z, -1, constraints, accuracy)
        if not constraints:
            # Principal rules remain feasible after the derivative sign changes.
            values = [qvalue(rule, arb(z)) for rule in self.rules]
            w_lo = min(values+[w_lo] if w_lo is not None else values, key=lambda x:x.upper())
            w_hi = max(values+[w_hi] if w_hi is not None else values, key=lambda x:x.lower())
        m = mass(self.moments)
        return Bound(max(-m, -lower), min(m, upper), w_lo, w_hi, "LP dual")

    def crossing(self, bandwidth, tol, step=Q(1, 2000)):
        """Bracket the first crossing of the raw moment width."""
        tol = arb(tol)
        monotone = self.monotone / bandwidth
        memo = {}

        def bound(t):
            if t not in memo:
                memo[t] = self.bound(t*bandwidth, accuracy=1e-7)
            return memo[t]

        def too_wide(t):
            b = bound(t)
            return (b.witness_hi is not None and b.witness_lo is not None
                    and b.witness_hi.lower()-b.witness_lo.upper() > tol)

        if too_wide(monotone):
            lo, hi = Q(0), monotone
            while hi-lo > step:
                mid = (lo+hi)/2
                if too_wide(mid):
                    hi = mid
                else:
                    assert bound(mid).width < tol
                    lo = mid
            return lo, hi, len(memo)

        assert bound(monotone).width < tol
        m = self.n+1

        def curvature(t):
            z = arb(t*bandwidth)
            # Apply Hermite's remainder to y*cos(z*sqrt(y)) for two measures.
            # mu_1 = 8/bandwidth**2, which also gives the independent cap 16.
            return min(arb(16), (2*bandwidth**2*self.delta*(
                z**(2*m)/factorial(2*m) + z**(2*m-2)/factorial(2*m-2))).upper())

        def search(a, b):
            ba, bb = bound(a), bound(b)
            if max(ba.width.upper(), bb.width.upper()) + curvature(b)*arb(b-a)**2/8 < tol:
                return None
            if b-a <= step and too_wide(b):
                return a, b
            if b-a <= step/128:
                # The prefix through a is already proved. Near a crossing, a
                # dual/primal gap can require a slightly wider right bracket.
                for k in range(1, 21):
                    trial = b+k*step
                    if too_wide(trial):
                        return a, trial
                raise RuntimeError("Unable to find a nearby exact primal width witness")
            mid = (a+b)/2
            return search(a, mid) or search(mid, b)

        a = monotone
        while a < Q(8):
            b = a + Q(1, 20)
            found = search(a, b)
            if found:
                return *found, len(memo)
            a = b
        raise RuntimeError("No crossing found in search range")
