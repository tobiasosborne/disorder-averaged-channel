"""Referee check of REPORT59 Section 11 (confinement at strong disorder).

Part A (mpmath, 40 digits, deterministic): the scalar constants c_s, p, D, L, nu_max, U_*, 10^44.
Part B (FLOATING POINT, SAMPLED; decides nothing): the scalar criterion (11.2) at h = h0 with
        complex k and varsigma, tested by direct quadrature at random and optimised parameters.
Independent of the author's cert.py / exact.py (no code shared).
"""
import sys, math
import numpy as np
import mpmath as mp
from scipy import special, optimize

mp.mp.dps = 40
s = mp.mpf(12) / 13
Lam = mp.mpf('0.333664')
U = mp.mpf('0.11')
m = 13
h0 = 1 / mp.mpf('11.25')
M = 1 / mp.sqrt(2 * mp.pi)
cs = 2 ** (-s / 2) * mp.gamma((1 - s) / 2) / mp.sqrt(mp.pi)
pp = M * m * U ** (1 - s) / cs
DD = 2 * pp * U / ((m + 1) * (1 - Lam))


def dfrak(b):
    t = mp.mpf(b) ** 2 / 2
    return mp.exp(-t) * mp.hyp1f1(mp.mpf(1) / 26, mp.mpf(1) / 2, t)


def eb(b):
    b = abs(mp.mpf(b))
    return mp.exp(-b * b / 2 - DD * b)


print("PART A (mpmath 40 digits)")
print(" c_s =", mp.nstr(cs, 20))
print(" p   =", mp.nstr(pp, 20), "  D =", mp.nstr(DD, 20))
# calL = max(1-Lam, sup_b (d(b)-Lam)/e_b)
best = (mp.mpf(0), None)
bb = mp.mpf(0)
while dfrak(bb) > Lam:
    v = (dfrak(bb) - Lam) / eb(bb)
    if v > best[0]:
        best = (v, bb)
    bb += mp.mpf('0.0005')
print(" sup_b (d(b)-Lam)/e_b =", mp.nstr(best[0], 12), "at b =", mp.nstr(best[1], 6),
      "; d(b)=Lam near b =", mp.nstr(bb, 6))
calL = max(1 - Lam, best[0])
print(" calL =", mp.nstr(calL, 12), " (author's outward integers: required 0.666432782 [step 100],"
      " 0.666423495 [step 25])")
assert calL < mp.mpf('0.666423495')
mu = mp.mpf('2.683139')
numax = mu * cs * Lam * mp.mpf('11.249903') ** (-s)
print(" nu at lambda = 11.249903 :", mp.nstr(numax, 15), " claimed < 0.999999945852")
assert numax < mp.mpf('0.999999945852')
print(" nu at lambda = 11.2499 would be", mp.nstr(mu * cs * Lam * mp.mpf('11.2499') ** (-s), 15))
h = 1 / mp.mpf('11.249903')
Sstar = 4 * mp.mpf(3) ** 54 / (1 - mp.mpf('0.999999945852'))
Ustar = 4 * M * Sstar * (4 * h + 1) / Lam + 4
r = mp.mpf('0.999999945852') ** (mp.mpf(1) / 4)
disp = 8 * mp.sqrt(Ustar) * r * (1 + r) / (1 - r) ** 3
print(" S_* <", mp.nstr(Sstar, 6), "  U_* <", mp.nstr(Ustar, 6), "  displacement bound <", mp.nstr(disp, 6))
assert Ustar < mp.mpf(10) ** 35 and disp < mp.mpf(10) ** 44
# monotonicity of nu in h below h0: sign of s-(2-s)(1-Lam)
assert s - (2 - s) * (1 - Lam) > 0

# ---------------------------------------------------------------- Part B
print("PART B (FLOATING POINT, SAMPLED; decides nothing)")
sf = 12.0 / 13.0
Lf = float(Lam)
csf = float(cs)
Df = float(DD)
h0f = float(h0)
BMAX = 40.0
NB = 80001
bgrid = np.linspace(0.0, BMAX, NB)
tgrid = bgrid ** 2 / 2
dtab = np.empty(NB)
small = tgrid <= 300
dtab[small] = np.exp(-tgrid[small]) * special.hyp1f1(1 / 26, 0.5, tgrid[small])


def d_asym(x):
    # x^{-s}/c * sum_j (s)_{2j}(2j-1)!!/((2j)! x^{2j}), five terms
    c = 1.0
    tot = np.ones_like(x)
    for j in range(5):
        c *= (sf + 2 * j) * (sf + 2 * j + 1) / (2 * j + 2)
        tot = tot + c / x ** (2 * j + 2)
    return x ** (-sf) / csf * tot


dtab[~small] = d_asym(bgrid[~small])
# consistency of the two branches at b = 20
chk = abs(float(dfrak(20)) - float(d_asym(np.array([20.0]))[0]))
print(" |series - asymptotic| at b=20 :", "%.2e" % chk)
ftab = np.minimum(1.0, (dtab - (1 - Lf) * np.exp(-bgrid ** 2 / 2 - Df * bgrid)) / Lf)
assert np.all(ftab >= dtab - 1e-12) and np.all(ftab <= 1.0)
print(" d <= f <= 1 on the table: OK; f(0) = %.6f, f(1) = %.6f, f(3) = %.6f" % (ftab[0], np.interp(1.0, bgrid, ftab), np.interp(3.0, bgrid, ftab)))


def f(b):
    b = np.abs(b)
    out = np.empty_like(b)
    inside = b < BMAX
    out[inside] = np.interp(b[inside], bgrid, ftab)
    bo = b[~inside]
    out[~inside] = np.minimum(1.0, d_asym(bo) / Lf)
    return out


def Omega(z):
    r = np.abs(z)
    with np.errstate(divide='ignore', invalid='ignore'):
        v = np.where(r > 0, r ** sf * np.minimum(1.0, np.maximum(0.0, z.real) / r ** 2), 0.0)
    return v


NX = 400000


def lhs(a, b, k, vs, nx=NX):
    """int rho(b+u)/(c|u|^s) f(a+h0^2|k|^2/u) Omega(k+vs u) du, u = +-x^13, midpoint rule in x."""
    xmax = (abs(b) + 9.5) ** (1 / 13)
    x = (np.arange(nx) + 0.5) * (xmax / nx)
    u = x ** 13
    dl = h0f ** 2 * abs(k) ** 2
    tot = 0.0
    for sg in (1.0, -1.0):
        uu = sg * u
        rho = np.exp(-(b + uu) ** 2 / 2) / math.sqrt(2 * math.pi)
        tot += np.sum(rho * f(a + dl / uu) * Omega(k + vs * uu))
    return tot * 13 * (xmax / nx) / csf


def ratio(a, b, k, vs, nx=NX):
    fb = float(f(np.array([b]))[0])
    return lhs(a, b, k, vs, nx) / (Lf * fb)


def main():
    # sanity: with f=1, Omega=1 the integral is d(b)
    for b in (0.0, 1.3):
        xmax = (abs(b) + 9.5) ** (1 / 13)
        x = (np.arange(NX) + 0.5) * (xmax / NX)
        u = x ** 13
        tot = sum(np.sum(np.exp(-(b + sg * u) ** 2 / 2)) for sg in (1, -1)) / math.sqrt(2 * math.pi) * 13 * (xmax / NX) / csf
        print(" quadrature of the weight at b=%.1f: %.8f, d(b) = %.8f" % (b, tot, float(dfrak(b))))

    rng = np.random.default_rng(59)
    nsamp = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    res = []
    for i in range(nsamp):
        k0 = 10 ** rng.uniform(-3, 1.5) if rng.random() < 0.8 else rng.uniform(0, 1.5)
        k = k0 * np.exp(1j * (rng.uniform(-np.pi, np.pi) if rng.random() < 0.7 else 0.0))
        v0 = 10 ** rng.uniform(-3, 6) if rng.random() < 0.9 else 0.0
        vs = v0 * np.exp(1j * (rng.uniform(-np.pi, np.pi) if rng.random() < 0.7 else rng.choice([0.0, np.pi])))
        a = rng.normal() * 10 ** rng.uniform(-2, 1.5)
        b = rng.normal() * 2.0 if rng.random() < 0.8 else rng.uniform(-9, 9)
        res.append((ratio(a, b, k, vs, 100000), a, b, k, vs))
    res.sort(key=lambda t: -t[0])
    print(" random search over", nsamp, "parameter points (a,b real; k, varsigma complex):")
    print("  largest ratios LHS/(Lam f(b)):", ["%.5f" % t[0] for t in res[:8]])
    print("  share of points with ratio > 0.95: %.3f" % (sum(t[0] > .95 for t in res) / nsamp))


    def neg(p):
        a, b, lk, ak, lv, av = p
        return -ratio(a, b, math.exp(lk) * np.exp(1j * ak), math.exp(lv) * np.exp(1j * av), 100000)


    worst = 0.0
    for t in res[:12]:
        _, a, b, k, vs = t
        p0 = [a, b, math.log(abs(k) + 1e-12), np.angle(k), math.log(abs(vs) + 1e-12), np.angle(vs)]
        o = optimize.minimize(neg, p0, method='Nelder-Mead', options=dict(maxiter=250, xatol=1e-4, fatol=1e-7))
        a, b, lk, ak, lv, av = o.x
        val = ratio(a, b, math.exp(lk) * np.exp(1j * ak), math.exp(lv) * np.exp(1j * av), NX)
        worst = max(worst, val)
        print("  optimised: ratio %.6f at a=%.4f b=%.4f |k|=%.5f arg k=%.3f |vs|=%.5g arg vs=%.3f" % (val, a, b, math.exp(lk), ak, math.exp(lv), av))
    print(" largest ratio found after local optimisation: %.6f (the criterion needs <= 1)" % worst)
    # the degenerate corner: k=0, varsigma -> any, a arbitrary: ratio = int rho w / ...
    for (a, b, k, vs) in [(0.0, 0.0, 0.0, 1.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 1.0, 1.0), (50.0, 0.0, 1.0, 0.0), (0.0, 2.0, 1.0, 0.0),
                          (0.0, 0.0, 30.0, 0.0), (5.0, 0.0, 30.0, 0.0), (0.0, 0.0, 0.5, 5.0), (0.0, 0.0, 1.0, 1e-3), (0.3, 0.0, 1.0, 0.3j)]:
        print("  ratio at a=%g b=%g k=%s vs=%s : %.6f" % (a, b, k, vs, ratio(a, b, complex(k), complex(vs))))
    print("PART B finished")


if __name__ == '__main__':
    main()
