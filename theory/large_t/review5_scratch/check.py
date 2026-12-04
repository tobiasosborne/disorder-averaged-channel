"""Reproduce the exact slice and numerical checks in REVIEW5.md."""

from math import ceil, factorial

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.special import j0, roots_legendre


def exact_slices():
    """Split the central-height integral where its affine limits change."""
    t, b = sp.symbols("t b", real=True)
    print("Exact volume pieces and derivatives through order three")
    for d in (2, 3, 4):
        pieces = [sp.S.Zero]
        for knot in range(d - 1):
            probe = sp.Rational(2 * knot + 1, 2)
            # The d=3 outer variable has no extra lower constraint.
            lower_branches = (0, b - 1) if d == 4 else (0,)
            candidates = [0, 1, t - 1, t, t + 1, (t + 1) / 2, 2]
            edges = sorted(map(sp.sympify, candidates), key=lambda x: x.subs(t, probe))
            total = 0
            if d == 2:
                total = t
            else:
                for left, right in zip(edges, edges[1:]):
                    site = {t: probe, b: (left + right).subs(t, probe) / 2}
                    if site[b] <= 0 or (d == 3 and site[b] > 1):
                        continue
                    upper = min(map(sp.sympify, (1, t - b)), key=lambda x: x.subs(site))
                    lower = max(map(sp.sympify, lower_branches), key=lambda x: x.subs(site))
                    span = upper - lower
                    if span.subs(site) > 0:
                        total += sp.integrate(span ** (d - 2), (b, left, right))
            pieces.append(sp.factor(total))
        pieces.append(sp.sympify(pieces[-1]).subs(t, d - 1))
        print(f"d={d} pieces={pieces}")
        for knot in range(d):
            print(knot, [
                [sp.diff(piece, t, order).subs(t, knot) for order in range(4)]
                for piece in pieces[knot:knot + 2]
            ])
        k = 2 ** (d - 1) * sp.pi / ((2 * sp.pi) ** sp.Rational(d, 2) * sp.sqrt(d + 1))
        print(f"plateau coefficient {sp.N(k * pieces[-1], 16)}")


def evaluate_h(a, order):
    """Integrate the Bessel product by a tensor rule in s and v."""
    nodes, weights = roots_legendre(order)
    nodes = (nodes + 1) / 2
    weights = weights / 2
    sqrt_v = np.sqrt(nodes)
    sqrt_one_minus_v = np.sqrt(1 - nodes)
    b = 2 * a * np.sqrt(nodes * (1 - nodes))
    inner = np.empty(order)
    for start in range(0, order, 128):
        stop = start + 128
        scale = b[start:stop, None]
        product = j0(scale * sqrt_v) * j0(scale * sqrt_one_minus_v)
        inner[start:stop] = np.square(product) @ weights
    return 2 * np.pi * a ** 2 / np.sqrt(3) * np.dot(weights * (1 - nodes), inner)


def numerical_checks():
    print("\n  a     H(a), first/second rule         H(a)-log(a)/sqrt(3)    doubling slope")
    previous_a = previous_h = None
    for a in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024):
        order = max(96, ceil(2.5 * a))
        first = evaluate_h(a, order)
        second = evaluate_h(a, order + max(48, ceil(0.5 * a)))
        difference = second - np.log(a) / np.sqrt(3)
        slope = (second - previous_h) / np.log(a / previous_a) if previous_a else np.nan
        print(f"{a:4d}  {first:16.11f}  {second:16.11f}  {difference:16.11f}  {slope:16.11f}")
        previous_a, previous_h = a, second

    mp.mp.dps = 60
    d = 11
    b_d = mp.root(mp.mpf(factorial(d)) / 2, d)
    print("\nb_11 =", mp.nstr(b_d, 22))
    for a in (2, 4, 8, 16, 64, 1024):
        bound = (a / b_d) ** (2 * d) / (2 * d + 1) if a <= b_d else 1 - (2 * d * b_d) / ((2 * d + 1) * a)
        print(a, mp.nstr(bound, 22))
    h = 1 / mp.mpf("2.309")
    e0 = 5 + mp.mpf("7.2") * h
    rho = lambda x: mp.exp(-x ** 2 / 2) / mp.sqrt(2 * mp.pi)
    q = 4 / (mp.mpf(".96") * mp.mpf("7.2") ** mp.mpf(".75"))
    p_lower = mp.mpf(".1") * rho(e0 + mp.mpf(".42"))
    p = mp.quad(rho, [e0 + mp.mpf(".32"), e0 + mp.mpf(".42")])
    variance = 4 * h ** 2
    b = mp.mpf(".32") ** 2 / (variance + mp.mpf(".32") ** 2) - variance / mp.mpf("9.58") ** 2
    allowance = 10 * rho(0) * q ** 901 / (1 - q)
    rounded_allowance = 10 * rho(0) * mp.mpf(".948") ** 901 / mp.mpf(".052")
    rounded_pb_half = mp.mpf("5.89e-18") * mp.mpf(".1119") / 2
    rounded_return_correction = mp.mpf("5.89e-18") * mp.mpf(".1119") ** 2 / (8 * 1801 ** 2)
    for name in ("e0", "q", "p_lower", "p", "b", "allowance", "rounded_allowance",
                 "rounded_pb_half", "rounded_return_correction"):
        print(f"{name} = {mp.nstr(locals()[name], 22)}")
    old_m = mp.mpf(".75") * mp.quad(rho, [5 + 16 * h, 6 + 16 * h])
    old_q = 4 / (mp.mpf(".96") * 12 ** mp.mpf(".75"))
    old_tail = (1 + 8 * h) * rho(0) * old_q ** 178 / (1 - old_q)
    old_return = old_m ** 2 / (4 * 355 ** 2)
    one_cut = mp.mpf(441) ** mp.mpf(".75") * h / mp.sqrt(2 * mp.pi)
    for name in ("old_m", "old_tail", "old_return", "one_cut"):
        print(f"{name} = {mp.nstr(locals()[name], 22)}")


if __name__ == "__main__":
    exact_slices()
    numerical_checks()
