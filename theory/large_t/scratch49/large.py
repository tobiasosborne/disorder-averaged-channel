from cheb import *
rng=np.random.default_rng(49752)
a=[]
for i in range(256):
    v=2.309*rng.normal(size=(105,105))
    a.append([propagate(v),propagate(v[40:-40,40:-40])])
a=np.array(a);np.save(D/'large.npy',a)
d=a[:,0]-a[:,1]
print('105-25',d[:,1].mean(0),d[:,1].std(0,ddof=1)/16)
from fractions import Fraction
from math import factorial
# Twice the state norm bound of ft-costs times sqrt(2)<1.415.
bound=Fraction(566,100)*16**53/factorial(53)
print('outward ceil in millionths', (bound.numerator*10**6+bound.denominator-1)//bound.denominator)
