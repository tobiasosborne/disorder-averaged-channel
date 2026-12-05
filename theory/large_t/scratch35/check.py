"""Exact identity checks for REPORT35. No random variables are sampled."""
from sympy import Matrix, Rational as R, diag, eye, prod, symbols

h = R(2, 5)
energy = R(2, 9)


def detuning(sites, values):
    return Matrix([
        [values[x] - energy if x == y else
         -h if abs(x[0] - y[0]) + abs(x[1] - y[1]) == 1 else 0
         for y in sites] for x in sites
    ])


def injection(sites, port):
    return Matrix([h if abs(x - port[0]) + abs(y - port[1]) == 1
                   else 0 for x, y in sites])


def check_resonant_seam(n):
    # For n=2 and n=3, 1 + 2*cos(pi/n) is n-1 exactly.
    sites = [(x, y) for x in range(2*n) for y in range(2)]
    values = {s: energy + (n-1)*h if s[0] < n-1 else energy - (n-1)*h
              for s in sites}
    seam = [(x, y) for x in (n-1, n) for y in range(2)]
    values.update(zip(seam, [R(1, 7), R(-3, 5), R(9, 13), R(2, 3)]))
    for row in (0, 1):
        ports = [(n-1, row), (n, row)]
        deleted = [s for s in sites if s not in ports]
        operator = detuning(deleted, values)
        left_border, right_border = (injection(deleted, port) for port in ports)
        g = h + (left_border.T * operator.inv() * right_border)[0]
        assert g == 0
        determinants = []
        for port, exterior, far in [
                (ports[0], lambda x: x < n-1, (0, row)),
                (ports[1], lambda x: x > n, (2*n-1, row))]:
            block = [s for s in sites if exterior(s[0])]
            other_port = (port[0], 1-row)
            side = block + [other_port]
            slab = detuning(block, values)
            kernel, = slab.nullspace()
            corner = min(block, key=lambda s:
                         abs(s[0]-other_port[0]) + abs(s[1]-other_port[1]))
            corner_weight = kernel[block.index(corner)]**2 / kernel.dot(kernel)
            nonzero_product = prod(ev**multiplicity for ev, multiplicity
                                   in slab.eigenvals().items() if ev != 0)
            side_matrix = detuning(side, values)
            determinants.append(side_matrix.det())
            assert determinants[-1] == -h**2 * corner_weight * nonzero_product
            changed = dict(values)
            changed[other_port] += 1
            near = injection(side, port)
            response_change = (detuning(side, changed).inv() - side_matrix.inv()) * near
            assert abs(response_change[side.index(far)]) == 1 / h
        assert operator.det() == prod(determinants)


def check_column():
    # Three-row, five-column patch. Evaluate the Schur determinant at four
    # rational common shifts, which identifies both polynomials of degree 3.
    sites = [(x, y) for x in range(5) for y in range(3)]
    column = [s for s in sites if s[0] == 2]
    outside = [s for s in sites if s[0] != 2]
    values = {s: R(i+3, 7) for i, s in enumerate(sites)}
    values.update(zip(column, [R(-2, 7), R(-1, 7), R(3, 7)]))
    out = detuning(outside, values)
    inv = out.inv()
    couplings = Matrix.hstack(*(injection(outside, c) for c in column))
    K = couplings.T * inv * couplings - detuning(column, values)
    for shift in range(4):
        shifted = dict(values)
        for c in column:
            shifted[c] += shift
        assert detuning(sites, shifted).det() == out.det() * (shift*eye(3)-K).det()
    # Symbolic derivative of the inverse at the test energy, and its Gramian.
    dz = symbols("dz")
    linear = inv + dz * inv**2
    assert ((out-dz*eye(len(outside)))*linear).diff(dz).subs(dz, 0).is_zero_matrix
    derivative = eye(3) + couplings.T * linear.diff(dz) * couplings
    extended = inv * couplings
    assert derivative == eye(3) + extended.T * extended


if __name__ == "__main__":
    for length in (2, 3):
        check_resonant_seam(length)
    check_column()
    assert R(12, 25) - R(19, 40) == R(1, 200)
    assert R(24, 25) + R(18, 40) < R(3, 2)
    assert 5 + R(1, 8) - R(11, 2) == R(-3, 8)
    assert 160**8 < (10**7)**3
    assert R(11, 2)*40 + 12 == 232
    assert R(10000, 41*32) > R(15, 2)
    assert 4+R(1, 8)-R(15, 2) == -R(27, 8)
    assert 2-R(27, 8)+R(3, 5) == -R(31, 40)
    assert 25**40 < (10**7)**31
    print("Both rows, both resonant patch lengths, detached slopes, bordered")
    print("determinants, three-row column identity and block margins passed.")
