"""Referee check (floating point, deterministic search; decides nothing, can only find a counterexample).

Tests the complex scalar inequality of REPORT57 section 3A at the reference hopping h0:
   T(a,b,k,sig) = (1/c) * int_R rho(b+u) |u|^{-s} f(a + |k|^2 h0^2/u) Omega(k + sig*u) du  <=  Lambda * f(b)
for real a, b and COMPLEX k, sig, with Omega(z) = |z|^s min(1, (Re 1/z)_+), and f the weight of the report.
Maximises (required loss)/(actual loss), where loss = d(b) - T and required = max(d(b)-Lambda, (1-Lambda) e_b);\nthe inequality holds iff the ratio is <= 1. Fixed-seed search with Nelder-Mead refinement.
Usage: python complex_criterion_search.py <sigma_over_J> <m> <Lambda> <U> [n_random] [seed]
"""
import sys, numpy as np
from scipy.special import hyp1f1, gamma
from scipy.optimize import minimize

sigJ = float(sys.argv[1]); m = int(sys.argv[2]); Lam = float(sys.argv[3]); U = float(sys.argv[4])
nrand = int(sys.argv[5]) if len(sys.argv) > 5 else 4000
seed = int(sys.argv[6]) if len(sys.argv) > 6 else 57
s = 1 - 1/m; h0 = 1/sigJ; M = 1/np.sqrt(2*np.pi)
c = 2**(-s/2)*gamma((1-s)/2)/np.sqrt(np.pi)
pfr = M*m*U**(1-s)/c
Dfr = 2*pfr*U/((m+1)*(1-Lam))

# d(b) on a grid (Kummer for |b|<=6, then the series d ~ |b|^-s/c * sum binomial moments), f by interpolation in |v|
vg = np.concatenate([np.linspace(0, 12, 240001), np.geomspace(12.0001, 1e12, 4000)])
def dfun(v):
    v = np.abs(v); out = np.empty_like(v)
    lo = v <= 12
    out[lo] = np.exp(-v[lo]**2/2)*hyp1f1((1-s)/2, 0.5, v[lo]**2/2)
    x = v[~lo]
    # asymptotic series: x^-s/c * sum_j (s)_{2j} (2j-1)!! / ((2j)! x^{2j}), j<=5 (relative error < 1e-9 for x>12)
    tot = np.ones_like(x); coef = 1.0
    for j in range(5):
        coef *= (s+2*j)*(s+2*j+1)/(2*j+2)
        tot += coef/x**(2*j+2)
    out[~lo] = x**(-s)/c*tot
    return out
dg = dfun(vg)
fg = np.minimum(1.0, (dg - (1-Lam)*np.exp(-vg**2/2 - Dfr*vg))/Lam)
assert abs(dg[240000]/dfun(np.array([12.0001]))[0] - 1) < 1e-4, "matching of the two branches of d"
def f(v):
    v = np.abs(v)
    return np.interp(v, vg, fg, right=0.0)

# quadrature in t, u = +- t^m, |u|^{-s} du = m dt
tmax = 9.0**(1/m)
xg, wg = np.polynomial.legendre.leggauss(40)
edges = np.linspace(0, tmax, 401)
tq = (0.5*(edges[1:]+edges[:-1])[:, None] + 0.5*(edges[1:]-edges[:-1])[:, None]*xg[None, :]).ravel()
wq = (0.5*(edges[1:]-edges[:-1])[:, None]*wg[None, :]).ravel()
uq = tq**m

def Omega(z):
    r = np.abs(z); x = np.maximum(z.real, 0.0)
    with np.errstate(divide='ignore', invalid='ignore'):
        val = np.minimum(r**s, x*r**(s-2))
    return np.where(r > 0, val, 0.0)

def loss(a, b, k, sg):
    """int rho(b+u)|u|^-s [1 - f(pole) Omega] du / c  (the deficit d(b) - T, computed stably)."""
    tot = 0.0
    k2 = abs(k)**2*h0**2
    for sign in (1.0, -1.0):
        u = sign*uq
        tot += np.sum(wq*m*M*np.exp(-(b+u)**2/2)*(1.0 - f(a + k2/u)*Omega(k + sg*u)))
    return tot/c

def ratio(p):
    """required loss / actual loss; the inequality T <= Lambda f(b) holds iff this is <= 1."""
    a, b, k0, th, sr, si = p
    k0 = abs(k0); b = abs(b)
    k = k0*np.exp(1j*th); sg = sr + 1j*si
    db = float(dfun(np.array([b]))[0])
    req = max(db - Lam, (1-Lam)*np.exp(-b*b/2 - Dfr*b))
    return req/loss(a, b, k, sg)

# sanity: with f = 1 and Omega = 1 the integral is d(b)
tot = sum(np.sum(wq*m*M*np.exp(-(0.7+sg_*uq)**2/2)) for sg_ in (1, -1))/c
print("quadrature sanity d(0.7): quad", tot, " exact", dfun(np.array([0.7]))[0])

rng = np.random.default_rng(seed)
best = []
for it in range(nrand):
    a = rng.choice([0.0, 1.0])*rng.normal()*10**rng.uniform(-3, 1)
    b = abs(rng.normal())*rng.choice([0.0, 0.0, 0.3, 1.0, 2.5])
    k0 = 10**rng.uniform(-3, 0.3)
    th = rng.choice([0.0, 1.0])*rng.uniform(0, np.pi)
    mag = 10**rng.uniform(-2, 6); ph = rng.uniform(0, 2*np.pi)
    p = np.array([a, b, k0, th, mag*np.cos(ph), mag*np.sin(ph)])
    best.append((ratio(p), p))
best.sort(key=lambda t: -t[0])
print("random stage: top ratios", [round(r, 5) for r, _ in best[:8]])
top = 0.0; arg = None
for r0, p0 in best[:40]:
    res = minimize(lambda q: -ratio(q), p0, method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-9, maxiter=3000))
    if -res.fun > top: top, arg = -res.fun, res.x
    print("refined", round(r0, 5), "->", round(-res.fun, 6), np.array2string(res.x, precision=5), flush=True)
print("MAX ratio (required loss)/(actual loss) found:", top, "at (a,b,|k|,arg k,Re sig,Im sig) =", arg)
print("inequality holds at all tested points" if top <= 1 else "COUNTEREXAMPLE CANDIDATE")
