from fractions import Fraction
from math import comb
from pathlib import Path

import mpmath as mp
import numpy as np


mp.mp.dps = 65


def bridge_range_cdf(z):
    return 1 + 2 * mp.fsum(
        (1 - 4 * (j * z) ** 2) * mp.exp(-2 * (j * z) ** 2)
        for j in range(1, 21)
    )


median = mp.findroot(lambda z: bridge_range_cdf(z) - mp.mpf('0.5'), (1.1, 1.4))
print('range median', mp.nstr(median, 29))
print('xi at half height', mp.nstr(2 * median / mp.sqrt(3), 29))
print('F at rounded xi', mp.nstr(bridge_range_cdf(mp.sqrt(3) * mp.mpf('1.41276') / 2), 25))
axial = mp.sqrt(3 * mp.pi / 8)
base = mp.sqrt(8 / mp.pi)
print('axial prefactor, square prefactor, base', *(mp.nstr(x, 24) for x in (axial, 4 * axial, base)))
for d in (4, 12, 24, 48, 96):
    # f_d(0) for the sum of d uniforms on [-1,1].
    density = Fraction(sum((-1) ** j * comb(d, j) * (d - 2 * j) ** (d - 1)
                           for j in range(d // 2 + 1)), 2 ** d * int(mp.factorial(d - 1)))
    volume = mp.mpf(density.numerator) / density.denominator * 2 ** d / d
    coefficient = 2 ** (d - 1) * mp.pi * volume / ((2 * mp.pi) ** (mp.mpf(d) / 2) * mp.sqrt(d + 1))
    ratio = coefficient / (axial * base ** d / d ** 2)
    print('plateau ratio and d*(ratio-1)', d, mp.nstr(ratio, 14), mp.nstr(d * (ratio - 1), 14))


def path_count(length, target):
    visited = {(0, 0)}

    def visit(x, y, remaining):
        if abs(target[0] - x) + abs(target[1] - y) > remaining:
            return 0
        if remaining == 0:
            return int((x, y) == target)
        count = 0
        for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if neighbor not in visited:
                visited.add(neighbor)
                count += visit(*neighbor, remaining - 1)
                visited.remove(neighbor)
        return count

    return visit(0, 0, length)


for d in range(1, 9):
    detours = path_count(d + 2, (d, 0))
    shell = {(x, sy * (d - abs(x))) for x in range(-d, d + 1) for sy in (-1, 1)}
    counts = {x: path_count(d, x) for x in shell}
    assert detours == d * (d + 1)
    assert all(count == comb(d, abs(x[0])) for x, count in counts.items())
    assert sum(counts.values()) == 4 * (2 ** d - 1)
    print('path counts (d, detours, shortest to shell)', d, detours, sum(counts.values()))

# Read saved diagnostics only. No sampling, diagonalization, or bootstrap.
archive = Path(__file__).resolve().parents[1] / 'scratch7'
residuals = []
for path in sorted(archive.glob('s*_d*_w*.npz')):
    with np.load(path) as data:
        residuals.append(float(data['err']))
        if path.name == 's21_d18_w3.npz':
            weights = data['pairs'][:, 1, :].ravel()
            ess = weights.sum() ** 2 / (weights @ weights)
            print('archived d=18 sample size, ESS, largest weight fraction',
                  weights.size, ess, weights.max() / weights.sum())
print('archived cells and maximum weighted sum-rule residual', len(residuals), max(residuals))
