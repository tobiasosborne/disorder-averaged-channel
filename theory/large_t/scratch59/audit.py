"""Loose rational endpoint checks in Report 59, §§4,8,11,13,15."""
from fractions import Fraction as Q
from exact import pi0,pi1,root
def rt(x):
    return root(x)[0]
assert Q('3.14159')<pi0<pi1<Q('3.14160')
s3lo,s3hi=root(3)
gl=(1+s3lo)/2
gh=(1+s3hi)/2
def c_low(b):
    return (b-root(16-3*b*b)[1])/4
def c_high(b):
    return (b-rt(16-3*b*b))/4
def z(t,i):
    return 1/(root(4-3*t*t)[1-i]+root(3-3*t*t)[1-i])
def b(t,i):
    return root(4-3*t*t)[i]-t
def v(t):
    return rt(1-t*t)*(1+Q('1.5')*t)
assert Q('.86')<gl-Q('.50')<gh+Q('.50')<Q('1.87')
assert Q('-.72')<c_low(Q('.86'))<c_high(Q('1.87'))<Q('-.11')
assert Q('-.466')<c_low(gl)<c_high(gh)<Q('-.464')
assert Q('.29')<z(Q('.464'),0)<z(Q('.466'),1)<Q('.30')
assert z(Q('.72'),1)<Q('.37') and min(v(Q('.11')),v(Q('.72')))>1
assert 2*(1+Q('.37')**2)<4*(1-Q('.37')**2)**3
assert Q('.85')<b(Q('.716'),0)<b(Q('.214'),1)<Q('1.76')
assert Q('.26')<z(Q('.214'),0)<z(Q('.716'),1)<Q('.37')
assert min(v(Q('.716')),v(Q('.214')))>Q('1.28')
assert Q('.85')>s3hi-1+Q('.11')
assert 2*Q(1,3**10)/rt(1-Q(1,3**20))+2*pi1/200002<Q('.00007')
for lam,eps,p in [('.0001','.28','.998'),('.100','.28','.872'),('.130','.21','.616'),('.137','.194','.501')]:
    assert 1-(Q('.00007')**2+Q(lam)**2)/Q(eps)**2>Q(p)
assert Q(9,109)+4*(pi1/34)**2<Q('.117')
assert 1-(Q('.117')+Q('.03')**2)/Q('.5')**2>Q('.528')
assert Q(11,12)-(pi1/34)**2*16>Q('.77') and Q(11,12)-(pi1/34)**2>Q('.90')
assert 4*pi1/(17*34**2)*(1/(3*Q('.77')**2*Q('.25')**3)+(pi1-1)/Q('.90')**2)<Q('.026')
assert (1-Q('.37')**2)*(1-Q('.11')**2)>Q('.85')
assert Q('3.28')*Q('.85')*Q('.974')-2>Q('.70')
assert Q('.006')*2*Q('.39')/Q('.2')*Q('2.718')**4>1
for m,r2,cost in [(4,3+Q('1.37')**2,250),(7,Q('3.5')+Q('1.37')**2+Q('2.74'),720),(55,Q('4.103')**2,12000)]:
    assert m*r2/Q('.08')+Q(m-1,2)+4<cost
print('edge branches, majority, short packet and defect bounds OK')
nu=Q('.999999945852')
assert (1-nu)/4>Q('1e-8')
assert 4*Q('.4')*4*3**54/(1-nu)*(1+4*Q('.09'))/Q('.333664')+4<10**35
assert 16*10**18*10**24 < 10**44
assert 1+240*8**7<8**10
print('uniform displacement < 10^44 and periodic residual OK')
a=Q('.9')
m1=Q('1.18940')
assert m1**2*pi1*a<4
m2=3/(2*a)
m3=2*m1/a
m4=15/(4*a*a)
A=1-a*a
d=3*a+Q(1,16)-Q('2.48')
assert d*d+(Q('.25')+2*d*A)*m2+A*A*m4-d*m1-A*m3<Q('.067')**2
assert Q('.067')+Q('.001')*(2*Q('1.30')+Q('.501'))+Q('1e-6')<Q('.071')
assert Q('1.30')**2>Q('1.68')
assert (1-Q('.153')**2/2)**2<1-(Q('.071')/Q('.47'))**2
assert Q('1.86')-Q('.153')*Q('6.4')>Q('.8')
print('oscillator residual and speed margins OK')
