"""Exact Schur identities on a full 5x5 square at three deterministic fields/energies."""
import sympy as sp
from sympy.polys.matrices import DomainMatrix
def inv(A):return DomainMatrix.from_Matrix(A).to_field().inv().to_Matrix()
F=sp.Rational;h=F(1,12);n=25;o=12;N=[i for i in range(n) if i!=o]
def adjacent(i,j):return abs(i//5-j//5)+abs(i%5-j%5)==1
for E in [F(1,11),F(2,7),F(-1,5)]:
 H=sp.Matrix(n,n,lambda i,j: F((17*i*i+7*i)%31-15,13)-E if i==j else -h if adjacent(i,j) else 0)
 G=inv(H.extract(N,N)); xi=H[o,o]-1/inv(H)[o,o]  # self-energy excluding E
 for j in [i for i in N if adjacent(o,i)]:
  kept=[i for i in N if i!=j];g=inv(H.extract(kept,kept));bx=sp.Matrix([h*int(adjacent(o,i)) for i in kept]);bj=sp.Matrix([h*int(adjacent(j,i)) for i in kept]);K=h+(bx.T*g*bj)[0];u=H[j,j]-(bj.T*g*bj)[0];assert xi==(bx.T*g*bx)[0]+K*K/u
  xrow=bx.T*g;jrow=bj.T*g
  for y in N:
   Sj=sp.Integer(1) if y==j else jrow[kept.index(y)];C=sp.Integer(0) if y==j else xrow[kept.index(y)];Sx=sum(h*G[N.index(i),N.index(y)] for i in N if adjacent(o,i));assert G[N.index(j),N.index(y)]==Sj/u and Sx==C+K*Sj/u
 print(E,'all 96 numerator identities and four pole identities exact')
