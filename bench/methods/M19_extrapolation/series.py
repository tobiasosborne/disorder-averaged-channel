"""Padé and Borel-Laplace continuations of the exact M04 coefficient data."""
import json
from math import comb, factorial
from time import perf_counter

from flint import arb, ctx, fmpq, fmpq_mat
import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import jv

from train import CORE, DISORDERS, RADII, ROOT

ctx.prec = 256
mp.mp.dps = 80
DECIMALS = 22
M04 = ROOT.parent / "M04_time_series" / "taylor.json"


def exact_series(rows, W, r):
    terms = [row for row in rows if row["R"] == r]
    degree = max(term["h"] + term["D"] for term in terms)
    a = [fmpq(0)] * (degree // 2 + 1)
    for term in terms:
        for i, coef in enumerate(term["coefficients"]):
            a[(term["h"] // 2) + i] += fmpq(coef) * fmpq(W, 2)**(2*i)
    return a


def cosine_moments(a, W):
    return [fmpq(1)] + [(-1)**(n+1)*a[n]*factorial(2*n)/(8+W)**(2*n) for n in range(1, len(a))]


def rational(y, left, right):
    den = fmpq_mat([[y[k-j] if k >= j else fmpq(0) for j in range(1, right+1)]
                   for k in range(left+1, left+right+1)])
    rhs = fmpq_mat([[-y[k]] for k in range(left+1, left+right+1)])
    sol = den.solve(rhs)
    q = [fmpq(1)] + [sol[j,0] for j in range(right)]
    p = [sum(q[j]*y[k-j] for j in range(min(k, right)+1)) for k in range(left+1)]
    return p, q


def polynomial(y, x):
    s = 0
    for v in reversed(y):
        s = s*x + v
    return s


def time_pade(a, drop):
    first = next(i for i, x in enumerate(a) if x)
    order = len(a) - 1 - first - drop
    right = min(order, (order + first + 1)//2)
    left = order - right
    p, q = rational(a[first:], left, right)
    values = []
    for t in CORE:
        s = fmpq(*float(t).as_integer_ratio())**2
        value = s**first * polynomial(p, s) / polynomial(q, s)
        values.append(float(arb(value)))
    return np.array(values), f"[{left+first}/{right}] after factoring s^{first}"


def mp_rational(q):
    return mp.mpf(int(q.numerator)) / int(q.denominator)


def stieltjes_pade(mu, nodes):
    """Gauss quadrature of the positive return measure in x = omega^2/Omega^2."""
    m = [mp_rational(x) for x in mu]
    h = mp.matrix([[m[i+j] for j in range(nodes)] for i in range(nodes)])
    shifted = mp.matrix([[m[i+j+1] for j in range(nodes)] for i in range(nodes)])
    il = mp.cholesky(h)**-1
    x, vec = mp.eigsy(il*shifted*il.T)
    w = [vec[0, i]**2 for i in range(nodes)]
    assert min(x) > 0 and max(x) < 1 and min(w) > 0
    residual = max(abs(mp.fsum(v*x[i]**k for i, v in enumerate(w)) - m[k])
                   for k in range(2*nodes))
    assert residual < mp.mpf("1e-60")
    return np.sqrt(np.array(list(x), float)), np.array(w, float), float(residual)


def conformal_coefficients(mu):
    return [fmpq(1)] + [sum((-4)**j * mu[j] * comb(n+j-1, n-j) for j in range(1,n+1))
                       for n in range(1, len(mu))]


def conformal_value(b, z):
    integrations = [n * 2 * quad(lambda u: jv(2*n, u)/u, 0, z,
                                epsabs=8e-13, limit=1200)[0] for n in range(1, len(b))]
    return 1-float(arb(b[0])) - np.dot([float(arb(x)) for x in b[1:]], integrations)


def outward(endpoint, upper):
    scale = 10**DECIMALS
    scaled = endpoint * scale
    integer = int(scaled.upper().ceil().unique_fmpz() if upper else scaled.lower().floor().unique_fmpz())
    return f"{integer//scale}.{integer%scale:0{DECIMALS}d}"


def coefficient_tail(n, y, scale):
    rho = y / (2*n*(2*n+1))
    if not rho < 1:
        return None
    return 4*scale*n*y**n / (factorial(2*n) * (1-rho))


def continuous_window(n, W, r, mu1, width):
    """Round down the crossing of the monotone analytic width budget."""
    scale = arb(mu1) if r == 0 else arb((2*r+1)**2)
    lo, hi = fmpq(0), fmpq(4)
    for _ in range(25):
        t = (lo + hi)/2
        y = (arb(t) * (W+8) / 2)**2
        tail = coefficient_tail(n, y, scale)
        if tail is not None and 2*tail <= arb(width):
            lo = t
        else:
            hi = t
    resolution = 10**6
    scaled = lo*resolution
    integer = int(scaled.numerator)//int(scaled.denominator)
    return f"{integer//resolution}.{integer%resolution:06d}"


def conformal_interval(b, t, W, r, mu1):
    """Use Arb for the integrated basis and outward endpoints."""
    z = (W + 8) * arb(fmpq(*float(t).as_integer_ratio()))
    y = (z / 2)**2
    n = len(b)
    scale = arb(mu1) if r == 0 else arb((2*r+1)**2)
    tail = coefficient_tail(n, y, scale)
    if tail is None or not tail < 1:
        return None
    center = arb(1) - arb(b[0])
    for j in range(1,n):
        integral = y**j / factorial(2*j) * (-y).hypgeom([arb(j)], [arb(j+1),arb(2*j+1)])
        center -= arb(b[j])*integral
    lower = (center-tail).lower()
    upper = (center+tail).upper()
    lo = outward(lower, False) if lower > 0 else "0"
    hi = outward(upper, True) if upper < 1 else "1"
    if lo == "0" and hi == "1":
        return None
    return [lo, hi], float(center.mid())


def run():
    rows = json.loads(M04.read_text())
    output = dict(rows=[], moment_residual=0., conformal_check=0.)
    for W in (0, *DISORDERS):
        for r in RADII:
            a = exact_series(rows, W, r)
            mu = cosine_moments(a, W)
            if W == 0:
                times = np.array([0.25, 0.5])
                j = np.arange(-r, r+1)
                exact = 1 - np.sum(jv(j, 2*times[:,None])**2, axis=1)**2
                p = [conformal_value(conformal_coefficients(mu), 8*t) for t in times]
                output["conformal_check"] = max(output["conformal_check"], np.max(np.abs(p-exact)))
                continue
            start = perf_counter()
            estimate, detail = time_pade(a, 0)
            alt, _ = time_pade(a, 2)
            output["rows"].append(dict(variant="pade_time", W=W, R=r,
                                       value=estimate.tolist(), order_delta=np.abs(estimate-alt).tolist(),
                                       detail=detail, intervals=[None]*len(CORE),
                                       degree=2*len(a)-2, fit_s=perf_counter()-start))
            start = perf_counter()
            b = conformal_coefficients(mu)
            estimate = np.array([conformal_value(b, (8+W)*t) for t in CORE])
            alt = np.array([conformal_value(b[:-2], (8+W)*t) for t in CORE])
            intervals = []
            for i, t in enumerate(CORE):
                interval = conformal_interval(b, t, W, r, mu[1])
                intervals.append(interval[0] if interval else None)
                if interval:
                    assert abs(estimate[i] - interval[1]) < 3e-10
                    estimate[i] = interval[1]
            output["rows"].append(dict(variant="borel_conformal", W=W, R=r,
                                       value=estimate.tolist(), order_delta=np.abs(estimate-alt).tolist(),
                                       detail="even Borel-Laplace conformal series",
                                       intervals=intervals, degree=2*len(a)-2,
                                       width_window=continuous_window(len(b), W, r, mu[1], fmpq(1,1000)),
                                       fit_s=perf_counter()-start))
            if r == 0:
                start = perf_counter()
                n = len(mu)//2
                nodes, weights, residual = stieltjes_pade(mu, n)
                output["moment_residual"] = max(output["moment_residual"], residual)
                lower_nodes, lower_weights, _ = stieltjes_pade(mu, n-1)
                factor = (8+W)*CORE[:,None]
                y = 1-np.cos(factor*nodes) @ weights
                lower = 1-np.cos(factor*lower_nodes) @ lower_weights
                output["rows"].append(dict(variant="pade_laplace", W=W, R=r,
                                           value=y.tolist(), order_delta=np.abs(y-lower).tolist(),
                                           detail=f"{n} positive quadrature nodes",
                                           intervals=[None]*len(CORE), degree=4*n-2,
                                           fit_s=perf_counter()-start))
    assert output["conformal_check"] < 1e-8
    (ROOT / "series.json").write_text(json.dumps(output, allow_nan=False) + "\n")


if __name__ == "__main__":
    run()
