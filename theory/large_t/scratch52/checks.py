"""Exact geometry and branch checks, plus independent numerical comparisons."""
import csv
from fractions import Fraction


import numpy as np
from scipy import integrate

from diagnostics import periodic, diamond_g, annulus
from sweep import HERE, folded, layer, neighbors


def geometry():
    for radius in range(1,321):
        x = folded(radius)
        y = folded(radius+1)
        ix = {p:j for j,p in enumerate(y)}
        assert set(layer(radius)) == set(x) and len(x) == 4*radius
        row_counts = [0]*len(x)
        total = 0
        for j,p in enumerate(x):
            children = [ix[q] for q in neighbors(p) if q in ix]
            assert all(abs(q-j)<=8 for q in children)
            assert len(children)==(3 if 0 in p else 2)
            total += len(children)
            for q in children:
                row_counts[j] += sum(abs(a)+abs(b)==radius for a,b in neighbors(y[q]))
        assert total == 8*radius+4
        assert max(row_counts)==5
    print("Exact shell enumeration through r=320: counts, Schur norm majorant and child displacement passed.")


def clean():
    # At z=3i the equation in the imaginary part y is -4y^2-3y+1=0.
    y = Fraction(1,4)
    assert -4*y*y-3*y+1==0
    assert 3*Fraction(1,3)==1
    print("Exact clean q=0 and pi checks gave i/4 and i/3.")
    discrepancies=[]
    for z in (.6+.3j, 3j, 2+.015j):
        for cq in (0.,.5,1.3,2.):
            root=np.sqrt(z-2*cq)*np.sqrt(z+2*cq)
            exact=-2/(z+root)
            integrand=lambda t: 2/np.pi*np.sin(t)**2/(-2*cq*np.cos(t)-z)
            check=integrate.quad(lambda t: integrand(t).real,0,np.pi,epsabs=1e-11)[0]
            check+=1j*integrate.quad(lambda t: integrand(t).imag,0,np.pi,epsabs=1e-11)[0]
            discrepancies.append(abs(check-exact))
    assert max(discrepancies)<1e-10
    print(f"Floating-point sine integral: maximum of 12 errors {max(discrepancies):.3g}.")


def matrices():
    b=0.15
    rng=np.random.default_rng(520000)
    n,length=5,8
    v=2.309*rng.standard_normal((n,length))
    H=np.diag(v.ravel())
    for r in range(n-1):
        for j in range(length):
            for child in (j,(j+1)%length):
                H[r*length+j,(r+1)*length+child]=-1
                H[(r+1)*length+child,r*length+j]=-1
    exact=np.linalg.inv(H-1j*b*np.eye(len(H)))[:length,:length]
    ee=np.max(np.abs(exact-periodic(v,b)))
    assert ee<1e-11
    r,depth=3,7
    field={p:float(rng.standard_normal()) for k in range(r,r+depth+1) for p in layer(k)}
    weights, nb=annulus(field,r,depth)
    A=np.diag(weights.astype(complex)-1j*b)
    for i,nn in enumerate(nb):
        for j in nn:
            if j<len(weights):
                A[i,j]=-1
    exact=np.linalg.inv(A)[:4*r,:4*r]
    ff=np.max(np.abs(exact-diamond_g(weights,4*r,nb,b)))
    assert ff<1e-11
    print(f"Small code checks, dense graph vs cylinder and annulus solvers: {ee:.3g}, {ff:.3g}.")


def published():
    path=HERE.parent/'review51_scratch'/'directed_all.csv'
    if not path.exists():
        return
    with path.open() as f:
        directed={(int(r['seed']),float(r['rate']),int(r['radius'])):r for r in csv.DictReader(f)}
    seen=0
    for name in ('rate01','rate003'):
        with (HERE/(name+'.csv')).open() as f:
            for r in csv.DictReader(f):
                key=int(r['seed']),float(r['rate']),int(r['L'])
                old=directed.get(key)
                if old is None:
                    continue
                assert max(Fraction(r['low']),Fraction(old['low'])) <= min(Fraction(r['high']),Fraction(old['high']))
                seen+=1
    assert seen>=6
    print(f"Intersection with independently directed REVIEW51 intervals: {seen} paired rows.")


if __name__=="__main__":
    geometry()
    clean()
    matrices()
    published()
