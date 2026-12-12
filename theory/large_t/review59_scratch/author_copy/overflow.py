"""Upper sum for the single-site overflow coefficient. Integer arithmetic."""
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np

N=256
S=10**8
a0=Q(23,8)
def root(x):
    if not x:return 0
    a=1 << ((x.bit_length()+2)//3)
    while True:
        t=(2*a+x//(a*a))//3
        if t>=a:return a
        a=t
def upper(x,p=2):
    z=x**p*S**3
    return root(z.numerator//z.denominator)+1
def exp_up(x):
    # upper bound e^-x by (1+x/2^28)^(-2^28)
    den=(2**28)*x.denominator;B=10**20
    a=(den*B+den+x.numerator-1)//(den+x.numerator)
    for k in range(28):a=(a*a+B-1)//B
    return (S*a+B-1)//B
def prim(i):
    return (1 if i>=0 else -1)*root(abs(i)*(3*S)**3//N)
j=range(-1,24*N)
vals=np.array([prim(i+1)-prim(i)+2 for i in range(-1-8*N,24*N)],dtype=np.int64)
assert min(vals)>0
assert Q('2.718')**24>10**10
for a,b in [(a0,Q(13,4)),(Q(13,4),Q(4)),(Q(4),None)]:
    weights=[]
    for t in j:
        x=Q(max(t,0),N)
        e=x+(x*x/(2*b*b) if b else 0)
        weights.append((upper(Q(t+2,N))*exp_up(e)+S-1)//S)
    weights=np.array(weights,dtype=np.int64)
    assert int(weights.max())*int(vals.sum())<2**62
    best=Q(0)
    for i in range(8*N):
        y=Q(i+1,N)
        # tail past 24: x/(x-y) <= 1.5
        I=Q(int(weights@vals[8*N-i:8*N-i+len(j)]),S*S)+Q(2,10**10)
        num=Q(upper(a0/a,1),S)*(Q(upper(1+y/a**2),S)*I+Q(upper((1+y/a**2)/(2*a**2+y)),S))
        best=max(best,num/Q('.995'))
    print('overflow',a,b,'bound in units of .0001',int(best*10000)+1)
    assert best<Q('2.49')
