"""Exact rational/symbolic checks of charts and segment identities."""
from sympy import Matrix, Rational as Q, diag, eye, simplify, symbols, zeros

# Triangle 0-1-2, with a two-site sea. Keep 0,1,2.
h, energy = Q(1, 7), Q(2, 11)
adj = Matrix([
    [0, 1, 1, 1, 0],
    [1, 0, 1, 0, 1],
    [1, 1, 0, 1, 1],
    [1, 0, 1, 0, 1],
    [0, 1, 1, 1, 0],
])
coupling = -h*adj[3:, :3]
sea = diag(Q(-3, 8), Q(7, 9))-h*adj[3:, 3:]-energy*eye(2)
schur = -h*adj[:3, :3]-coupling.T*sea.inv()*coupling
r1, r2 = symbols("r1 r2", nonzero=True)
r = Matrix([1, r1, r2])
v = Matrix([energy-(schur*r)[i]/r[i] for i in range(3)])
sample = {r1: Q(2, 3), r2: Q(-3, 8)}
reconstructed = r.col_join(-sea.inv()*coupling*r).subs(sample)
full_v = list(v.subs(sample)) + [Q(-3, 8), Q(7, 9)]
assert (diag(*full_v)-h*adj-energy*eye(5))*reconstructed == zeros(5, 1)
minor = (diag(*v)-energy*eye(3)+schur)[1:, 1:]
assert simplify(v[1:, :].jacobian([r1, r2]).det() - minor.det()/(r1*r2)) == 0
assert (r1*(r1+r2)-1).as_poly(r1).LC() == 1
print("Triangle marked chart, reconstruction and crossed-bond monic coefficient verified.")

# b-walk free-terminal Jacobian and anchored difference form.
u1, u2, u3 = symbols("u1 u2 u3", nonzero=True)
amplitudes = Matrix([1, u1, u2])
off_diag = Matrix([[0, -h, Q(1, 300)], [-h, 0, -h], [Q(1, 300), -h, 0]])
source = Matrix([0, 0, h*u3])
v = Matrix([(source-off_diag*amplitudes)[i]/amplitudes[i] for i in range(3)])
S = off_diag + diag(*v)
params = {u1: Q(-3, 2), u2: Q(5, 4), u3: Q(-3, 4)}
jac = (v.jacobian([u1, u2, u3])*diag(u1, u2, u3)).subs(params)
S = S.subs(params)
u = amplitudes.subs(params)
assert abs(jac.det()) == abs(h*S.cofactor(2, 0)*params[u3])
form = diag(*u)*S*diag(*u)
assert form*Matrix([1, 1, 1]) == Matrix([0, 0, h*u[2]*params[u3]])
x = Matrix(symbols("x0 x1 x2"))
edge_form = sum(-form[i,j]*(x[i]-x[j])**2 for i in range(3) for j in range(i+1, 3))
assert simplify((x.T*form*x)[0]-edge_form-h*u[2]*params[u3]*x[2]**2) == 0
print("Segment free-terminal Jacobian and anchored difference form verified.")

# Endpoint invariance in the tridiagonal shear used by b-upper.
matrix = Matrix([
    [Q(1, 3), -h, Q(1, 600), Q(1, 4000)],
    [-h, Q(2, 3), -h, Q(1, 700)],
    [Q(1, 600), -h, Q(-1, 3), -h],
    [Q(1, 4000), Q(1, 700), -h, Q(7, 9)],
])
original = matrix.copy()
for i in range(2):
    shear = eye(4)
    for j in range(i+2, 4):
        shear[i+1, j] = -matrix[i, j]/matrix[i, i+1]
    matrix = shear.T*matrix*shear
assert all(matrix[i,j] == 0 for i in range(4) for j in range(4) if abs(i-j)>1)
assert matrix.inv()[0,3] == original.inv()[0,3]
print("Endpoint inverse under the column-row shear verified.")
