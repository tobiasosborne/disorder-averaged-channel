"""Exact logical-register checks for the REPORT29 referee review."""

from itertools import product
from math import comb

import sympy as sp


def receiver_marginal(joint, receiver_size, keep_first):
    """Trace out one of two equal-size receiver registers."""
    labels = list(product(range(2), range(receiver_size)))
    joint_labels = list(product(range(2), range(receiver_size), range(receiver_size)))
    index = {label: n for n, label in enumerate(joint_labels)}

    def entry(row, column):
        i, x = labels[row]
        j, y = labels[column]
        if keep_first:
            return sum(joint[index[i, x, z], index[j, y, z]] for z in range(receiver_size))
        return sum(joint[index[i, z, x], index[j, z, y]] for z in range(receiver_size))

    return sp.Matrix(len(labels), len(labels), entry)


def check_three_outcome_extension():
    p = sp.Rational(1, 40)
    diagonal = [sp.Rational(1, 2) - 9 * p / 4, 3 * p / 4]
    weights = sp.diag(*diagonal, *reversed(diagonal))
    weights[0, 2] = weights[2, 0] = weights[1, 3] = weights[3, 1] = sp.sqrt(3) * p / 4
    labels = list(product(range(2), range(4), range(4)))
    words = sp.zeros(len(labels), 4)
    for row, word in enumerate(labels):
        if max(word) <= 1:
            occupation = sum(word)
            words[row, occupation] = 1 / sp.sqrt(comb(3, occupation))
    core_extension = words * weights * words.T

    plus = sp.Matrix([1, 1]) / sp.sqrt(2)
    tail = sp.eye(4)[:, 2]
    blank = sp.eye(4)[:, 3]
    y = p / 4
    reference_tail = y * plus * plus.T
    remainder = sp.eye(2) * (3 * p / 2) - 2 * reference_tail
    k = sp.kronecker_product
    left = k(plus, tail, blank)
    right = k(plus, blank, tail)
    broadcast = core_extension + y * (left * left.T + right * right.T)
    broadcast += k(remainder, blank * blank.T, blank * blank.T)
    assert sp.trace(broadcast) == 1
    assert remainder.eigenvals() == {3 * p / 2: 1, p: 1}
    swap_order = [labels.index((i, c, b)) for i, b, c in labels]
    assert broadcast.extract(swap_order, swap_order) == broadcast

    target = sp.zeros(8)
    target[0, 0] = target[5, 5] = (1 - 4 * p) / 2
    target[0, 5] = target[5, 0] = p / 2
    for i, j in product((1, 4), repeat=2):
        target[i, j] = p / 2
    target += k(reference_tail, tail * tail.T)
    target += k(sp.eye(2) * (3 * p / 2) - reference_tail, blank * blank.T)
    assert receiver_marginal(broadcast, 4, True) == target
    assert receiver_marginal(broadcast, 4, False) == target
    assert sp.Matrix(2, 2, lambda i, j: sum(target[4*i+x, 4*j+x] for x in range(4))) == sp.eye(2) / 2


def check_tagged_kraus_operators():
    # The first two receiver coordinates are the bond. The third is the
    # output of a replacer, and the final four coordinates are the new tags.
    beta = sp.Rational(1, 256)
    old, new = [], []
    for j in range(2):
        kraus, tag = sp.zeros(7, 2), sp.zeros(7, 2)
        kraus[2, j] = 1
        tag[3 + 2*j, 0] = tag[4 + 2*j, 1] = 1
        old.append(kraus)
        new.append(sp.sqrt(1 - beta) * kraus + sp.sqrt(beta/2) * tag)
    assert sp.simplify(sum((op.T * op for op in new), sp.zeros(2))) == sp.eye(2)

    def choi_vectors(operators):
        return [op.T.reshape(14, 1) / sp.sqrt(2) for op in operators]

    old_vectors, new_vectors = choi_vectors(old), choi_vectors(new)
    overlap = sum(vec.dot(replacement) for vec, replacement in zip(old_vectors, new_vectors))
    assert sp.simplify(overlap**2) == 1 - beta
    bond_kernel = sp.eye(14)[:, 1] - sp.eye(14)[:, 7]
    assert all(vec.dot(bond_kernel) == 0 for vec in new_vectors)
    assert sp.Matrix.hstack(*new_vectors).rank() == 2  # Extra null vectors before the Gaussian mix.
    for bit in (0, 1):
        environment = sp.Matrix(2, 2, lambda i, j: new[i][:, bit].dot(new[j][:, bit]))
        expected = [beta / 2, beta / 2]
        expected[bit] += 1 - beta
        assert sp.simplify(environment) == sp.diag(*expected)
        observed_tag_mass = sum(new[j][3 + 2*j + bit, bit]**2 for j in range(2))
        assert observed_tag_mass == beta
        assert all(new[j][3 + 2*j + (1-bit), bit] == 0 for j in range(2))
    # With k=2, the prescribed prior is 512^(-512).
    k, exponent = 2, sp.Rational(2) / beta
    assert k / beta == 512 and exponent == 512 and beta*exponent - 1 == 1


if __name__ == "__main__":
    check_three_outcome_extension()
    check_tagged_kraus_operators()
    print("Exact three-outcome marginals and tagged comparison-channel identities passed.")
