"""Exact checks for REPORT60, independent of the Gaussian integrals. No sampling."""
from fractions import Fraction as Q
import sympy as sp

i = sp.I
# Section 2B. Fixed 3 by 3 patch with flux pi/2. All entries use Q(i).
coords = [(a,b) for a in range(3) for b in range(3)]
A = sp.zeros(9)
for n,(x,y) in enumerate(coords):
    for neighbour,h in [((x+1,y),sp.Integer(1)), ((x,y+1),i**x)]:
        if neighbour in coords:
            j=coords.index(neighbour)
            A[j,n]=h
            A[n,j]=sp.conjugate(h)
K=sp.diag(*[sp.Rational(x*x-3*y+2*x*y,5) for x,y in coords])-A
X=sp.diag(*[x for x,y in coords])
C=i*(K*X-X*K)
z=sp.Rational(1,7)+i*sp.Rational(2,3)
eta=sp.im(z)
def canon(a):
    return sp.expand_complex(a).expand()
def get_matrices(L):
    G=(L-z*sp.eye(9)).inv().applyfunc(canon)
    Y=((G-G.H)/(2*i)).applyfunc(canon)
    P=(eta*G.H*C*G).applyfunc(canon)
    M=(eta*G*C*G.H).applyfunc(canon)
    return G,Y,P,M
G,Y,P,M=get_matrices(K)
x=4
g=G[x,x]
q=canon(-sp.im(1/g))
assert q>0
K2=K.copy()
K2[x,x]+=q
_,_,P2,M2=get_matrices(K2)
for y in range(9):
    lhs=2*i*q*(Y[x,x]*P[x,y]-Y[x,y]*P[x,x])
    rhs=(1+q*g)*(1+q*sp.conjugate(g))*(P2-M2)[x,y]-(1+q*sp.conjugate(g))*(P-M)[x,y]+q*G.H[x,y]*(P-M)[x,x]
    assert canon(lhs-rhs)==0
print("2B, Gaussian-rational magnetic inverse update: 9/9 entries exact")
# Virial identity with a diagonal phase equal to 1 at the launch.
L=sp.diag(*[i**(a-1) for a,b in coords])
w=G[:,x]
assert canon((w.H*i*(K*L-L*K)*w)[0]-2*((eta*w.H*L*w)[0]-Y[x,x]))==0
print("2C, diagonal phase identity: exact")
b=sp.Symbol("b")
p=(1-i*b/2)*(1-i*b)
coeff=sp.Matrix([[sp.expand(y).coeff(b,n) for y in [p,b*p,1-i*b,1-i*b/2]] for n in range(4)])
assert sp.Abs(coeff.det())==sp.Rational(1,8)
assert Q(96,10**10)<Q(1,8*4**4*3**6)
assert Q(1,10)+4*(Q(3,100)+Q(10,10000))<1
print("3A, interpolation determinant modulus 1/8; union and rounding bounds OK")
# Sections 6 and 10. Large-square and heat/spacing constants use rational arithmetic.
n=4096
assert 12**4*Q(1,40)**3 < Q(9,10)**4
assert 5*(10**12*n**3*2)**3 * Q(9,10)**n < 1
assert 24*(1+25*4*(3+10**5))<=10**12
assert 16000*Q(3,2)*100<10**7
assert Q(1,300**2)-Q(5,10**12)>50*Q(2,10**7)
assert (Q(6561,50)+9)*10*10**6 <10**10
assert 4*3*9*81*10<=10**5
assert Q(1,4)-Q(2,32)-Q(4,1000)>Q(1,8)
print("6A, 6B, 10A and 12E-F: finite constants OK")
# Section 13B, exact plaquette in Q(i,sqrt(3)).
A=sp.zeros(4)
for t in range(4):
    a=1 if t!=1 else (-1+i*sp.sqrt(3))/2
    A[(t+1)%4,t]=a
    A[t,(t+1)%4]=sp.conjugate(a)
D=(1-i)*sp.eye(4)-A
assert canon(D.det())==-1+8*i
S=sp.eye(4)+2*i*D.inv()
def mod2(z):
    return sp.simplify(sp.expand_complex(z*sp.conjugate(z)))
col=[mod2(S[t,0]) for t in range(4)]
row=[mod2(S[0,t]) for t in range(4)]
assert col==[sp.Rational(1,65),(28+8*sp.sqrt(3))/65,sp.Rational(8,65),(28-8*sp.sqrt(3))/65]
assert row==[col[0],col[3],col[2],col[1]]
assert sp.simplify(-(col[1]-col[3])*(row[1]-row[3])/(1-col[0]))==sp.Rational(12,65)
print("13B, magnetic plaquette: Haar increase 12/65 exact")
# Uniform scalar checks from the sharpened cover and critical response bounds.
# Relaxed q prefactor raised to 20 after replacing n+1 by 2n.
assert Q(4**24*2**11,10**48) < Q(1,2**20)
assert 16**3*10**10 < 28**10  # 16^(3/10)/.7 < 4
assert 32**3 < 3**10
assert 2**279 > 10**80
assert Q(48,100)+Q(1,2*100**2) < Q(1,2)
assert (Q(1,10**6)**39 < Q(1,2*10**37)**4)
assert 64*Q(1,10**6)**10 < Q(1,2*10**37)
assert Q(36,10**60) < Q(1,2)
assert 10**60>120
assert 1610*72+60<6*10**7
assert 4096*64*25*2*10**6 == 13107200000000
print("5A, relaxed 6A, 13D-F: rate, energy translation, annulus and joint-limit constants OK")
# Actual Gaussian closure at E=-100. The two polynomials control all real increments.
u=sp.Symbol("u", real=True)
bport=canon(S[0,0])
F=sp.diag(1,0,-1)
pcol=S[1:,0]
qrow=S[0,1:]
ref=S[1:,1:]
cross=canon((F*pcol*qrow*F*ref.H).trace())
assert bport==(1+8*i)/65 and cross==(896+408*i)/4225
rc=(u+i)/(u-i-bport*(u+i))
ro=u/(u-2*i-bport*u)
cl=8*(-28*u**2+51*u+84)/(65*(16*u**2+8*u+17))
op=-8*u*(28*u-51)/(65*(16*u**2+8*u+65))
for r,expected in [(rc,cl),(ro,op)]:
    change=-2*sp.re(r*cross).expand(complex=True)+sp.Rational(768,4225)*sp.expand_complex(r*sp.conjugate(r))
    assert sp.cancel(change-expected)==0
assert sp.cancel(sp.diff(cl,u,2)-64*(64*u**3+336*u**2-36*u-125)/(16*u**2+8*u+17)**3)==0
assert (cl-op).subs(u,99)==sp.Rational(2976,1911785125)>sp.Rational(15,10**7)
assert 8*Q(1,2**1000)<Q(1,10**8)
assert Q(15,10**7)-Q(17,10**8)>Q(1,10**6)
print("13B, Gaussian closure: exact rational increments, bare change 2976/1911785125 and convexity OK")
