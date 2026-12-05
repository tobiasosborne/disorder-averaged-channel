"""Exact rational complex Schur and Ward checks on a 2-by-3 rectangle."""
from sympy import I, Matrix, Rational, eye, simplify

adjacency = Matrix(6, 6, lambda i, j: int(
    abs(i//2 - j//2) + abs(i % 2 - j % 2) == 1))
hopping = Rational(3, 5)
height = Rational(2, 7)
energy = Rational(-1, 3) + I * height
potential = [Rational(j, k) for j, k in
             ((2, 7), (-1, 4), (8, 3), (3, 11), (4, 9), (0, 3))]
matrix = Matrix.diag(*potential) - hopping * adjacency - energy * eye(6)
source = eye(6)[:, 0]
whole = matrix.inv() * source
left, right = matrix[:4, :4], matrix[4:, 4:]
left_g = left.inv()
right_g = right.inv()
coupling = -matrix[:4, 4:]
surface = left_g[2:, 2:]
mark = left_g[2:, 0]
factor = (eye(2) - hopping**2 * surface * right_g).inv()
rebuilt = hopping * right_g * factor * mark
assert all(simplify(entry) == 0 for entry in whole[4:, :] - rebuilt)
self_energy = coupling * right_g * coupling.T
core_response = (left - self_energy).inv() * source[:4, :]
absorptive = (self_energy-self_energy.conjugate().T)/(2*I)
ward = (core_response.conjugate().T * absorptive * core_response)[0] / height
residual = simplify(ward - (rebuilt.conjugate().T * rebuilt)[0])
assert residual == 0
print("Exact matching-cut vector and total escape Ward identity on the 2-by-3 patch.")
