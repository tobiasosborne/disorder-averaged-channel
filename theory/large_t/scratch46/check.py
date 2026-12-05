"""Small deterministic checks and table arithmetic for Report 46."""
import math
from fractions import Fraction
from itertools import product

import numpy as np
from numpy.polynomial.hermite_e import hermegauss


def patch_rows():
    rows = ((7, 28, Fraction(75, 100), Fraction(42, 10)),
            (70, 167, Fraction(43, 100), Fraction(50, 10)),
            (700, 1456, Fraction(22, 100), Fraction(58, 10)))
    for time, radius, tilt, max_bound in rows:
        sites = (2 * radius + 1)**2
        # The sinh series through degree 17, with a geometric tail bound.
        partial = 2 * sum(tilt**k / math.factorial(k) for k in range(1, 18, 2))
        tail = 2 * tilt**19 / math.factorial(19) / (1 - tilt**2 / (20*21))
        exponent = tilt * radius - (partial + tail) * time
        assert exponent > 0
        exp_lower = sum(exponent**k / math.factorial(k) for k in range(61))
        assert partial * exp_lower > 16 * 400  # verifies (17a) < 1/400
        assert sum((max_bound**2/2)**k / math.factorial(k)
                   for k in range(61)) > 2 * sites
        steps = math.ceil(8 * Fraction(2309, 1000) * time**2 *
                          max_bound * 400)
        coarse = round(Fraction(2309, 1000) * time)
        bits = math.log2(math.comb(coarse + sites - 1, coarse))
        fine_bits = (sum(math.log2((steps + j) / j)
                         for j in range(1, sites)) + 2 * math.log2(sites))
        print(time, radius, sites, steps, f"{bits:.2f}", f"{fine_bits:.1f}",
              (2*radius+1)*(2*radius+2))


def signed_grid_count():
    for sites in (2, 3, 4):
        for units in range(5):
            direct = sum(sum(x) == 0 and sum(max(v, 0) for v in x) <= units
                         for x in product(range(-units, units+1), repeat=sites))
            formula = 1 + sum(
                math.comb(sites, p) * math.comb(sites-p, q) *
                math.comb(k-1, p-1) * math.comb(k-1, q-1)
                for k in range(1, units+1)
                for p in range(1, min(k, sites-1)+1)
                for q in range(1, min(k, sites-p)+1))
            assert direct == formula
    print("Signed grid count checked exhaustively for N=2,3,4 and m=0,...,4.")


def plaquette(q):
    # Gaussian quadrature, no random numbers. Compare q across runs.
    g, w = hermegauss(q)
    w /= math.sqrt(2*math.pi)
    j = np.indices((q,)*4).reshape(4, -1).T
    adj = np.array([[0,1,1,0],[1,0,0,1],[1,0,0,1],[0,1,1,0]])
    h = np.broadcast_to(-adj, (len(j),4,4)).astype(float).copy()
    h[:,range(4),range(4)] = 2.309 * g[j]
    lam, u = np.linalg.eigh(h)
    weights = np.prod(np.sqrt(w[j]), axis=1)
    for t in (0.25, 1, 3, 7):
        psi = np.einsum("...ik,...k->...i", u, np.exp(-1j*t*lam) * u[:,0,:])
        pair = psi[:,:,None] * psi[:,None,:].conj()
        pair = (pair * weights[:,None,None]).reshape((q,)*4+(16,))
        stats = []
        for site in (0, 3):
            block = np.moveaxis(pair, site, 0).reshape(q, -1)
            s = np.linalg.svd(block, compute_uv=False)**2
            stats.append((int(np.sum(np.cumsum(s) < 1-1e-3)+1), float(1-s[0])))
        print(q, t, *[(k, round(err, 8)) for k, err in stats])


if __name__ == "__main__":
    signed_grid_count()
    patch_rows()
    for q in (8, 12, 16):
        plaquette(q)
