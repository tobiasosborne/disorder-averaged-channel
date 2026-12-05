"""One-centre stationary solutions; integer checks give centres of contraction balls."""
import numpy as np
from scipy.sparse import diags, eye, kron
from scipy.sparse.linalg import spsolve
from scipy.stats import poisson

def certify(w, b_im, side):
    # b=8+i*b_im/200, round each approximate component to an exact Gaussian rational.
    scale = 10**10
    a = [int(round(z.real*scale)) for z in w]
    c = [int(round(z.imag*scale)) for z in w]
    assert scale % 200 == 0
    br, bi = 8*scale, b_im*(scale//200)
    for i, (x, y) in enumerate(zip(a,c)):
        ns = [j for j in (i-side,i+side) if 0 <= j < side**2]
        if i%side: ns.append(i-1)
        if i%side < side-1: ns.append(i+1)
        re = (br*x-bi*y)*scale - sum(a[j] for j in ns)*scale**2 - x**3+3*x*y*y
        im = (br*y+bi*x)*scale - sum(c[j] for j in ns)*scale**2 - 3*x*x*y+y**3
        assert (abs(re)+abs(im))*10**7 < scale**3
        assert abs(br*scale-3*(x*x-y*y)) > 6*scale**2
        assert (x*x+y*y) < (3*scale)**2
        if i != side**2//2: assert (x*x+y*y)*10000 < (49*scale)**2
        else:
            assert 2*x > 5*scale
            assert 10000*(x*x+y*y) < (274*scale)**2
        if b_im == 0: assert y == 0
    print('exact rational checks passed')

def main():
    side = 43
    n = side**2
    center = n//2
    off = np.ones(side-1)
    line = diags([off,off],[-1,1],shape=(side,side))
    A = kron(eye(side),line) + kron(line,eye(side))
    for k in (0,-100,-10,-1):
        b = 8 + 1j*k/200
        w = np.zeros(n,complex)
        w[center] = np.sqrt(b)
        for _ in range(12):
            w -= spsolve((diags(b-3*w*w)-A).tocsc(), b*w-A@w-w**3)
        certify(w,k,side)
        intens = abs(w)**2
        intens /= intens.sum()
        coord = np.arange(side) - side//2
        outside = np.maximum(abs(coord[:,None]),abs(coord)) > 10
        print('single-profile exterior mass', intens.reshape(side,side)[outside].sum())
        print('b, centre, neighbour, peak density, IPR, action at real b, residual')
        print(b,w[center],w[center+1],intens[center], intens@intens,
              np.sum(w.real**4)/(2*2.309**2) if k == 0 else None,
              np.max(abs(b*w-A@w-w**3)))
    energies = -2*np.cos(np.pi*np.arange(1,side+1)/(side+1))
    print('soft eigenvectors', [np.sum(abs(energies[:,None]+energies) <= a/2+1e-12) for a in (1,.1,.01)])
    for jt in (1,10,100):
        print('Hermite levels',jt,[int(poisson.ppf(.999,(2.309*jt*k)**2))+1 for k in (1,.5)])

if __name__ == '__main__':
    main()
