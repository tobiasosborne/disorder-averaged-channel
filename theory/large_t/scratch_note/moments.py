# Exact moments m_{2k} = E || L^k A ||_HS^2 of the Liouvillian L = [H, .], H = -Adj + diag(v), v_x ~ N(0, s2)
# on the infinite square lattice, for a diagonal A of finite support.  Each matrix entry X(x,y) is expanded in
# monic Hermite polynomials He_n(v_s/sigma) of the site variables: w*He_n = He_{n+1} + n*He_{n-1}, E He_n^2 = n!.
# Coefficients are kept as polynomials in sigma (dict power -> int), so everything is exact integer arithmetic.
import sys, math, time
from fractions import Fraction
from collections import defaultdict
ell = int(sys.argv[1]); K = int(sys.argv[2]); start = sys.argv[3] if len(sys.argv) > 3 else 'box'
NB = ((1,0),(-1,0),(0,1),(0,-1))
def occ_shift(occ, site, d):
    # occ: sorted tuple of (site, n); return new occ with n(site) += d, or None if negative
    lst = dict(occ); n = lst.get(site, 0) + d
    if n < 0: return None
    if n == 0: lst.pop(site, None)
    else: lst[site] = n
    return tuple(sorted(lst.items()))
def step(X):
    # X: dict key=(x,y,occ) -> dict{sigma power: int}
    Y = defaultdict(lambda: defaultdict(int))
    for (x, y, occ), c in X.items():
        if x != y:
            d = dict(occ)
            for site, sgn in ((x, 1), (y, -1)):
                n = d.get(site, 0)
                up = occ_shift(occ, site, 1)
                t = Y[(x, y, up)]
                for p, v in c.items(): t[p + 1] += sgn * v
                if n > 0:
                    dn = occ_shift(occ, site, -1)
                    t = Y[(x, y, dn)]
                    for p, v in c.items(): t[p + 1] += sgn * n * v
        for dx, dy in NB:
            t = Y[((x[0] + dx, x[1] + dy), y, occ)]
            for p, v in c.items(): t[p] -= v
            t = Y[(x, (y[0] + dx, y[1] + dy), occ)]
            for p, v in c.items(): t[p] += v
    out = {}
    for k, c in Y.items():
        c = {p: v for p, v in c.items() if v}
        if c: out[k] = c
    return out
def norm2(X):
    # returns polynomial in sigma^2: dict power -> int
    tot = defaultdict(int)
    for (x, y, occ), c in X.items():
        w = 1
        for _, n in occ: w *= math.factorial(n)
        items = list(c.items())
        for p, v in items:
            for q, u in items:
                tot[p + q] += w * v * u
    return dict(tot)
box = [(i, j) for i in range(ell) for j in range(ell)]
if start == 'box': X = {(s, s, ()): {0: 1} for s in box}
elif start == 'site': X = {((ell // 2, ell // 2),) * 2 + ((),): {0: 1}}
moms = [norm2(X)]
for k in range(1, K + 1):
    t0 = time.time(); X = step(X); m = norm2(X); moms.append(m)
    print(k, 'states', len(X), 'm_%d poly in sigma:' % (2 * k), dict(sorted(m.items())), 'time %.1fs' % (time.time() - t0), flush=True)
import json; json.dump([{str(p): str(v) for p, v in m.items()} for m in moms], open(sys.argv[4] if len(sys.argv) > 4 else '/dev/null', 'w'))
