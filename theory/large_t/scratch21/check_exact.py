"""Exact finite-rectangle checks for REPORT21. No disorder sampling."""
import sympy as sp

W = 2
columns = 6
h = sp.Rational(2, 5)
energy = sp.Rational(-3, 11)
adj = sp.Matrix([[0, 1], [1, 0]])
eye = sp.eye(W)
diagonals = [
    sp.diag(*(sp.Rational(3 * j * j - 2 * a * j + a + 1, 9) for a in range(W)))
    - h * adj
    for j in range(columns)
]
ham = sp.diag(*diagonals)
for j in range(columns - 1):
    ham[2*j:2*j+2, 2*j+2:2*j+4] = -h * eye
    ham[2*j+2:2*j+4, 2*j:2*j+2] = -h * eye


def real_and_imaginary_recursions(z):
    surface = sp.zeros(W)
    gram = sp.zeros(W)
    tagged = sp.zeros(W)
    identity_checks = 0
    for j in reversed(range(columns)):
        surface = ((diagonals[j] - z * eye) / h - surface).inv().applyfunc(sp.cancel)
        gram = (surface.H * (eye + gram) * surface).applyfunc(sp.cancel)
        tagged = gram if j >= 3 else (surface.H * tagged * surface).applyfunc(sp.cancel)
        tail = ham[2*j:, 2*j:]
        column = h * (tail - z * sp.eye(tail.rows)).inv()[:, :W]
        tagged_part = column[max(0, 2*(3-j)):, :]
        assert (column[:W, :] - surface).applyfunc(sp.cancel) == sp.zeros(W)
        assert (column.H * column - gram).applyfunc(sp.cancel) == sp.zeros(W)
        assert (tagged_part.H * tagged_part - tagged).applyfunc(sp.cancel) == sp.zeros(W)
        if sp.im(z):
            diff = (surface - surface.H) / (2 * sp.I) - sp.im(z) * gram / h
            assert diff.applyfunc(sp.cancel) == sp.zeros(W)
        identity_checks += 1
    return identity_checks


def check_ports():
    first = 0
    last = ham.rows - 1
    others = [i for i in range(ham.rows) if i not in (first, last)]
    endpoints = [first, last]
    bare = ham - energy * sp.eye(ham.rows)
    cross = bare.extract(others, endpoints)
    reduced = bare.extract(endpoints, endpoints) - cross.T * bare.extract(others, others).inv() * cross
    onsite_l = diagonals[0][0, 0]
    onsite_r = diagonals[-1][1, 1]
    left = onsite_l - reduced[0, 0]
    right = onsite_r - reduced[1, 1]
    coupling = -reduced[0, 1]
    port = sp.Matrix([[-left/coupling, h/coupling],
                      [(left*right/coupling-coupling)/h, -right/coupling]])
    assert port.det() == 1
    transfer = sp.eye(2 * W)
    for diagonal in diagonals[1:-1]:
        step = ((diagonal - energy * eye) / h).row_join(-eye).col_join(eye.row_join(sp.zeros(W)))
        transfer = step * transfer
    left_p = (diagonals[0] - sp.diag(onsite_l, 0) - energy * eye) / h
    right_p = (diagonals[-1] - sp.diag(0, onsite_r) - energy * eye) / h
    for s, p in ((1, 0), (0, 1), (2, -3)):
        right_s, right_p_momentum = port * sp.Matrix([s, p])
        all_values = sp.zeros(ham.rows, 1)
        all_values[first], all_values[last] = s, right_s
        solved = -bare.extract(others, others).inv() * cross * sp.Matrix([s, right_s])
        for site, value in zip(others, solved):
            all_values[site] = value
        initial = all_values[0:W, :]
        following = all_values[W:2*W, :]
        terminal = all_values[-W:, :]
        before = all_values[-2*W:-W, :]
        assert following == left_p * initial + sp.Matrix([p, 0])
        assert before == right_p * terminal - sp.Matrix([0, right_p_momentum])
        assert transfer * following.col_join(initial) == terminal.col_join(before)


def check_gap():
    n = 5
    transverse_shift = sp.Rational(1, 20)
    s = sp.sqrt(h*h + transverse_shift*transverse_shift)
    transverse = sp.Matrix([[transverse_shift, -h], [-h, -transverse_shift]])
    chain = sp.zeros(n)
    for i in range(n-1):
        chain[i, i+1] = chain[i+1, i] = -h
    ladder = sp.kronecker_product(chain, sp.eye(2)) + sp.kronecker_product(sp.eye(n), transverse)
    for index, sign in ((2, 1), (4, -1)):
        horizontal = sp.Matrix([sp.sin(index*sp.pi*j/(n+1)) for j in range(1, n+1)])
        vertical = sp.Matrix([h, transverse_shift-sign*s])
        v = sp.kronecker_product(horizontal, vertical)
        assert (ladder*v - sign*(s-h)*v).applyfunc(sp.simplify) == sp.zeros(2*n, 1)
    assert sp.simplify(2*(s-h) - 2*transverse_shift**2/(s+h)) == 0


if __name__ == "__main__":
    counts = [real_and_imaginary_recursions(z) for z in (energy, energy+sp.I/3)]
    check_ports()
    check_gap()
    print(f"Surface, norm and tail identities at {sum(counts)} prefixes; "
          "three real port inputs and both ladder levels verified exactly.")
