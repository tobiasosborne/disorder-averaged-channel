"""Small rational checks for sections 2–5 of UPPER.md. No samples or spectra."""
from fractions import Fraction as F
from math import comb, factorial
from functools import lru_cache

S = F(1,10)
U = 10**14
Mlo = F('0.39894228')
Mhi = F('0.39894229')

def down(x):
    return F(int(x*U//1),U)

def up(x):
    return -down(-x)

def root_bounds(x,k):
    assert x>0
    n=(x.numerator * U**k)//x.denominator
    a,b=0,1
    while b**k<=n:
        b*=2
    while b-a>1:
        m=(a+b)//2
        if m**k<=n:
            a=m
        else:
            b=m
    assert a**k<=n<b**k
    return F(a,U),F(b,U)

def ten(x):
    return root_bounds(x,10)[1]

@lru_cache(None)
def exp_bounds(x):
    # Return rational lower and upper bounds. Round positive exponents only
    # after inversion if a small negative exponential is needed.
    x=F(x)
    assert abs(x)<=40
    r=abs(x)
    a=1
    for j in range(120,0,-1):
        a=1+r*a/j
    b=a+2*r**121/factorial(121)
    if x<0:
        return 1/b,1/a
    return a,b

def elo(x):
    return exp_bounds(x)[0]

def ehi(x):
    return exp_bounds(x)[1]

def machin(n):
    v=sum(F((-1)**j,n**(2*j+1)*(2*j+1)) for j in range(16))
    return v, v+F(1,n**33*33)

a,b=machin(5)
c,d=machin(239)
assert 2*(16*b-4*c)*Mlo**2<1<2*(16*a-4*d)*Mhi**2
assert sum(F(1,k) for k in range(1,33))<F('.594')+5*F('.69314')
assert ehi(F('.69314'))<2<elo(F('.694'))

def tail(x):
    if x<0:
        a,b=tail(-x)
        return 1-b,1-a
    assert x<=4
    a=sum((-1)**j*x**(2*j+1)/(2**j*factorial(j)*(2*j+1))
          for j in range(36))
    b=a+x**73/(2**36*factorial(36)*73)
    return down(F(1,2)-Mhi*b),up(F(1,2)-Mlo*a)

def arrangement(l,h):
    return ten(2*h*l**9)/(1-S)*(1+S*(1-S)/(2-S)*l/(2*h))

def cost_check(u,A,target):
    # l,h are themselves rational upper bounds in the comparison.
    b=up(ehi(-A*u+u**2/2)*tail(A-u)[1])
    ph=up(Mhi*ehi(-A*A/2))
    l0=b-tail(A)[0]
    l2=l0+b*u**2+u*ph
    l=up(ten(l0**9*(l0+l2)))
    c=u-A+S
    lo,hi=root_bounds(c*c+4,2)
    lo=(c+lo)/2
    hi=(c+hi)/2
    assert lo>c
    h=up(ph*ten(1+A*A)*min(ehi(max(0,c)**2/2),u*hi*ehi(c*lo-lo**2/2)))
    assert elo(target)>1+ehi(F('.65')*S)*arrangement(l,h), (u,A,target)

def kernel(b,rev):
    p=abs(b**3-6*b)
    assert p>4
    G=1/(p-4)
    H=root_bounds(1/(p*(p-4)),2)[1]
    g=down(sum(F(comb(2*n,n)**2)/p**(2*n+1) for n in range(81)))
    r=16/p**2
    k=g+F(1,U)+r**81/(p*(1-r))
    j=(p*g-1)/4
    o=(p*k-1)/4
    alpha=abs(b*b-2)
    if b>2:
        assert rev==1
        a,A=b*g+j,b*k+o
        d,D=g+b*j,k+b*o
        h=(b+1)*o
        L=(b+1)*G
    else:
        assert b*g>o and g>b*o
        a,A=b*g-o,b*k-j
        d,D=g-b*o,k-b*j
        h=max(1,b)*o
        L=(b+1)*G-2*min(b,1)*(G-H)
    return alpha*k,[(A,4*A),(D,4*D),(k,4*k),
                    (alpha*o,alpha*(G-g)), (h,4*(L-a-d)),(o,4*(G-g))]

def candidate(name,b,c,rev,m,T,rows,upper):
    b,c,m,T,upper=map(F,(b,c,m,T,upper))
    A=5*c
    d,cl=kernel(b,rev)
    assert d<=m
    v=-T*(A+5/m)+T*T/2
    for (a,l),values in zip(cl,zip(*rows),strict=True):
        h,L,J=[F(t,10**5) for t in values]
        assert a<=h and l<=L, (name,h,L,up(a),up(l))
        cost_check(T*h/m,A,J)
        v+=L/h*J
    l=up(ten(T**(-11)))
    h=up(ten(S/elo(1)/T))
    cs=root_bounds((1+T*T)/25,20)[1]*Mhi*ehi(S*S/2)*arrangement(l,h)
    assert cs*ehi(v)<upper,(v,up(cs*ehi(v)))
    print(name, 'exponent below',up(v),'prefactor below',up(cs),
          'coefficient below',upper)
    return upper

o=candidate('exterior','2.89','.195',1,'1.0364','3.60',[
[49874,24189,16315,17308,10599,2725],
[199494,96755,65258,123427,259950,77724],
[54933,16323,9568,10325,5653,1289]],'.0000216')
g1=candidate('gap lower end','.84','.24',1,'.4222','3.06',[
[16137,23156,32611,14572,11258,11258],
[64545,92619,130441,247174,462379,763824],
[17697,33861,75449,14969,10146,10146]],'.0000000096')
g2=candidate('gap upper end','1.88','.26',-1,'.4525','2.60',[
[46266,12246,29488,14073,17243,9172],
[185063,48982,117952,196267,786177,511645],
[87292,6722,28149,8148,11002,4621]],'.000000047')

def column(k,w,delta,g,K,b,B,exterior):
    k,w,delta,g=map(F,(k,w,delta,g))
    h=F('2.7321')
    cost=(ehi(k)+ehi(-k))/2-1 if exterior else ehi(k)-1
    assert delta-h*cost>g
    theta=(S*k-w)/(1-S/2)
    A=1+2/(elo(theta)-1)
    assert A**19/g<K**10
    assert K*b<1 and K<=B*(1-K*b)
    print('column below',K,'absorbed bound',B)

column('.1','.0001','.015','.0013',42400,o,510000,True)
column('.0065','.00002','.020','.0021',7600000,g1+g2,14000000,False)

# Deterministic trial for the atomic mass.
b=F('3.1')
P=b**3-6*b
r=16/P**2
g=sum(F(comb(2*k,k)**2)/P**(2*k+1) for k in range(13))
gu=g+r**13/(P*(1-r))
m=(b*b-2)*g
mu=(b*b-2)*gu
dg=sum((2*k+1)*F(comb(2*k,k)**2)/P**(2*k+2) for k in range(13))
dg+=r**13*(27/(1-r)+2*r/(1-r)**2)/P**2
r2=(b*b-2)*(3*b*b-6)*dg-2*b*g
assert F('.70344')<m<mu<F('.70345')
assert r2<F('.96525')
j=(P*g-1)/4
ju=(P*gu-1)/4
h=F(9,8)
L=[h*t/mu for t in (b*g+j,g+b*j,g)]
H=[h*t/m for t in (b*gu+ju,gu+b*ju,gu)]
rmax=h*max((b*b-2)*ju,(b+1)*ju,ju)/m
assert H[0]<F('.473') and max(H[1:]+[rmax])<F('.191')
assert rmax<F('.105')
fourth=1+4*sum(x**4 for x in L)
fourth_hi=1+4*sum(x**4 for x in H)+rmax**2*(h**2*(r2/m**2-1)-4*sum(x**2 for x in L))
assert fourth>F('1.2057') and fourth_hi<F('1.2068')
assert (h/m)*(b*b+4*b+6)/(P-4)*(4/P)**7<F('.0047')
D=1/m+(h-1)**2*(b-1/m)
assert (5*(D+6*F('.0047')**2))**2<F('6.6')**2*fourth
assert 2*F('.473')**2+F('.2068')<F('.55')*F('1.2057')
assert 2*F('.191')**2+F('.2068')<F('.24')*F('1.2057')
t=F('6.6')
def pair(c):
    x=t*t/(1+F(c))
    return Mhi/7/elo(x)  # both arguments of Q exceed seven
assert t*t*2>49*F('1.55')
prob=2*(Mlo*t/((1+t*t)*ehi(t*t/2))-4*pair('.55')-3440*pair('.24'))
assert prob>1/elo(24)
print('exterior launch mass above', down(prob), '> exp(-24)')
