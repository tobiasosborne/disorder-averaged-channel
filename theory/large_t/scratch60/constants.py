"""Small rational cross-checks of the analytic bounds. No floating point."""
from fractions import Fraction as Q
from math import comb,factorial
D=Q('0.634')
Dl=Q('0.63397')
assert (3-2*D)**2<3<(3-2*Dl)**2
assert Q('.182')*(Q('.575')/D)**2>Q('.149')
L=Q('5.647')
# gamma = -(2-Delta). 6*u-u**3, u=2-Delta.
assert 6*(2-D)-(2-D)**3>L and (2-Dl)**2<2
a0=Q(4)/L
means=[]
for p in (1,2):
    val=sum((1+(p-1)*2*n)*comb(2*n,n)**2/L**(p+2*n) for n in range(21))
    val+=sum(((1+(p-1)*42)/(1-a0**2)+2*(p-1)*a0**2/(1-a0**2)**2)*a0**42/L**p for _ in [0])
    means.append(val)
assert (6*(2-Dl)*means[0]+Q('.403')**2*means[1])/3 < Q('.76')**2
def exp_up(x):
    assert 0<x<5
    return sum(x**n/factorial(n) for n in range(22))+2*x**22/factorial(22)
def exp_lo(x):
    return sum(x**n/factorial(n) for n in range(22))
assert exp_lo(Q(1))>Q('2.718')
for n,C,G in [(2,Q('2.56'),1),(5,Q('3.32'),Q(5,3))]:
    assert C**9>3**9*2**6*(Q(n,3)/Q('2.718'))**(2*n)*G**3
A=Q(23,8)
assert Q('.0161')*exp_lo(A*A/2)>1
assert Q('.342')**3>Q('.2')**2 and Q('2.023')**3>A**2>Q('2.02')**3
cost=Q('.342')*Q('.4')*Q('.0161')/A*(Q('2.023')*(Q('2.56')+Q(2,3)/A**2*(Q('3.32')+Q('1.28')))+2/Q('2.02'))
assert cost<Q('.00531')
for scale,xi,w,k,e,K,q in [('1','.0005','.0004','.014','.0141',6700,'.94'),('1.005','.00005','.00005','.0135','.0136',6920,'.97')]:
    scale,xi,w,k,e,q=map(Q,(scale,xi,w,k,e,q))
    assert exp_up(k)<1+e
    g=Dl-Q('.575')*scale-xi-Q('2.733')*e
    assert g>0 and (D*Q('.76')/g)**2*(1+2/(k-Q(3,2)*w))**4<K**3
    assert Q('.00531')*Q('.02614')*scale*K<q
    print('scale',scale,'K <',K,'q <',q,'K/(1-q) <=',int(K/(1-q))+1)
print('constants OK')
