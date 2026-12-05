"""REPORT51 age + cumulative-prefix sampler on seeded rounded inputs."""
import csv
import ctypes
import math
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
run = ctypes.CDLL(str(HERE / 'time.so')).evolve54
run.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_double,
                ctypes.c_void_p, ctypes.c_void_p]
run.restype = ctypes.c_int

def layer(r):
    if r == 0:
        return [(0, 0)]
    return ([(x, -r) for x in range(-r, r+1)]
            + [(x, y) for y in range(-r+1, r) for x in (-r, r)]
            + [(x, r) for x in range(-r, r+1)])

def solve(field, L, t):
    V = np.array([[field[x,y] for x in range(-L,L+1)] for y in range(-L,L+1)])
    out = np.empty_like(V)
    err = np.zeros(3)
    if run(L, V.ctypes.data, t, out.ctypes.data, err.ctypes.data):
        raise ArithmeticError('time propagation guard')
    if not np.all(np.isfinite(out)) or not np.isfinite(err[0]) or out.sum() > 1.00001:
        raise ArithmeticError('nonfinite or excessive norm')
    flux, steps, _ = err
    step_error = 2e-13
    # Deliberately loose outward budgets, documented in the report.
    patch_error = 3*steps*step_error + 2e-12
    full_error = 2*(flux*1.00001 + (steps+t)*step_error) + 2e-12
    return out, patch_error, full_error

def pick(p, L, t, U, eps):
    if np.finfo(np.longdouble).nmant < 63:
        raise ArithmeticError("prefix summation precision guard")
    points = [xy for r in range(L+1) for xy in layer(r)]
    j = np.array(points)+L
    cdf = np.cumsum(p[j[:,1],j[:,0]], dtype=np.longdouble)
    k = np.searchsorted(cdf, U)
    if k==len(points) or cdf[k]-eps <= U or (k and cdf[k-1]+eps >= U):
        return None
    return points[k]

def draw(t, U, seed, w):
    rng = np.random.default_rng(seed)
    field = {}
    seen = -1
    patch = None
    def reveal(L):
        nonlocal seen
        for r in range(seen+1,L+1):
            points = layer(r)
            field.update(zip(points, w*rng.standard_normal(len(points))))
        seen=L
    reveal(11)
    vals, ep, ef = solve(field,11,t)
    patch = pick(vals,11,t,U,ep)
    if patch is None:
        raise ArithmeticError('patch rounding undecided')
    site = pick(vals,11,t,U,ef)
    L=11
    if site is not None:
        return site, patch, L
    L=max(17,11+math.ceil(.32*t))
    while L<=300:
        reveal(L)
        vals, ep, ef=solve(field,L,t)
        # Uniform factorial bound from REPORT51 can sharpen the residual.
        fact = math.prod(t/k for k in range(1,L+2))
        if 1e-280 < fact < .03:
            ef=min(ef, ep+6*fact)
        site=pick(vals,L,t,U,ef)
        if site is not None:
            return site, patch, L
        L=int(1.35*L)+1
    raise ArithmeticError(f'landing undecided at radius cap (age {t})')

def main():
    rate, count, base = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    w=float(sys.argv[4]) if len(sys.argv)>4 else 2.309
    hop=float(sys.argv[5]) if len(sys.argv)>5 else None
    writer=csv.writer(sys.stdout)
    writer.writerow('index t U Ua seed seeda x y px py L xa ya pxa pya La'.split())
    rng=np.random.default_rng(base)
    for i in range(count):
        age=-math.log1p(-rng.random())/rate if hop is None else hop
        u,ua=rng.random(2)
        seed=base*10000+2*i+1
        site,patch,L=draw(age,u,seed,w)
        if hop is None:
            sa,pa,La=draw(age,ua,seed+1,w)
        else:
            sa=pa=('',''); La=''
        writer.writerow([i,age,u,ua,seed,seed+1,*site,*patch,L,*sa,*pa,La])
        sys.stdout.flush()
if __name__=='__main__':
    main()
