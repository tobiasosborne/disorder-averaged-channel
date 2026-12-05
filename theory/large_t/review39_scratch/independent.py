"""Referee checks. Exact finite algebra only, using the site basis."""
from itertools import product
from sympy import I, Matrix, Rational as R, eye, integrate, kronecker_product, simplify, symbols, zeros

# Distinct two-hop excursions from the same launch. The two independent
# middle dwell fractions have simplex measures (1-t)dt and (1-u)du.
t, u = symbols("t u", real=True)
d = t*t + u*u - t*u
for j, expected in enumerate([R(1,4), R(1,18), R(1,48)]):
    val = integrate((1-t)*(1-u)*d**j, (t,0,1), (u,0,1))
    assert val == expected
assert val/(4+2*j+1) == R(1,432)
print("Two returning paths: simplex moments 1/4, 1/18, 1/48.")

# The core Bell effect, restricted to both copies of the exactly symmetric
# three-bit subspace. Work with unnormalised occupation columns.
triples = list(product(range(2),repeat=3))
T = Matrix([[int(sum(triple)==k) for k in range(4)] for triple in triples])
phi = Matrix([1,0,0,1])
bell = kronecker_product(phi*phi.T/2, eye(2))
D = (T.T*T).inv()*T.T*bell*T
assert D.eigenvals()=={0:2, R(2,3):2}
print("Restricted Bell spectrum: 0, 0, 2/3, 2/3.")

# In a finite quotient with the bond line as its entire kernel, test
# the *bilinear* common vector on a genuinely complex orthogonal pair.
n=4
G=eye(2*n)
G.row_op(1,lambda v,j: v+G[n,j])
G.row_del(n)
a,b=Matrix([1,2*I]),Matrix([2*I,1])
assert (a.H*b)[0]==0
A=G*kronecker_product(a,eye(n))
B=G*kronecker_product(b,eye(n))
null=A.row_join(-B).nullspace()
assert len(null)==1
ua=b.col_join(zeros(n-2,1))
vb=a.col_join(zeros(n-2,1))
assert A*ua==B*vb and A*ua!=zeros(2*n-1,1)
print("The complex-pair intersection in the finite quotient has dimension 1.")

# Rank-deficient exterior Gram and a complex core Gram. Verify the Schur
# limit, its vacuum part and its positive residual independently.
z=symbols("z",positive=True)
ext=Matrix([[1,0,1],[0,2*I,0],[0,0,0]])
core=Matrix([[1,I],[I,2],[3,1]])
cross=core.H*ext
cost=cross*(ext.H*ext+z*eye(3)).inv()*cross.H
limit=cost.applyfunc(lambda v:simplify(v).limit(z,0))
vac=core[0,:].H*core[0,:]
assert limit-vac==core[1,:].H*core[1,:]
print("Singular complex Gram: Schur limit = vacuum Gram + second-row Gram.")

# Check the pair determinants and their ordered-pair sum for a complex
# reference filter, including a singular two-use input. The product
# frame columns are represented without their common normalisation.
F=Matrix([[2,1],[1,2]])
frame=kronecker_product(F,F)/5
v=Matrix([0,1,I,0])
w=Matrix([1,0,0,1])
filter_=(v*v.H+w*w.H)/2
refs=filter_*frame
rows=[refs[:,j] for j in range(4)]
def gram_det(a,b):
    X=a.row_join(b)
    return simplify((X.H*X).det())
pair_sum=sum(gram_det(a,b) for a,b in product(rows,repeat=2))
Gref=refs*refs.H
assert simplify(pair_sum-Gref.trace()**2+(Gref**2).trace())==0
assert pair_sum>0 and filter_.rank()==2
a,b=rows[0],rows[1]
x,y=frame[:,0],frame[:,1]
A=(a.H*a)[0]
B=(b.H*b)[0]
C=abs((x.H*y)[0])**2
joint=kronecker_product(a,x).row_join(kronecker_product(b,y))
assert simplify((joint.H*joint).det()-A*B*(1-C)-C*gram_det(a,b))==0
print("Pair entropy determinants and independent ordered-pair sum agree.")
