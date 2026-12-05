"""Finite exact identity checks for REVIEW37; no chain asymptotics inferred."""
from itertools import product
from sympy import Matrix, Rational as Q, zeros, eye

# Manufacture an eigenvector at E=0 on sites -2,...,5. Delete n=3.
sites = list(range(-2, 6))
u = dict(zip(sites, [2, -3, 5, 1, -2, 4, 3, 7]))
h = Q(2, 3)
v = {i: h * (u.get(i-1, 0) + u.get(i+1, 0)) / u[i] for i in sites}
ham = Matrix([[v[i] if i == j else -h if abs(i-j) == 1 else 0
               for j in sites] for i in sites])
assert ham * Matrix(list(u.values())) == zeros(len(sites), 1)
keep = [i for i in sites if i != 3]
indices = [sites.index(i) for i in keep]
deleted = ham.extract(indices, indices)
left = deleted[:2, :2].inv()
right = deleted[-2:, -2:].inv()
edge = Matrix([0, 1])
for k in range(len(keep)):
    f = eye(len(keep))[:, k]
    # Particular solution on the segment with starting value zero.
    w = {0: 0, 1: -(left * f[:2, :])[1] - f[2]/h}
    for i in (1, 2):
        w[i+1] = v[i]/h*w[i] - w[i-1] - f[i+2]/h
    multiplier = -w[3]/u[3]
    segment = Matrix([w[i] + multiplier*u[i] for i in range(3)])
    sol = (left*(f[:2, :] + h*segment[0]*edge)).col_join(segment)
    sol = sol.col_join(right*f[-2:, :])
    assert deleted*sol == f
print("Exact deleted-resolvent reconstruction on every forcing basis vector passed.")

def last_increase(seq):
    height = high = 0
    for inc in seq[:-1]:
        height += inc
        high = max(high, height)
    return max(0, height + seq[-1] - high)

tested = 0
for length in range(1, 8):
    for seq in product((-2, 0, 1), repeat=length):
        assert sum(last_increase(seq[i:]+seq[:i]) for i in range(length)) == max(0, sum(seq))
        tested += 1
print(f"Exact cyclic last-increase identity passed on {tested} blocks, including ties.")

# Check the worst algebraic powers of the mesh, cap and deep discard.
assert 200 + 100 - Q(9800, 8) == -925
assert 100 - Q(9800, 4) == -2350
assert 100 + 50 - 4999 == -4849
assert Q(3, 2) + 45 + 6*12 - 300 == -Q(363, 2)
assert 2 + 62 - 300 == -236
assert -5 + Q(3, 2) == -Q(7, 2)
print("Exact exponent checks passed.")
