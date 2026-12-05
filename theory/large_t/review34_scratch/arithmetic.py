"""Exact checks of power counting, stencil moments, and Schur tail bounds."""
from fractions import Fraction as Q
from math import factorial

distance_power = 10000
mesh_power = 200
walk_length_power = distance_power - mesh_power
mesh_variation = mesh_power + mesh_power // 2 - Q(walk_length_power, 8)
mesh_density = mesh_power // 2 - Q(walk_length_power, 4)
oscillation = -mesh_power + 4 * 20
assert (mesh_variation, mesh_density, oscillation) == (-925, -2350, -120)
assert 1 - distance_power // 2 == -4999
assert 4 - distance_power == -9996
assert Q(3, 2) + 45 + 72 - 300 == -Q(363, 2)
assert Q(1, distance_power * 2) == Q(1, 20000)
assert 35 * 20 * 100 == 70000

stencil = [Q(-205, 72), Q(8, 5), Q(-1, 5), Q(8, 315), Q(-1, 560)]
for degree in range(10):
    moment = sum(stencil[abs(j)] * j**degree for j in range(-4, 5))
    assert moment == (2 if degree == 2 else 0)

for dimension, lam_min, tolerance in [(6, Q(17, 10), Q(1, 10**12)), (9, Q(22, 10), Q(1, 10**22))]:
    block_bound = 10 * Q(19, 100)**(2 * dimension) / factorial(2 * dimension)
    matrix_error = 100 * block_bound / (lam_min * (lam_min - block_bound))
    scalar_error = matrix_error * (1 + 7 / (lam_min - Q(23, 100)))**2
    assert scalar_error < tolerance
    if dimension == 9:
        assert matrix_error < Q(1, 10**24)
print("Power counting, stencil moments, and Schur tail thresholds verified exactly.")
