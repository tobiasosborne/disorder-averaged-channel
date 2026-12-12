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
# Sharpened rows of section 3C.
assert means[1] < Q('0.27')**2
height=Q('.04')
assert (Q('.135')+height**2)**2+(2*(2-Dl)*height)**2<Q('.18')**2
assert Q('.18')*Q('.27')<Q('.05')
assert Q('.575')**2+4*Q('.149')<Q('.927')<24*Q('.2')**2
assert Q('.995')<1-2*Q('.4')*Q('.0161')/A
assert (1+Q(8)/A**2)**2<Q('1.6')**3 and Q('.136')*exp_lo(Q(2))>1
assert Q('0.4')**3>(Q(1)/4)**2 and Q('.25')**3*A**4>1
assert (Q('1.6')*(Q('.4')+Q('5.12')*Q('.136'))+Q('.25'))/Q('.995') < Q('2.49')
for scale,xi,w,k,e,K,q,B in [('1.005','.003','.002','.012','.012073',8700,'.90',100000),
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
# Reproduce elementary rounding in sections 2, 5, 6, 10 with rationals.
pi_up=Q(22,7)
assert 25**2*(2+2/(Q(1,70)-Q('.0015')))**4 < 8000**3
assert 25**2*(1+2/(Q(1,70)-Q('.003')))**4 < 9000**3
assert Q('2.718')**9*exp_lo((Q('.9')/Q('.206'))**2/2-9)>10000
assert 3*pi_up/83+Q('.01')<Q('.124') and 20*pi_up*Q('.124')**2<1
assert 83**2*pi_up**2/2<35000
assert 3*83<250 and 10+4*pi_up**2<50 and 250**2*50==3125000
assert Q(6561,50)<132
for C,w,R in [(200008,Q('.002'),55000),(500008,Q('.00005'),3000000)]:
    x=w*R/4
    e=Q('2.718')**int(x)*exp_lo(x-int(x))
    assert e**2*(Q('.99')*w/2)**4 > 100**2*24*C
    print('onset <=',R)
assert 6*(Q(1,36)+Q(2,17**2))>Q('.45')**2
assert Q('.23')*(6-3*Q('.733')**2)>1
assert 18*Q('.23')+6*Q('.23')**2*12*Q('2.733')<15
assert (Q('.45')-Q(1,10))/(2+15/(30*Q('.45')))>Q('.11')
print('arithmetic checks passed')
