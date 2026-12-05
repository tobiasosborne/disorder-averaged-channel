"""Sample statistics for independent primary draws and same-age pairs."""
from collections import Counter
import csv
import sys
import numpy as np
from finite import GRID

def se(y):
    return np.std(y, ddof=1)/np.sqrt(len(y))

def col(x):
    count=Counter(map(tuple,x))
    n=len(x)
    s=sum(k*(k-1) for k in count.values())
    est=s/(n*(n-1))
    jack=np.array([(s-2*(count[tuple(y)]-1))/((n-1)*(n-2)) for y in x])
    return est, np.sqrt((n-1)*np.mean((jack-jack.mean())**2))

def process(name):
    with open(name) as f:
        rows=list(csv.DictReader(f))
    x,p,y,q=[np.array([[int(r[a]),int(r[b])] for r in rows]) for a,b in
             [('x','y'),('px','py'),('xa','ya'),('pxa','pya')]]
    ret=lambda a: (a==0).all(axis=1).astype(float)
    obs=[('ret',ret(x),ret(p))]
    for i,j in GRID:
        f=lambda a: (np.cos(np.pi*i*a[:,0]/16)*np.cos(np.pi*j*a[:,1]/16)
                     +np.cos(np.pi*j*a[:,0]/16)*np.cos(np.pi*i*a[:,1]/16))/2
        obs.append((f'{i}:{j}',f(x),f(p)))
    for d in (128,64,32):
        for diag in (False,True):
            def low(a):
                zz=np.cos(np.pi*a/d)
                return zz.prod(axis=1) if diag else zz.mean(axis=1)
            obs.append((f'pi/{d}-{int(diag)+1}',low(x),low(p)))
    obs.append(('Abel(C)', (x==y).all(axis=1).astype(float), (p==q).all(axis=1).astype(float)))
    d=[int(r['L']) for r in rows]+[int(r['La']) for r in rows]
    print(f'{name} N={len(rows)} radius max={max(d)} median={np.median(d):g} changed primary={np.sum((x!=p).any(axis=1))}')
    for label,a,b in obs:
        print(f'{label:>8} {a.mean(): .5f} {se(a):.5f} {b.mean(): .5f} {se(b):.5f} {(a-b).mean(): .5f} {se(a-b):.5f}')
    a,b=col(x),col(p)
    print(f"C(Abel)  {a[0]: .5f} {a[1]:.5f} {b[0]: .5f} {b[1]:.5f}")
for name in sys.argv[1:]:
    process(name)
