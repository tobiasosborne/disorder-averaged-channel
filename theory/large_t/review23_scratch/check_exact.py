"""Deterministic checks of the finite algebra in REPORT23."""
from fractions import Fraction
from itertools import product
from math import factorial

import sympy as sp


def entropy(probabilities):
    return -sum(p * sp.log(p) for p in probabilities if p)


def check_zero_hopping():
    # A cyclic average of phase gates implements the Schur channel.
    for n in range(1, 5):
        phase = sp.exp(2 * sp.pi * sp.I / n)
        unitaries = [sp.diag(*(sp.expand_complex(phase**(k*j))
                               for j in range(n))) for k in range(n)]
        for q in (sp.S.Zero, sp.Rational(1, 2), sp.Rational(2, 3), sp.S.One):
            weights = [(1-q)/n + (q if k == 0 else 0) for k in range(n)]
            kraus = [sp.sqrt(w) * unitary for w, unitary in zip(weights, unitaries)]
            for i, j in product(range(n), repeat=2):
                entry = sp.simplify(sum(k[i, i] * sp.conjugate(k[j, j]) for k in kraus))
                assert entry == (1 if i == j else q)
            environment = sp.Matrix([
                [sp.simplify(sp.trace(left * right.adjoint())/n) for right in kraus]
                for left in kraus
            ])
            joint = sum(
                (k.diagonal().T * k.diagonal().conjugate() / n for k in kraus),
                sp.zeros(n),
            )
            assert environment == sp.diag(*weights)
            assert joint.eigenvals() == environment.eigenvals()
    expected = [0, sp.Rational(3, 4)*sp.log(3)-sp.log(2),
                sp.log(2)/3, sp.Rational(5, 8)*sp.log(5)-sp.log(2)]
    for n, value in enumerate(expected, 1):
        half = sp.Rational(1, 2)
        probabilities = [(1 + (n-1)*half)/n] + [(1-half)/n]*(n-1)
        assert sp.simplify(sp.expand_log(sp.log(n)-entropy(probabilities)-value)) == 0
    q = sp.Symbol("q", real=True)
    for n in range(2, 5):
        series = sp.series(
            ((1+(n-1)*q)*sp.log(1+(n-1)*q)+(n-1)*(1-q)*sp.log(1-q))/n,
            q, 0, 3,
        )
        assert series.removeO() == sp.Rational(n-1, 2)*q*q
    print("A: exact cyclic Kraus check for n = 1..4 and q = 0, 1/2, 2/3, 1")


def check_degrading_derivative():
    sites = list(product(range(3), repeat=2))
    edges = [(i, j) for i, j in product(range(len(sites)), repeat=2)
             if i < j and sum(abs(x-y) for x, y in zip(sites[i], sites[j])) == 1]
    dim = 1 + len(sites) + len(edges)
    basis = sp.SparseMatrix.eye(dim)
    q, c = sp.Rational(1, 2), 1/sp.sqrt(2)
    e = [(basis[:, 0]+basis[:, i+1])/sp.sqrt(2) for i in range(len(sites))]
    model = [{} for _ in sites]
    degrader = [{} for _ in sites]
    for k, (i, j) in enumerate(edges):
        w = (basis[:, 0]+basis[:, i+1]+basis[:, j+1]+basis[:, 1+len(sites)+k])/2
        assert e[i].dot(w) == e[j].dot(w) == c
        model[i][j], model[j][i] = sp.I*w, sp.I*w
        degrader[i][j] = sp.I*(w-c*e[j])/q
        degrader[j][i] = sp.I*(w-c*e[i])/q
    for i, j in product(range(len(sites)), repeat=2):
        actual = sp.SparseMatrix.zeros(dim)
        composed = sp.SparseMatrix.zeros(dim)
        for flag, arm in model[i].items():
            if flag == j:
                actual += arm * e[j].adjoint()
                composed += e[j].dot(arm) * e[j] * e[j].adjoint()
                composed += q * degrader[i][flag] * e[j].adjoint()
        for flag, arm in model[j].items():
            if flag == i:
                actual += e[i] * arm.adjoint()
                composed += sp.conjugate(e[i].dot(arm)) * e[i] * e[i].adjoint()
                composed += q * e[i] * degrader[j][flag].adjoint()
        assert actual == composed
    print("B: first-order degrading identity on an open 3 by 3 patch, exact field-vector model")


def check_trace_map():
    n = 4  # Number of sites of a 2 by 2 square.
    # Work in the nonsymmetric tensor basis and sum the partial trace by hand.
    # Representatives of each occupation are unnormalized sums of words.
    def word_groups(degree):
        groups = {}
        for word in product(range(n), repeat=degree):
            occupancy = tuple(word.count(i) for i in range(n))
            groups.setdefault(occupancy, []).append(word)
        return groups

    pairs, triples = (word_groups(degree) for degree in (2, 3))
    pair_indices, triple_indices = (list(product(groups, repeat=2))
                                     for groups in (pairs, triples))
    trace_map = sp.zeros(len(pair_indices), len(triple_indices))
    for j, (alpha, beta) in enumerate(triple_indices):
        for i, (gamma, delta) in enumerate(pair_indices):
            # One entry in this pair-block determines its coefficient.
            left, right = pairs[gamma][0], pairs[delta][0]
            count = sum(left+(k,) in triples[alpha] and right+(k,) in triples[beta]
                        for k in range(n))
            if not count:
                continue
            trace_map[i, j] = count
            actual = sp.sqrt(sp.Rational(len(pairs[gamma])*len(pairs[delta]),
                                        len(triples[alpha])*len(triples[beta]))) * count
            claimed = sum(sp.sqrt(alpha[k]*beta[k])/3 for k in range(n)
                          if alpha[k] and beta[k]
                          and tuple(a-(u == k) for u, a in enumerate(alpha)) == gamma
                          and tuple(b-(u == k) for u, b in enumerate(beta)) == delta)
            assert actual == claimed
    assert trace_map.rank() == len(pair_indices) == 100
    # Compute the normalized-frame Gram matrix by polynomial moments with
    # rational arithmetic. The omitted occupation multiplicities are a
    # positive diagonal congruence and do not affect rank.
    grid = list(product(range(1, 5), repeat=n))
    moments = {}
    for alpha, beta in triple_indices:
        order = tuple(a+b for a, b in zip(alpha, beta))
        if order not in moments:
            moments[order] = sum(
                Fraction(sp.prod(x_i**a for x_i, a in zip(x, order)),
                         sum(x_i*x_i for x_i in x)**3)
                for x in grid
            ) / len(grid)
    gram = sp.Matrix([[moments[tuple(a+b for a, b in zip(alpha, beta))]
                        for beta in triples] for alpha in triples])
    assert gram.det(method="domain-ge") > 0
    print("C6: 2 by 2 square, cubic Gram rank 20 and partial trace rank 100, exact")


def check_row():
    levels = [(0, 0), (1, 0), (0, 0), (0, 1), (0, 2), (1, 2)]
    m = len(levels)
    # Integrate each ordered simplex monomial by the beta integral and sum
    # directly over pairs of intervals at the same site.
    integral = sum(Fraction(factorial(2 if i == j else 1)*factorial(m-1),
                            factorial(m+1))
                   for i, x in enumerate(levels) for j, y in enumerate(levels)
                   if x == y)
    assert integral == Fraction(1, 3) <= Fraction(5, 7)
    for launch_distance, down, horizontal in product(range(1, 6), range(4), range(6)):
        normalized = Fraction(factorial(launch_distance) * 2**horizontal,
                              factorial(launch_distance+down)*factorial(down)
                              * factorial(horizontal))
        assert normalized <= Fraction(
            2**horizontal,
            (launch_distance+1)**down * factorial(down)*factorial(horizontal),
        )
    for row in range(1, 21):
        obtained = sum(Fraction((2*row+1)*coefficient, 2*row+power+1)
                       for power, coefficient in enumerate((1, -2, 1)))
        assert obtained == Fraction(2, (2*row+2)*(2*row+3))
    print("C7: repeated-site simplex moment, path-count majorant and window tilt, exact")


def check_plateau():
    patch = set(product(range(-2, 3), repeat=2))
    p = sp.Symbol("p", positive=True)
    log_p = sp.Symbol("log_p", real=True)
    for sites in ([(0, 0), (1, 0)], [(0, 0), (2, 0)], [(0, 0), (1, 1)],
                  [(0, 0), (2, 1)], [(2, 2), (1, 2), (1, 1), (0, 0)]):
        n = len(sites)
        matchings = []
        # Construct independent Kraus lists using the five pinchings, then
        # form their joint Choi matrices for the uniform code.
        for axis, parity in product(range(2), range(2)):
            edges = []
            for v in sorted(patch):
                w = tuple(coord+(i == axis) for i, coord in enumerate(v))
                if w in patch and v[axis] % 2 == parity:
                    edges.append((v, w))
            matchings.append(edges)
        locations = sorted(patch)
        size = len(locations)
        loc = {site: i for i, site in enumerate(locations)}
        restricted = sp.Matrix.hstack(*(sp.eye(size)[:, loc[x]] for x in sites))
        joint = sp.MutableSparseMatrix.zeros(size*n, size*n)

        def add_projection(positions, signs, weight):
            vector = sp.MutableSparseMatrix(size, 1, {
                (loc[position], 0): sign for position, sign in zip(positions, signs)
            })
            local = vector * vector.T * restricted / len(positions)
            column = local.T.reshape(size*n, 1)
            entries = [(j, value) for j, value in enumerate(column) if value != 0]
            for i, left in entries:
                for j, right in entries:
                    joint[i, j] += (weight/n) * left * right

        for v in locations:
            add_projection([v], [1], 1-8*p)
        for matching in matchings:
            unmatched = patch.difference(v for edge in matching for v in edge)
            for v in unmatched:
                add_projection([v], [1], 2*p)
            for v, w in matching:
                add_projection([v, w], [1, 1], 2*p)
                add_projection([v, w], [1, -1], 2*p)

        assert sp.simplify(sp.trace(joint)) == 1
        probabilities = [[sp.expand(joint[i*size+j, i*size+j])
                          for i in range(n)] for j in range(size)]
        loss = sp.expand(sum(entropy(row) + sum(row)*sp.log(sum(row))
                             for row in probabilities if any(row)))
        m = sp.Rational(sum(
            sum(abs(x-u)+abs(y-v) == 1 for u, v in sites) for x, y in sites), n)
        external = sum(k*sp.log(k) for row in probabilities
                       if all(prob.subs(p, 0) == 0 for prob in row)
                       for k in [sum(prob != 0 for prob in row)] if k)
        expected = p*m*(1-log_p) + p*external/n
        first_order = sp.series(sp.expand_log(loss, force=True).subs(sp.log(p), log_p),
                                p, 0, 2).removeO()
        assert sp.simplify(sp.expand_log(first_order-expected, force=True)) == 0

        wrong = [i*size+j for i in range(n) for j in range(size)
                 if locations[j] != sites[i] and joint[i*size+j, i*size+j] != 0]
        if wrong:
            block = joint.extract(wrong, wrong)
            off_diagonal_loss = entropy(block.diagonal()) - entropy(
                [value for value, multiplicity in block.eigenvals().items()
                 for _ in range(multiplicity)]
            )
            assert sp.simplify(sp.expand_log(off_diagonal_loss-p*m*sp.log(2),
                                             force=True)) == 0
        if n == 2:
            q = sp.Rational(1, 100)
            actual = sum(min(*(n*prob.subs(p, q) for prob in row))
                         for row in probabilities)/2
            idx = (sites[1][0], sites[1][1])
            expected_error = {(1, 0): q, (2, 0): q/2, (1, 1): q, (2, 1): 0}
            assert actual == expected_error[idx]
    print("D/E: exact Choi matrices and entropy coefficients on five square-patch codes")


if __name__ == "__main__":
    check_zero_hopping()
    check_degrading_derivative()
    check_trace_map()
    check_row()
    check_plateau()
