"""Referee check (FLOATING POINT, decides nothing): tails and capped second moment of the
tilted one-site laws  rho(v) ~ exp(-v^2/2) |num(v)|^(2/3) / |v-a|^(2/3)
for real numerator root b (or num = 1 - c v, |c|<=1/8) and real pole a>=0.
Substitution w = sign(v-a)|v-a|^(1/3) removes the singularity.  Compare with the certified
percent list of REPORT58 3B and the bound E min(v^2,24) <= 3 of 3C."""
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
xg,wg=leggauss(40)
cert=[93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8]
cuts=[j/8 for j in range(4,24)]
VMAX=9.0
def pieces_integral(f,pts):
    # integrate f over consecutive intervals given by sorted pts using GL on each
    tot=0.0
    for l,r in zip(pts[:-1],pts[1:]):
        if r-l<=0: continue
        x=0.5*(r-l)*xg+0.5*(r+l)
        tot+=0.5*(r-l)*np.dot(wg,f(x))
    return tot
def cb(x): return np.sign(x)*np.abs(x)**(1/3)
def masses(a,num,breaks_v,extra=None):
    """returns function I(lo,hi) integrating density over v in [lo,hi]"""
    def I(lo,hi,g=None):
        # v=a+w^3
        pts=[lo,hi]+[b for b in breaks_v if lo<b<hi]+([a] if lo<a<hi else [])
        # refine uniformly
        pts=sorted(set(pts+list(np.linspace(lo,hi,int((hi-lo)*6)+2))))
        wpts=[cb(p-a) for p in pts]
        def f(w):
            v=a+w**3
            val=3*np.exp(-v*v/2)*np.abs(num(v))**(2/3)
            if g is not None: val=val*g(v)
            return val
        return pieces_integral(f,wpts)
    return I
def far(num,breaks_v):
    def I(lo,hi,g=None):
        pts=sorted(set([lo,hi]+[b for b in breaks_v if lo<b<hi]+list(np.linspace(lo,hi,int((hi-lo)*6)+2))))
        def f(v):
            val=np.exp(-v*v/2)*np.abs(num(v))**(2/3)
            if g is not None: val=val*g(v)
            return val
        return pieces_integral(f,pts)
    return I
best=np.zeros(len(cuts)); arg=[None]*len(cuts); m2best=0; m2arg=None
def process(I,label):
    global m2best,m2arg
    tot=I(-VMAX,VMAX)
    for k,t in enumerate(cuts):
        tail=1-I(-t,t)/tot
        if tail>best[k]: best[k]=tail; arg[k]=label
    g=lambda v: np.minimum(v*v,24.0)
    m2=I(-VMAX,VMAX,g)/tot
    if m2>m2best: m2best=m2; m2arg=label
A=list(np.arange(0,5.01,0.125))+[5.5,6,7,8,10,12,15.9]
Bs=list(np.arange(-8,8.01,0.25))
for a in A:
    for b in Bs:
        process(masses(a,lambda v,b=b: v-b,[b]),('pole',a,'root',b))
    for c in np.linspace(-1/8,1/8,9):
        process(masses(a,lambda v,c=c: 1-c*v,[]),('pole',a,'slope',c))
for b in Bs:
    process(far(lambda v,b=b: v-b,[b]),('nopole','root',b))
for c in np.linspace(-1/8,1/8,9):
    process(far(lambda v,c=c: 1-c*v,[]),('nopole','slope',c))
print("cut   floating sup tail (coarse grid)   certified   argmax")
ok=True
for k,t in enumerate(cuts):
    print(f"{t:6.3f}  {100*best[k]:8.3f}%   {cert[k]:3d}%   {arg[k]}")
    ok = ok and 100*best[k]<=cert[k]
print("all floating sups below certified:",ok)
print("sup of E min(v^2,24) (coarse grid):",m2best,m2arg)
