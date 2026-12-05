"""Exact symbolic checks for Report 40. Run from the project root."""

import sympy as sp

x, y, z = sp.symbols("x y z", real=True)
a, b, j, e, f = sp.symbols("a b j e f", real=True)


def gaussian_mean(polynomial):
    total = 0
    for powers, coefficient in sp.Poly(polynomial, x, y, z).terms():
        if all(power % 2 == 0 for power in powers):
            total += coefficient * sp.prod(sp.factorial2(power - 1) for power in powers)
    return total


g1, g2 = x - y, y - z
variance = gaussian_mean((g1**2 - 2) ** 2)
covariance = gaussian_mean((g1**2 - 2) * (g2**2 - 2))
assert (variance, covariance) == (8, 2)
v = sp.symbols("v", real=True)
cosine_average = (2 / sp.pi) * sp.integrate(4 * sp.sin(v) ** 2 - 1, (v, 0, sp.pi / 4))
static = variance / 2 + 2 * covariance * cosine_average
assert sp.simplify(static - (6 - 8 / sp.pi)) == 0
tail = (variance + 2 * covariance) / (8 * sp.pi)
assert tail == 3 / (2 * sp.pi)
print("Static coefficient and heat-tail amplitude:", sp.simplify(static), tail)

# Check the regular two-site resultant reduction on a triangle.
matrix = sp.Matrix([[x, -j, -j], [-j, y, -j], [-j, -j, z]])
energy = sp.symbols("energy")
det = matrix.charpoly(energy).as_expr()
first, second = det.subs(energy, e), det.subs(energy, f)
assert sp.degree(first, x) == sp.degree(first, y) == 1
resultant = sp.resultant(first, second, y)
assert sp.degree(resultant, x) == 2
# At a crossed edge x-u with a common neighbor of either sign,
# the eliminated criticality polynomial remains monic in r_u.
r, s = sp.symbols("r s")
for neighbor_crosses_root in (0, 1):
    root_sum = r + neighbor_crosses_root * s
    second_sum = 1 + (1 - neighbor_crosses_root) * s
    assert sp.Poly(r * root_sum - second_sum, r).LC() == 1
print("Triangle resultant degree and crossed-edge leading coefficient:", 2, 1)

# Exact clean torus gap squares at the external wave vector (pi/2, 0).
gaps = [2 * j * (sp.cos(i * sp.pi / 2) - sp.cos((i - 1) * sp.pi / 2)) for i in range(4)]
assert all(sp.expand(gap**2) == 4 * j**2 for gap in gaps)
abel = sum(a**2 / (a**2 + gap**2) for gap in gaps) / 4
assert sp.simplify(1 / abel - 1 - 4 * j**2 / a**2) == 0
print("Torus inverse Abel excess:", sp.simplify(1 / abel - 1))

# Exponential generating functions for the summed hopping orders.
u = sp.symbols("u", positive=True)
order_generator = lambda fun: u * sp.diff(fun, u)
moment = order_generator(order_generator(sp.exp(u)))
assert sp.simplify(moment - (u + u**2) * sp.exp(u)) == 0
one_time_removed = u * sp.diff(sp.exp(u), u)
assert one_time_removed == u * sp.exp(u)
print("Time-integrated order factors:", sp.factor(moment), one_time_removed)
