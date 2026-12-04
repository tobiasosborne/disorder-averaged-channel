"""Deterministic formula checks only. The dimer is not a lattice proxy."""
from math import cos, exp, pi, sin, sqrt

from scipy.integrate import quad


SIGMA = 2.309


def transfer(time, hopping):
    def integrand(gap):
        energy = sqrt(hopping**2 + gap**2 / 4)
        density = exp(-gap**2 / (4 * SIGMA**2)) / (2 * SIGMA * sqrt(pi))
        return density * (hopping * sin(time * energy) / energy) ** 2

    return quad(integrand, -40, 40, epsabs=1e-11, epsrel=1e-11)[0]


for time, orders in [(1.5, (8, 16, 32)), (3.0, (16, 32, 64, 128))]:
    variance = (SIGMA * time) ** 2
    static = transfer(time, 1)
    reduced = [transfer(time, exp(-variance / (pi**2 * order))) for order in orders]
    print(f't={time:g} b={variance:.9f} static={static:.6f}')
    print('reduced - ' + ', '.join(f'N={order} {value:.6f}' for order, value in zip(orders, reduced)))


def direct_tail(start, end, order):
    # Sum enough terms to resolve the constant for separated jumps.
    return sum(
        4 * (sin(pi * index * end) - sin(pi * index * start)) ** 2 / (pi * index) ** 2
        for index in range(order + 1, 200_001)
    )


for order in (16, 64, 256):
    fixed = direct_tail(0.25, 0.5, order)
    close = direct_tail(0.25, 0.25 + 1 / order**2, order)
    print(f'N={order} fixed ratio={fixed * pi**2 * order / 4:.5f} close ratio={close * pi**2 * order / 4:.5f}')

print(f'B_2,2 threshold at a=0: {8 * sqrt(2*pi) / 3**0.25:.8f}')
print(f'I(0) closed form: {6 - 8/pi:.9f}')
print(f'log coefficient: {12/(8*pi):.9f}')
