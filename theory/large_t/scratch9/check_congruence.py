"""Exact arithmetic consistency check of the change of variables in REPORT9 §2."""

from sympy import Matrix, Rational, diag, eye, zeros


HOP = Rational(1, 16)
PATH = [(x, 1) for x in range(5)]
SEA = [(x, y) for x in range(5) for y in (0, 2)]
SITES = PATH + SEA


def reduce_segment(potentials):
    matrix = diag(*potentials)
    for i, (x, y) in enumerate(SITES):
        for j, (xx, yy) in enumerate(SITES):
            if abs(x - xx) + abs(y - yy) == 1:
                matrix[i, j] = -HOP
    size = len(PATH)
    sea = matrix[size:, size:]
    transform = eye(len(SITES))
    transform[size:, :size] = -sea.inv() * matrix[size:, :size]
    segment = (transform.T * matrix * transform)[:size, :size]

    for i in range(size - 2):
        shear = eye(size)
        for j in range(i + 2, size):
            shear[i + 1, j] = -segment[i, j] / segment[i, i + 1]
        segment = shear.T * segment * shear
        transform = transform * diag(shear, eye(len(SEA)))

    scales = [1]
    for i in range(1, size):
        scales.append(-HOP / (segment[i - 1, i] * scales[-1]))
    transform = transform * diag(*scales, eye(len(SEA)))
    segment = diag(*scales) * segment * diag(*scales)
    assert transform.T * matrix * transform == diag(segment, sea)
    for i in range(size):
        for j in range(i + 1, size):
            assert segment[i, j] == (-HOP if j == i + 1 else 0)
    assert transform[0, :size] == eye(size)[0, :]
    assert transform[size - 1, :size] == scales[-1] * eye(size)[size - 1, :]
    return Matrix(segment.diagonal()).T, scales, matrix, transform


def main():
    size = len(PATH)
    potentials = [Rational(i + 2, i + 1) for i in range(len(SITES))]
    w, scales, _, _ = reduce_segment(potentials)
    for j in range(size):
        shifted = potentials.copy()
        shifted[j] += 1
        other, _, _, _ = reduce_segment(shifted)
        assert other[:j, :] == w[:j, :]
        assert other[j] - w[j] == scales[j] ** 2

    # Prescribe a zero eigenvalue by the final physical potential.
    regular = [1, w[0] / HOP]
    for i in range(1, size - 1):
        regular.append(w[i] * regular[-1] / HOP - regular[-2])
    desired = HOP * regular[-2] / regular[-1]
    potentials[size - 1] += (desired - w[size - 1]) / scales[-1] ** 2
    new_w, _, matrix, transform = reduce_segment(potentials)
    assert new_w[-1] == desired
    physical = transform * Matrix(regular + [0] * len(SEA))
    assert physical[0] == 1
    assert matrix * physical == zeros(len(SITES), 1)
    print("Exact congruence, triangular slopes, endpoint rows, and marked kernel verified.")


if __name__ == "__main__":
    main()
