"""Exact register-level identities for REPORT29, with no sampling."""
import sympy as sp

p, variable = sp.symbols("p x", real=True)
trace_map = sp.zeros(9, 16)
for k in range(4):
    for l in range(4):
        if k < 3 and l < 3:
            trace_map[3 * k + l, 4 * k + l] = sp.sqrt((3 - k) * (3 - l)) / 3
        if k > 0 and l > 0:
            trace_map[3 * (k - 1) + l - 1, 4 * k + l] = sp.sqrt(k * l) / 3

gram = trace_map * trace_map.T
expected = (variable - sp.Rational(4, 3)) * (variable - sp.Rational(10, 9))**3 * (variable - sp.Rational(2, 3))**5
assert sp.expand(gram.charpoly().as_expr(variable) - expected) == 0

upper = sp.Rational(1, 2) - 9 * p / 4
lower = 3 * p / 4
extension = sp.diag(upper, lower, lower, upper)
for k in (0, 1):
    extension[k, k + 2] = extension[k + 2, k] = sp.sqrt(3) * p / 4
core = (trace_map * extension.reshape(16, 1)).reshape(3, 3)
target = sp.diag((1 - 4 * p) / 2, p, (1 - 4 * p) / 2)
target[0, 2] = target[2, 0] = p / 2
assert sp.simplify(core - target) == sp.zeros(3)
assert sp.simplify(sp.trace(core) + 3 * p - 1) == 0

# Isometries with the Bell pair in factors (R,B) or (R,B').
first, second = sp.zeros(8, 2), sp.zeros(8, 2)
swap_last, swap_core = sp.zeros(8), sp.zeros(8)
for i in range(2):
    for j in range(2):
        for k in range(2):
            pos = 4 * i + 2 * j + k
            swap_last[4 * i + 2 * k + j, pos] = 1
            swap_core[4 * k + 2 * j + i, pos] = 1
            if i == j:
                first[pos, k] = 1 / sp.sqrt(2)
            if i == k:
                second[pos, j] = 1 / sp.sqrt(2)
assert first == swap_last * second
assert first.T * second == sp.eye(2) / 2
average = (first * first.T + second * second.T) / 2
assert average.eigenvals() == {sp.Rational(3, 4): 2, sp.Rational(1, 4): 2, 0: 4}
assert first.T * (sp.eye(8) + swap_core) * first / 2 == 3 * sp.eye(2) / 4
assert (2 * average - sp.eye(8)).eigenvals()[sp.Rational(1, 2)] == 2

print("Verified the core extension, trace singular values, and Bell support spectra.")

# Coherently tilted Bell test. Core labels 0,1 and exterior labels 2,3.
from itertools import permutations

alpha, beta = sp.symbols("alpha beta", real=True)
def index(r, b, c):
    return 16 * r + 4 * b + c

kernel = sp.zeros(32)
exchange = sp.zeros(32)
insert = sp.zeros(32, 4)
for r in range(2):
    for b in range(4):
        for c in range(4):
            col = index(r, b, c)
            exchange[index(r, c, b), col] = 1
            if b < 2 and c < 2:
                orbit = list(permutations((r, b, c)))
            elif b < 2:
                orbit = [(r, b, c), (b, r, c)]
            elif c < 2:
                orbit = [(r, b, c), (c, b, r)]
            else:
                orbit = [(r, b, c)]
            for indices in orbit:
                kernel[index(*indices), col] += sp.Rational(1, len(orbit))
            if b == r:
                insert[col, c] = alpha / sp.sqrt(2)
            elif b == r + 2:
                insert[col, c] = beta / sp.sqrt(2)

for sign in (1, -1):
    reduced = insert.T * kernel * (sp.eye(32) + sign * exchange) * insert / 2
    core_diag = 3 * beta**2 / 8 + (2 * alpha**2 / 3 if sign == 1 else 0)
    tail_diag = alpha**2 / 2 + (2 + sign) * beta**2 / 4
    coupling = sign * alpha * beta / 4
    target = sp.Matrix([[core_diag, coupling], [coupling, tail_diag]])
    assert sp.simplify(reduced - sp.kronecker_product(target, sp.eye(2))) == sp.zeros(4)
print("Verified both swap sectors of the coherent core-row Bell test.")
