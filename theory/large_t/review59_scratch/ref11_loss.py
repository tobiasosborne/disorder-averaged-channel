"""Referee check of REPORT59 (11.2), second form (FLOATING POINT, SAMPLED; decides nothing).

The criterion (11.2) at h = h0 is equivalent to   loss(a,b,k,vs) >= need(b), where
  loss = int rho(b+u)/(c|u|^s) [1 - f(a+h0^2|k|^2/u) Omega(k+vs u)] du     (nonnegative integrand)
  need = d(b) - Lam f(b) = max(d(b) - Lam, (1-Lam) e_b).
The quotient loss/need is minimised from many starting points; it must stay >= 1.
"""
import math, sys
import numpy as np
from scipy import optimize
import ref11_float as R

def loss(a, b, k, vs, nx=200000):
    xmax = (abs(b) + 9.5) ** (1 / 13)
    x = (np.arange(nx) + 0.5) * (xmax / nx)
    u = x ** 13
    dl = R.h0f ** 2 * abs(k) ** 2
    tot = 0.0
    for sg in (1.0, -1.0):
        uu = sg * u
        # rho(b+u) e^{b^2/2} to avoid underflow at large b
        rho = np.exp(-(uu * uu) / 2 - b * uu) / math.sqrt(2 * math.pi)
        tot += np.sum(rho * (1.0 - R.f(a + dl / uu) * R.Omega(k + vs * uu)))
    return tot * 13 * (xmax / nx) / R.csf          # = e^{b^2/2} * loss

def need(b):
    d = float(R.dfrak(b)); e = math.exp(-R.Df * abs(b))   # e^{b^2/2} e_b
    return max((d - R.Lf) * math.exp(b * b / 2), (1 - R.Lf) * e)

def q(a, b, k, vs, nx=200000):
    return loss(a, b, k, vs, nx) / need(b)

print("FLOATING POINT, SAMPLED; decides nothing")
print(" corner k=1, vs=0, a=0:")
for b in (0.0, 0.0255, 0.5, 1.0, 1.5765, 2.0, 3.0, 5.0, 8.0):
    print("   b=%.4f  loss/need = %.6f" % (b, q(0.0, b, 1.0 + 0j, 0j)))
rng = np.random.default_rng(5911)
def obj(p):
    a, b, lk, ak, lv, av = p
    if abs(b) > 9: return 10.0
    return q(a, b, math.exp(lk) * np.exp(1j * ak), math.exp(lv) * np.exp(1j * av), 60000)
starts = []
for i in range(int(sys.argv[1]) if len(sys.argv) > 1 else 1500):
    k0 = 10 ** rng.uniform(-2.5, 1.2)
    ak = rng.uniform(-np.pi, np.pi) if rng.random() < .7 else 0.0
    v0 = 10 ** rng.uniform(-6, 5)
    av = rng.uniform(-np.pi, np.pi)
    a = rng.normal() * 10 ** rng.uniform(-3, 1)
    b = rng.uniform(-4, 4)
    p = [a, b, math.log(k0), ak, math.log(v0), av]
    starts.append((obj(p), p))
starts.sort(key=lambda t: t[0])
print(" random search, smallest loss/need:", ["%.5f" % t[0] for t in starts[:8]])
best = (10.0, None)
for val, p in starts[:14] + [(0, [0.0, 0.0, 0.0, 0.0, -20.0, 0.0]), (0, [0.01, 0.03, 0.0, 0.0, -3.0, 1.0]), (0, [0.0, 1.5, 0.0, 0.3, -1.0, 2.0])]:
    o = optimize.minimize(obj, p, method='Nelder-Mead', options=dict(maxiter=400, xatol=1e-5, fatol=1e-8))
    a, b, lk, ak, lv, av = o.x
    v = q(a, b, math.exp(lk) * np.exp(1j * ak), math.exp(lv) * np.exp(1j * av), 400000)
    print("  local minimum: loss/need = %.6f at a=%.5f b=%.5f |k|=%.5f arg k=%.4f |vs|=%.3g arg vs=%.3f" % (v, a, b, math.exp(lk), ak, math.exp(lv), av))
    if v < best[0]: best = (v, o.x)
print(" smallest loss/need found: %.6f (criterion needs >= 1)" % best[0])
