"""Independent exact checks of the marked transform and companion transfer."""
from itertools import product

from sympy import I, Matrix, Rational as Q, diag, eye, simplify, symbols, zeros


def chain(diagonal, hopping):
    matrix = diag(*diagonal)
    for i in range(len(diagonal) - 1):
        matrix[i, i + 1] = matrix[i + 1, i] = -hopping
    return matrix


h, energy = Q(3, 7), Q(-2, 9)
left = chain([Q(4, 3), Q(-2, 5)], h)
right = chain([Q(6, 5), Q(-3, 11)], h)
wl = h * (left - energy * eye(2)).inv()[:, 1]
wr = h * (right - energy * eye(2)).inv()[:, 0]
al, ar = h * wl[1], h * wr[0]
x = symbols("x1:5", nonzero=True)
v = Matrix([energy + al + h*x[0], *(
    energy + h/x[i-1] + h*x[i] for i in range(1, len(x))
), energy + ar + h/x[-1]])
assert v[:-1, :].jacobian(x).det() == h**4
values = dict(zip(x, [Q(-3, 2), Q(4, 5), Q(7, 3), Q(-2, 9)]))
path = [Q(1)]
for ratio in x:
    path.append(path[-1] * values[ratio])
full = chain([*left.diagonal(), *v.subs(values), *right.diagonal()], h)
u = Matrix([*wl, *path, *(path[-1] * wr)])
assert (full - energy*eye(len(u))) * u == zeros(len(u), 1)
total = u.dot(u)
detuning = symbols("detuning")
pencil = full - (energy + detuning) * eye(len(u))
landing = 2 + len(x)
left_deleted = pencil.minor_submatrix(landing, landing)
# The implicit last-site spectral Jacobian d(v_n)/dE.
slope = -pencil.det(method="domain-ge").diff(detuning).subs(detuning, 0)
slope /= left_deleted.subs(detuning, 0).det()
assert slope == total / path[-1]**2
assert slope*(path[-1]/total)**2 == 1/total
assert (1/abs(path[-1]))*(abs(path[-1])/total) == 1/total

# Determinant-one frames along the path and forward forcing.
frames = []
for current, previous in zip(path[1:], path):
    norm_sq = current**2 + previous**2
    frames.append(Matrix([[current, -previous/norm_sq], [previous, current/norm_sq]]))
shears = Q(0)
transfer = eye(2)
for i in range(1, len(x)):
    a = Matrix([[(v[i].subs(values)-energy)/h, -1], [1, 0]])
    shear = frames[i].inv()*a*frames[i-1]
    assert shear == Matrix([[1, shear[0, 1]], [0, 1]])
    shears += shear[0, 1]
    transfer = a*transfer
assert frames[-1].inv()*transfer*frames[0] == Matrix([[1, shears], [0, 1]])

# Contour-free check of the angular swap and every possible cyclic cut in an
# integer family, including nonzero net displacement and tied maxima.
swap = Matrix([[0, 1], [1, 0]])
a = Matrix([[symbols("a"), -1], [1, 0]])
assert swap*a*swap == a.inv()
cyclic_count = 0
for steps in product(range(-2, 3), repeat=5):
    if abs(sum(steps)) > 1:
        continue
    heights = [sum(steps[:j]) for j in range(len(steps))]
    pivot = heights.index(max(heights))
    rotation = steps[pivot:] + steps[:pivot]
    assert max(sum(rotation[:j]) for j in range(len(steps)+1)) <= 1
    assert rotation[0] <= 1 and rotation[-1] >= -2
    cyclic_count += 1

# Small complex absorption check, independent of the author's cofactor test.
real_prefix = chain([Q(-2, 7), Q(4, 5), Q(1, 9), Q(-2, 11)], h)
a_prefix = real_prefix - I*diag(Q(1, 4), Q(1, 5), Q(1, 5), Q(1, 5))
det_abs_sq = lambda m: simplify(m.det()*m.det().conjugate())
for i in range(4):
    augmented = a_prefix.copy()
    augmented[i, i] -= I*Q(2, 9)
    assert det_abs_sq(augmented) >= det_abs_sq(a_prefix)
assert det_abs_sq(a_prefix) >= det_abs_sq(real_prefix)
print(f"Marked Jacobians and normalization, frame product, {cyclic_count} cyclic cuts, and absorption passed.")
