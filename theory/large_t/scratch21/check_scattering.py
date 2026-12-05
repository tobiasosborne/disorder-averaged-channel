"""Exact width-two scattering composition, quotient, and word-rank checks."""
import sympy as sp

W = 2
I = sp.eye(W)
Z = sp.zeros(W)


def blocks(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


def transfer(j, energy):
    diagonal = sp.diag((j*j+2)/sp.Integer(7), (j*j*j-j+3)/sp.Integer(11))
    transverse = sp.Matrix([[0, -1], [-1, 0]])
    return blocks(diagonal + transverse - energy*I, -I, I, Z)


def product(word):
    current = sp.eye(2*W)
    for matrix in word:
        current = matrix*current
    return current


def split(matrix):
    return matrix[:W, :W], matrix[:W, W:], matrix[W:, :W], matrix[W:, W:]


def clean(matrix):
    return matrix.applyfunc(sp.cancel)


def scattering(word):
    # The common 1/sqrt(2) flux normalization cancels in the similarity.
    basis = blocks(I, I, -sp.I*I, sp.I*I)
    a, b, c, d = split(clean(basis.inv()*word*basis))
    di = clean(d.inv())
    return clean(blocks(-di*c, di, a-b*di*c, b*di))


def check_composition():
    z = sp.Rational(1, 3) + sp.I/5
    words = [transfer(j, z) for j in range(3)]
    left, middle, right = [scattering(g) for g in words]
    _, _, t_left, r_left_back = split(left)
    r_right, _, t_right, _ = split(right)
    cavity = clean(sp.eye(4) - sp.diag(r_left_back, r_right)*middle)
    joined = clean(t_right*middle[W:, :]*cavity.inv()[:, :W]*t_left)
    total = scattering(product(words))
    assert clean(joined - total[W:, :W]) == Z
    hamiltonian = sp.diag(*[transfer(j, 0)[:W, :W] for j in range(3)])
    for j in range(2):
        hamiltonian[2*j:2*j+2, 2*j+2:2*j+4] = -I
        hamiltonian[2*j+2:2*j+4, 2*j:2*j+2] = -I
    contacts = sp.diag(sp.I*I, Z, sp.I*I)
    inverse = (hamiltonian - z*sp.eye(6) - contacts).inv()
    assert clean(joined - 2*inverse[-W:, :W]) == Z
    return True


def check_quotient():
    jmat = blocks(Z, -I, I, Z)
    f = sp.Matrix([1, 2, -1, 0])
    g = sp.Matrix([2, 1, 0, 3])
    qframe = f.T.col_join((jmat*f).T).nullspace()
    vectors = []
    for q in qframe:
        a = -(g.T*jmat*q)[0]/(g.T*jmat*f)[0]
        u = q + a*f
        v = u - g*(g.T*u)[0]/g.dot(g)
        assert (g.T*jmat*u)[0] == 0 and g.dot(v) == 0
        vectors.append(v)
    assert (qframe[0].T*jmat*qframe[1])[0] == (vectors[0].T*jmat*vectors[1])[0]


def check_word_rank():
    jmat = blocks(Z, -I, I, Z)
    word = [transfer(j, sp.Rational(1, 7)) for j in range(8)]
    g = product(word)
    assert g.T*jmat*g == jmat
    derivatives = []
    for index in range(len(word)):
        for row in range(W):
            differential = sp.zeros(2*W)
            differential[row, row] = 1
            changed = word.copy()
            changed[index] = differential
            derivatives.append(product(changed).reshape(16, 1))
    rank = sp.Matrix.hstack(*derivatives).rank()
    assert rank == 10
    return rank


if __name__ == "__main__":
    check_composition()
    check_quotient()
    print("Three-slab scattering = contact Green transmission; join preserves area; "
          f"eight-column real derivative rank {check_word_rank()}.")
