"""Exact check of Report 31's chart at one 3D field, using rational arithmetic."""
from itertools import product

from sympy import Matrix, Rational, diag, eye, zeros


def main():
    sites = list(product(range(6), range(3), range(3)))
    path = [(i, 1, 1) for i in range(1, 5)]
    sites = path + [p for p in sites if p not in path]
    n, size = len(path), len(sites)
    h = Rational(1, 16)
    hopping = Matrix(size, size, lambda i, j: -h if sum(
        abs(a - b) for a, b in zip(sites[i], sites[j])) == 1 else 0)
    coupling = hopping[:n, n:]
    assert coupling * coupling.T == h**2 * diag(5, 4, 4, 5)
    sea = hopping[n:, n:] + 3 * eye(size - n)
    sea_change = -sea.inv(method="LDL") * coupling.T
    sea_shear = eye(size)
    sea_shear[n:, :n] = sea_change

    def chart(potentials):
        segment = hopping[:n, :n] + diag(*potentials) + coupling * sea_change
        transform = eye(n)
        for i in range(n - 2):
            shear = eye(n)
            for j in range(i + 2, n):
                shear[i + 1, j] = -segment[i, j] / segment[i, i + 1]
            segment = shear.T * segment * shear
            transform = transform * shear
        scales = [1]
        for i in range(1, n):
            scales.append(-h / (segment[i - 1, i] * scales[-1]))
        scaling = diag(*scales)
        bare = scaling * segment * scaling
        return bare, scales, sea_shear * diag(transform * scaling, eye(size - n))

    values = list(range(1, n + 1))
    bare, scales, change = chart(values)
    w = list(bare.diagonal())
    assert bare == diag(*w) + hopping[:n, :n]
    for j in range(n):
        trial = values.copy()
        trial[j] += 1
        new_w = list(chart(trial)[0].diagonal())
        assert new_w[:j] == w[:j] and new_w[j] - w[j] == scales[j]**2

    z = [1, w[0] / h]
    for j in range(1, n - 1):
        z.append(w[j] * z[-1] / h - z[-2])
    values[-1] += (h * z[-2] / z[-1] - w[-1]) / scales[-1]**2
    bare, scales, change = chart(values)
    physical = hopping + diag(*values, *([3] * (size - n)))
    assert change.T * physical * change == diag(bare, sea)
    assert change[0, :n] == eye(n)[0, :]
    assert change[n - 1, :n] == scales[-1] * eye(n)[-1, :]
    z = Matrix(z + [0] * (size - n))
    u = change * z
    assert physical * u == zeros(size, 1)
    correction = z.dot(z) / u.dot(u)
    assert u[0]**2 / u.dot(u) == correction * z[0]**2 / z.dot(z)
    assert u[0] * u[n - 1] / u.dot(u) == (
        scales[-1] * correction * z[0] * z[n - 1] / z.dot(z))
    print("54 sites, 4 segment coordinates: all rational identities passed.")


if __name__ == "__main__":
    main()
