"""Deterministic floating-point check of the graded integral on an open 2x2 square."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import factorial

import numpy as np
from scipy.special import roots_hermitenorm, roots_laguerre

# Cycle order around a genuine 2x2 patch. Site 2 is opposite site 0.
edges = ((0, 1), (1, 2), (2, 3), (3, 0))
J, sigma = 0.37, 0.45
energies = (0.35, -0.4)
heights = (3.0, 3.5)
test_potential = np.array([0.6, -0.7, 0.2, 1.0])
adj = np.zeros((4, 4))
for i, j in edges:
    adj[i, j] = adj[j, i] = 1

def direct(v):
    """Fixed-potential tests via LAPACK, independently of tensor construction."""
    mat = np.broadcast_to(-J*adj, v.shape[:-1]+(4, 4)).copy()
    mat[..., np.arange(4), np.arange(4)] = sigma*v
    identity = np.eye(4)
    rhs = np.zeros(v.shape[:-1]+(4, 1), dtype=complex)
    rhs[..., 0, 0] = 1
    cols = [np.linalg.solve(mat-(E+1j*b)*identity, rhs)[..., 0]
            for E, b in zip(energies, heights)]
    return cols[0]*cols[1].conj()

def tensor_hermite(order):
    nodes, weights = roots_hermitenorm(order)
    weights /= np.sqrt(2*np.pi)
    idx = np.array(list(product(range(order), repeat=4)))
    return np.prod(weights[idx], axis=1) @ direct(nodes[idx])

def append_mask(mask, variables):
    sign = 1
    for bit in variables:
        if mask & (1 << bit):
            return mask, 0
        sign *= (-1) ** ((mask >> (bit+1)).bit_count())
        mask |= 1 << bit
    return mask, sign

def odd_coefficients(s, landing):
    # Within each site: bar first, psi second. The four-pair Berezin
    # integral of the top monomial in this order is (-1)^4.
    terms = defaultdict(complex)
    for choices in product((False, True), repeat=8):
        mask, coeff = (0, 1) if landing is None else append_mask(0, (2*landing+1, 0))
        for use, (i, j) in zip(choices, edges+tuple((j, i) for i, j in edges)):
            if use:
                mask, sign = append_mask(mask, (2*i, 2*j+1))
                coeff *= sign*1j*s*J
        diagonal = []
        for i in range(4):
            occupied = (mask >> (2*i)) & 3
            if occupied in (1, 2):
                coeff = 0
                break
            diagonal.append(int(occupied == 0))
        # A missing complete pair can be inserted everywhere with sign +.
        if coeff:
            terms[tuple(diagonal)] += coeff
    return {key: value for key, value in terms.items() if value}

def radial_powers(s, degree):
    # Angular conservation on a cycle forces the same oriented net
    # current on the four links. Every direction pair is still retained.
    terms = defaultdict(complex)
    for net in range(-degree, degree+1):
        flows = [(max(0, net)+n, max(0, -net)+n)
                 for n in range(1+(degree-abs(net))//2)]
        weights = {(u, w): (1j*s*J)**(u+w)/(factorial(u)*factorial(w))
                   for u, w in flows}
        for path in product(flows, repeat=4):
            powers = tuple(path[i][0]+path[i-1][1] for i in range(4))
            terms[powers] += np.prod([weights[pair] for pair in path])
    return np.array(list(terms)), np.array(list(terms.values()))

def site_tables(power, order, v):
    abscissa, weight = roots_laguerre(order)
    plus, minus = [abscissa/b for b in heights]
    r = plus[:, None]-minus[None, :]
    base = np.exp(1j*(energies[0]*plus[:, None]-energies[1]*minus[None, :]))
    vplus, vminus = [(-b+1j*s*E) for s, E, b in zip((1, -1), energies, heights)]
    site_kernels = []
    for i in range(len(edges)):
        if v is None:
            # Exact Gaussian contact moments through degree 2,
            # evaluated in floating point.
            common = base*np.exp(-(sigma*r)**2/2)
            v1 = -1j*sigma*r
            v2 = 1-(sigma*r)**2
        else:
            common = base*np.exp(-1j*sigma*r*v[i])
            v1, v2 = v[i], v[i]**2
        a, c = -1j*sigma, 1j*sigma
        factors = {(0, 0): 1, (1, 0): vplus+a*v1, (0, 1): vminus+c*v1,
                   (1, 1): vplus*vminus+(vplus*c+vminus*a)*v1+a*c*v2}
        powers = np.arange(power+1)[:, None]
        site_kernels.append({
            (d, e): ((plus**powers)*weight/heights[0]) @ (common*polynomial)
                     @ ((minus**powers)*weight/heights[1]).T
            for (d,e), polynomial in factors.items()
        })
    return site_kernels

def contract(degree, laguerre_order, v, landings):
    pp, cp = radial_powers(1, degree)
    pm, cm = radial_powers(-1, degree)
    tables = site_tables(degree, laguerre_order, v)
    results = []
    for landing in landings:
        oddp, oddm = [odd_coefficients(s, landing) for s in (1, -1)]
        total = 0j
        for dp, ap in oddp.items():
            for dm, am in oddm.items():
                pair = cp[:, None]*cm[None, :]
                for i, table in enumerate(tables):
                    pair *= table[dp[i], dm[i]][pp[:, i, None], pm[None, :, i]]
                total += ap*am*np.sum(pair)
        results.append(total)
    return np.array(results)

def main():
    landings = (None, 0, 1, 2)
    fixed = np.r_[1, direct(test_potential)[:3]]
    hermite_order = 20
    averaged = np.r_[1, tensor_hermite(hermite_order)[:3]]
    for title, v, reference in [("fixed", test_potential, fixed), ("averaged", None, averaged)]:
        print(title, "direct [vacuum, return, edge, opposite]:")
        for value in reference:
            print(f"  {value:.15g}")
        for degree, order in ((6, 24), (10, 36), (14, 44)):
            approx = contract(degree, order, v, landings)
            print(f"  Taylor {degree}, Laguerre {order}: "
                  f"absolute differences {np.abs(approx-reference)}")
        print(f"  Taylor {degree}, Laguerre {order} values:")
        for value in approx:
            print(f"  {value:.15g}")
        assert np.max(np.abs(approx-reference)) < 2e-13
    d = hermite_order
    quadrature_bound = (8*factorial(d)*(2*d+1)*Fraction(3,20)**(2*d)
                        / (3*Fraction(7,2)))
    assert quadrature_bound < Fraction(1, 10**12)
    print("Direct Gauss-Hermite analytic rule error bound (ignoring roundoff):",
          float(quadrature_bound))
    print("Direct floating 12-vs-20 node differences:",
          np.abs(tensor_hermite(12)[:3]-averaged[1:]))

if __name__ == "__main__":
    main()
