"""Reproduce the sample summary and exact algebra of the Abel bound and the word Hessian."""
from pathlib import Path
import numpy as np
from fractions import Fraction
from math import asinh,exp,sqrt
import csv

def sample_summary():
    with Path(__file__).with_name('abel.csv').open() as f:
        rows = list(csv.DictReader(f))
    vals = ['A1', 'A01', 'A001','plateau']
    arrays = {}
    for L in (15,21):
        data = [r for r in rows if int(r['radius'])==L]
        clean = np.array([float(data[0][v]) for v in vals[:3]])
        a = np.array([[float(r[v]) for v in vals] for r in data[1:]])
        assert a.shape==(96,4) and np.all((0<=a)&(a<=1))
        arrays[L]=a
        print(L, 'mean, SE, clean excess, clean/mean')
        print(a.mean(0),a.std(0,ddof=1)/sqrt(len(a)),clean-a.mean(0)[:3],clean/a.mean(0)[:3])
    diff=arrays[21]-arrays[15]
    print('paired difference and SE',diff.mean(0),diff.std(0,ddof=1)/sqrt(len(diff)))

def checks():
    # r^(1/2)=(1+sqrt(17))/4 at eta/J=1. Use (sqrt(17)-1)/4 for the reciprocal.
    # Multiplication in Q(sqrt(17)) certifies the numerical enclosure without rounding.
    a,b=Fraction(1),Fraction(0)
    for _ in range(22):
        a,b=(-a+17*b)/4,(a-b)/4
    a,b=4*a,4*b
    lo=Fraction(412310562561766054982,10**20)
    hi=lo+Fraction(1,10**20)
    assert lo**2<17<hi**2
    low, high=sorted([a+b*lo,a+b*hi])
    print('barrier',float(low),float(high))
    assert Fraction('0.01728410')<low<=high<Fraction('0.01728412')
    # Product of pivots of the n-dimensional Cartan tridiagonal matrix.
    prod=Fraction(1)
    pivot=Fraction(2)
    for n in range(1,51):
        prod*=pivot
        assert prod==n+1
        pivot=2-1/pivot
    for eta in (1,.1,.01):
        print('square bound',eta,min(1,4*exp(-22*asinh(eta/4))))
if __name__=='__main__':
    sample_summary()
    checks()
