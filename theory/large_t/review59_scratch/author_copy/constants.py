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
assert 3**9*2**6*(Q(2,3)/Q('2.718'))**4<Q('2.56')**9
A=Q(23,8)
assert Q('.0161')*exp_lo(A*A/2)>1
assert means[1] < Q('0.27')**2
height=Q('.04')
assert (Q('.135')+height**2)**2+(2*(2-Dl)*height)**2<Q('.18')**2
assert Q('.18')*Q('.27')<Q('.05')
assert Q('.575')**2+4*Q('.149')<Q('.927')<24*Q('.2')**2
assert Q('.995')<1-2*Q('.4')*Q('.0161')/A
assert (1+Q(8)/A**2)**2<Q('1.6')**3 and Q('.136')*exp_lo(Q(2))>1
assert Q('0.4')**3>(Q(1)/4)**2 and Q('.25')**3*A**4>1
assert (Q('1.6')*(Q('.4')+Q('5.12')*Q('.136'))+Q('.25'))/Q('.995') < Q('2.49')
for scale,xi,w,k,e,K,q,B in [('.15','.50','.0005','.012','.012073',10500,'.32',100000),
                             ('.5','.28','.0005','.016','.01613',5000,'.35',100000),
                             ('.65','.21','.0005','.014','.01410',8500,'.66',100000),
                             ('.685','.194','.0005','.014','.01410',11000,'.88',100000),
                             ('1.005','.003','.002','.012','.012073',8700,'.90',100000),
                             ('1.03','.00005','.00005','.01','.010051',9300,'.96',250000)]:
    scale,xi,w,k,e,q=map(Q,(scale,xi,w,k,e,q))
    assert exp_up(k)<1+e
    g=Dl-Q('.575')*scale-xi-Q('2.733')*e
    v=Q('.268')*scale
    assert v**2>scale**2*(Q('.12')*Q('.76')**2+Q('.927')*Q('.05')**2)
    row=Q('.76')+(v+(xi+Q('2.733')*e)*Q('.76'))/g
    assert g>0 and row**2*(1+2/(k-Q(3,2)*w))**4<K**3
    assert (K*Q('.4')*Q('.0161')*Q('2.49')*Q('.02614'))**3*(Q('.2')*scale)**2 < q**3*A
    assert K/(1-q)<=B
    assert (height-4*(exp_up(Q('.0075'))-1))**2*B**3>(1+2/(Q('.0075')-Q(3,2)*w))**4
    print('improved',scale,'K <',K,'q <',q,'B <=',B)
