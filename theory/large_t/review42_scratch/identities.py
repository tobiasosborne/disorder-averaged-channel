"""Small exact checks of the collar combinatorics and the two-hop algebra."""
from fractions import Fraction as F
import sympy as sp

def grow(sites):
    return {(x+dx,y+dy) for x,y in sites for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]}
def boundary(sites):
    return sum(len(grow({site})-sites) for site in sites)
for side in range(1,17):
    S={(x,y) for x in range(side) for y in range(side)}
    outer=S|grow(S)
    assert boundary(S)==4*side and boundary(outer)==4*side+8

# After eliminating the sea. Solve the two remaining rows with x deleted.
a,b,c,k,l,n,vx,vj,vl,rx,rj,rl=sp.symbols('a b c k l n vx vj vl rx rj rl')
u=vl-c
p=vj-b-n**2/u
cavity=sp.Matrix([[vj-b,-n],[-n,u]])
link=sp.Matrix([k,l])
g=(rj+n*rl/u)/p
exact_n=rx+(link.T*cavity.inv()*sp.Matrix([rj,rl]))[0]
exact_shift=a+(link.T*cavity.inv()*link)[0]
assert sp.cancel(exact_n-(rx+l*rl/u+(k+l*n/u)*g))==0
assert sp.cancel(exact_shift-(a+l**2/u+(k+l*n/u)**2/p))==0
assert F(105432502045487,39656386815908)<F(26586513,10**7)
print('Sides 1..16: inner 4L, outer 4L+8. Two symbolic rational identities exact.')
