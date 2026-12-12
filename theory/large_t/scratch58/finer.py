"""Rigorous integer quadrature of tilted Gaussian tails, see REPORT58. No external data."""
from fractions import Fraction as Q
import numpy as np
from math import factorial
from functools import lru_cache

N=128
V=8*N
# Units for the Gaussian, numerator and integral
U,B,W=10**6,10**4,10**5
@lru_cache(None)
def cbrt(x):
    assert x>=0
    a,b=0,1
    while b**3<=x: b*=2
    while b-a>1:
        m=(a+b)//2
        if m**3<=x: a=m
        else: b=m
    return a
@lru_cache(None)
def pow23(x,units):
    return cbrt(units**3*x.numerator**2//x.denominator**2)
# exp(-j^2/(2*N^2)) lower and upper from e^x, x<=33, 161 terms
def gaussian(j):
    x=Q(j*j,2*N*N)
    assert x<=33
    v=Q(1)
    for k in range(160,0,-1): v=1+x*v/k
    return int(U/(v+2*x**161/factorial(161))),int(U/v)+1
gauss=[gaussian(j) for j in range(V+3)]
# base mesh length h. If a=i*h+delta, w=v-a in [(j-i)h,(j-i+1)h], then v in [jh,(j+2)h].
js=list(range(-V-1,V))
def extremum(l,r):
    return (0 if l<=0<=r else min(abs(l),abs(r))),max(abs(l),abs(r))
glo,ghi=[],[]
for j in js:
    l,r=extremum(j,j+2)
    glo.append(gauss[r][0])
    ghi.append(gauss[l][1])
# numerator v-b, mesh 1/64 for b in [-8,8]. Also 1-v/b, mesh 1/256 for 1/b.
lo,hi=[],[]
for k in range(-512,512):
    l1,r1=[],[]
    for j in js:
        l,r=extremum(j-2*k-2,j+2-2*k)
        l1.append(pow23(Q(l,N),B))
        r1.append(pow23(Q(r,N),B)+1)
    lo.append(l1); hi.append(r1)
for k in range(-32,32):
    l1,r1=[],[]
    for j in js:
        z=[N*256-i*m for i in [j,j+2] for m in [k,k+1]]
        l,r=extremum(min(z),max(z))
        l1.append(pow23(Q(l,N*256),B))
        r1.append(pow23(Q(r,N*256),B)+1)
    lo.append(l1); hi.append(r1)
lo=np.array(lo,dtype=np.int64)*glo
hi=np.array(hi,dtype=np.int64)*ghi
# 3*(cbrt(w1)-cbrt(w0)) is exact signed-root antiderivative difference
def prim(i):
    return (1 if i>=0 else -1)*cbrt(abs(i)*(3*W)**3//N)
val={i:prim(i+1)-prim(i) for i in range(-V-16*N-1,V)}
L=np.array([[val[j-i] for j in js] for i in range(16*N)],dtype=np.int64)
wl,wh=L-2,L+2
# a>=16, use a^(2/3) times weight. Handle j=-V..V-1 on v-mesh, padded with zero.
farlo=[0];farhi=[0]
for j in js[1:]:
    farlo.append(pow23(Q(16*N,16*N+abs(j)+1),W)//N)
    farhi.append(pow23(Q(16*N,16*N-abs(j)-1),W)//N+1)
wl=np.vstack([wl,farlo]);wh=np.vstack([wh,farhi])
assert np.min(wl)>=0 and np.min(lo)>=0 and np.all(wl<=wh) and np.all(lo<=hi)
D=U*B*W
# tail outside [-8,8] bounded by 10^-6, in unnormalised Gaussian units
err=D//10**6
assert int(hi.max())*int(wh.sum(1).max())+err < 2**62
grid=list(range(N//2,13*N//4+1,N//8))
shape=(hi.shape[0],wh.shape[0])
inside=np.zeros(shape,dtype=np.int64)
out=np.zeros(shape,dtype=np.int64)+err
pieces=[]
# Work from the outside inward
for t in reversed(grid):
    prev=V+1 if t==grid[-1] else t+N//8
    for start,end in [(-prev,-t),(t-1, min(V,prev-1))]:
        a,b=start+V+1,end+V+1
        out+=np.ascontiguousarray(hi[:,a:b])@np.ascontiguousarray(wh[:,a:b]).T
    pieces.append((t,out.copy()))
results=[]
for t,out in reversed(pieces):
    prev=t-N//8 if t!=grid[0] else None
    for start,end in ([(-t, t-1)] if prev is None else [(-t,-prev),(prev-1,t-1)]):
        a,b=start+V+1,end+V+1
        inside+=np.ascontiguousarray(lo[:,a:b])@np.ascontiguousarray(wl[:,a:b]).T
    # floor/ceil exact ratio bound via monotone integer test
    assert np.min(inside)>0 and int((out+inside).max())*100<2**63
    p=100
    while p>0 and np.all((100-(p-1))*out<=(p-1)*inside): p-=1
    print('cut',str(Q(t,N)),'tail <=',p,'/100',flush=True)
    results.append(p)
print('coarse-percent bounds',results)
assert results[:20]==[93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8]
# Extra: conditional expectation of min(v^2,24) under the same tilt.
# On cell j bound (min(v^2,24)-3) by upward rounding in units of 1/32.
diff=[min(24*32,(max(abs(j),abs(j+2))**2*32+N*N-1)//(N*N))-3*32 for j in js]
dminus=np.maximum(-np.array(diff,dtype=np.int64),0)
dplus=np.maximum(np.array(diff,dtype=np.int64),0)
assert int(hi.max())*672 < 2**63
higher=(hi*dplus+99)//100
lower=(lo*dminus)//100
assert int(higher.max())*int(wh.sum(1).max())+672*err//100<2**63
assert int(lower.max())*int(wl.sum(1).max())<2**63
pos=(higher@wh.T)+672*err//100
neg=lower@wl.T
print('capped second moment <= 3', np.all(pos<=neg))
assert np.all(pos<=neg)
