"""Rational identities only.  Site 3 launches and site 9 lands."""
import sympy as sp

Q = sp.Rational
h, E, eta = Q(2,7), -Q(2,11), Q(1,11)
z = E + sp.I*eta
potentials = [Q((7*j*j+3*j)%19-8,13) for j in range(13)]
H = sp.diag(*potentials)
for j in range(H.rows-1):
    H[j+1,j] = H[j,j+1] = -h

def resolvent(H, z):
    return (H-z*sp.eye(H.rows)).inv()

def lead(H, endpoint):
    g = resolvent(H,z)[:,endpoint]
    return h*h*g[endpoint], h*h*(g.H*g)[0]

left, bl = lead(H[:3,:3],2)
right, br = lead(H[10:,10:],0)
p = [sp.Integer(1), sp.simplify((potentials[3]-z-left)/h)]
for v in potentials[4:9]:
    p.append(sp.simplify((v-z)*p[-1]/h-p[-2]))
c = sp.simplify(z+right+h*p[-2]/p[-1])
full = resolvent(H,z)
assert sp.simplify(full[3,9]*p[-1]*(potentials[9]-c)-1)==0
assert sp.simplify(abs(p[-1])**2*sp.im(c)/eta-sum(abs(x)**2 for x in p)
                   -bl-br*abs(p[-1])**2)==0
assert sp.simplify(eta*sum(abs(full[i,3])**2 for i in range(9,13))
                   -h*h*abs(full[8,3])**2*sp.im(resolvent(H[9:,9:],z)[0,0]))==0

for v in [Q(4,3),Q(1),Q(3,4)]:
    steps = [Q(2),Q(1,3),Q(7,4),Q(1,2),v]
    weights = [sp.prod(steps[:i])**2 for i in range(len(steps))]
    mass = sum(weights)
    for i in range(len(steps)):
        cut = steps[i:]+steps[:i]
        direct = sp.prod(cut)/sum(sp.prod(cut[:j])**2 for j in range(len(cut)+1))
        expected = sp.prod(steps)*weights[i]/(mass-sum(weights[:i])
                                             +sp.prod(steps)**2*sum(weights[:i+1]))
        assert direct==expected
print("Cofactor, both lead terms, half-line Ward identity and all 15 cut weights agree exactly.")
