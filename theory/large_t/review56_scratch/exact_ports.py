"""Finite exact Q(i) identity checks for REPORT56. No sample or lattice inference."""
from sympy import I, Matrix, Rational as R, conjugate, eye, expand, zeros


def equal(left, right):
    delta = left - right
    if isinstance(delta, Matrix):
        assert all(expand(value) == 0 for value in delta), delta.applyfunc(expand)
    else:
        assert expand(delta) == 0, expand(delta)


def mod2(value):
    return expand(value * conjugate(value))


def scattering(real, columns):
    damped = real - I * columns * columns.T
    inverse = damped.inv()
    return damped, inverse, (eye(columns.cols) + 2 * I * columns.T * inverse * columns).applyfunc(expand)


def energy(scatter, values):
    return sum(mod2(scatter[j, a]) * (values[j] - values[a]) ** 2
               for j in range(len(values)) for a in range(len(values))) / 2


def check_patch(width, height):
    points = [(x, y) for y in range(height) for x in range(width)]
    real = Matrix(len(points), len(points), lambda j, k:
                  3 + R(2 * j + 1, 5) if j == k else
                  -int(sum(abs(a - b) for a, b in zip(points[j], points[k])) == 1))

    def ports(indices, root_strengths):
        result = zeros(real.rows, len(indices))
        for column, (row, strength) in enumerate(zip(indices, root_strengths)):
            result[row, column] = strength
        return result

    # Last port coincides with a retained port. Both independent and coincident
    # removals therefore occur in the two-column update.
    locations = [0, real.rows - 1, width - 1, 0]
    columns = ports(locations, [R(1, 2), R(2, 3), R(1, 3), R(1, 4)])
    damped, inverse, scatter = scattering(real, columns)
    equal(scatter, scatter.T)
    equal(scatter.H * scatter, eye(scatter.rows))
    ward = (inverse - inverse.H) / (2 * I)
    equal(ward, inverse.H * (columns * columns.T) * inverse)
    equal(ward, inverse * (columns * columns.T) * inverse.H)

    for retained in (2, 3):
        kept = columns[:, :retained]
        closed = columns[:, retained:]
        for u in (R(0), R(-3, 5), R(7, 11)):
            z = (u + I) / (u - I)
            _, _, actual = scattering(real + u * closed * closed.T, kept)
            main = scatter[:retained, :retained]
            cross = scatter[:retained, retained:]
            bottom = scatter[retained:, retained:]
            predicted = main + cross * z * (eye(bottom.rows) - z * bottom).inv() * cross.T
            equal(actual, predicted)
            equal(actual.H * actual, eye(actual.rows))

            for component in (0, 1):
                values = [R(points[i][component]) for i in locations]
                diag = Matrix.diag(*values)
                equal(energy(scatter, values), (diag ** 2 - diag * scatter * diag * scatter.H).trace())
                if retained == 3:
                    centered = [f - values[-1] for f in values[:-1]]
                    d_f = Matrix.diag(*centered)
                    p = cross
                    gamma = z / (1 - scatter[-1, -1] * z)
                    linear = gamma * (p.T * d_f * main.H * d_f * p)[0]
                    predicted_change = -linear - conjugate(linear) - mod2(gamma) * (p.H * d_f * p)[0] ** 2
                    equal(energy(actual, values[:-1]) - energy(scatter, values), predicted_change)

    x, y = 0, real.rows - 1
    lambda_ = R(1, 9)
    _, damped_inverse, two_scatter = scattering(real, ports([x, y], [R(1, 3)] * 2))
    real_inverse = real.inv()
    g = real_inverse.extract([x, y], [x, y])
    equal(damped_inverse.extract([x, y], [x, y]), (eye(2) - I * lambda_ * g).inv() * g)
    equal(real_inverse[x, y], two_scatter[0, 1] * (eye(2) - I * lambda_ * g).det() / (2 * I * lambda_))

    # Sec. 7 first variation, including its normalization by r^2.
    r = R(3)
    t = R(1, 7)
    for component in (0, 1):
        f = [R(points[i][component]) for i in locations]
        inner = {0, 3}
        delta = [f[i] if i in inner else 0 for i in range(len(f))]
        fdiag = Matrix.diag(*(v / r for v in f))
        idiag = Matrix.diag(*(v / r for v in delta))
        h0 = (idiag * (fdiag - scatter * fdiag * scatter.H)).trace()
        modified = [a + t * b for a, b in zip(f, delta)]
        equal(energy(scatter, modified), energy(scatter, f) + 2 * t * r ** 2 * h0 + t ** 2 * energy(scatter, delta))

    # The phase derivative uses Jacobi's derivative at the evaluation matrix.
    increment = Matrix.diag(*[R(k + 1, k + 2) for k in range(real.rows)])
    row_determinants = []
    for row in range(real.rows):
        changed = damped.copy()
        changed[row, :] = increment[row, :]
        row_determinants.append(changed.det())
    jacobi_ratio = sum(row_determinants) / damped.det()
    equal((jacobi_ratio - conjugate(jacobi_ratio)) / (2 * I), (increment * ward).trace())
    print(f"{width}x{height}: symmetry, unitarity, Ward, (1), energy trace and change, first variation, phase derivative, and two-port determinant exact")


if __name__ == "__main__":
    for shape in [(2, 2), (3, 2), (3, 3)]:
        check_patch(*shape)
