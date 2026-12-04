"""Finite-volume identity test only. Execute with BLAS and OMP threads set to 1."""
import itertools
import numpy as np
from scipy.special import roots_jacobi
from scipy.spatial.distance import cdist

A = np.array([[0,1,0,1],[1,0,1,0],[0,1,0,1],[1,0,1,0]], dtype=float)
t, sigma = 0.9, 2.309

def simplex(n, order):
    """Stick breaking, dropped-coordinate Lebesgue measure."""
    weights = np.ones(1)
    remaining = np.ones(1)
    x = np.empty((1, 0))
    for k in range(n - 1):
        alpha = n - k - 2
        p, w = roots_jacobi(order, alpha, 0)
        p = (1 + p) / 2
        w /= 2 ** (alpha + 1)
        x = np.column_stack((np.repeat(x, order, axis=0), np.outer(remaining, p).ravel()))
        remaining = np.outer(remaining, 1 - p).ravel()
        weights = np.outer(weights, w).ravel()
    return np.column_stack((x, remaining)), weights

def integrate(order, modes):
    coords, coeffs = [], []
    for n in range(1,5):
        for sites in itertools.combinations(range(4), n):
            if 0 not in sites:
                continue
            bmat = 1j * t * A[np.ix_(sites, sites)]
            l, weights = simplex(n, order)
            angles = np.array(list(itertools.product(range(modes), repeat=n - 1)))
            z = np.column_stack((np.ones(len(angles)),np.exp(2j*np.pi*angles/modes)))
            rates = z * ((1/z) @ bmat.T)
            d = np.tile(-bmat,(len(z),1,1))
            for j in range(n):
                d[:,j,j] += rates[:,j]
            cof = np.ones((len(z),n),dtype=complex)
            for j in range(n):
                if n > 1:
                    cof[:,j] = (-1)**j * np.linalg.det(np.delete(np.delete(d,j,1),0,2))
            c = np.zeros((len(l),4),dtype=complex)
            for start in range(0,len(l),64):
                sl = slice(start,start+64)
                c[sl,sites] = np.exp(l[sl] @ rates.T) @ cof / len(z)
            coord = np.zeros_like(c.real)
            coord[:,sites] = l
            coords.append(coord)
            coeffs.append(c * weights[:,None])
    pts, w = np.vstack(coords), np.vstack(coeffs)
    result = np.zeros(4,dtype=complex)
    for start in range(0,len(pts),128):
        sl = slice(start,start+128)
        g = np.exp(-0.5*(t*sigma)**2*cdist(pts[sl],pts,'sqeuclidean'))
        result += np.sum(w[sl].conj() * (g @ w),axis=0)
    return result.real

def direct(n):
    rng = np.random.default_rng(763633)
    sums, sq = np.zeros(4), np.zeros(4)
    for _ in range(n//1024):
        h = np.tile(-A,(1024,1,1))
        h[:,np.arange(4),np.arange(4)] = sigma*rng.normal(size=(1024,4))
        e, u = np.linalg.eigh(h)
        p = abs(np.einsum('nxj,nj->nx',u,u[:,0,:]*np.exp(-1j*t*e)))**2
        sums += p.sum(axis=0)
        sq += (p*p).sum(axis=0)
    return sums/n, np.sqrt((sq/n-(sums/n)**2)/(n-1))

if __name__ == '__main__':
    np.set_printoptions(precision=9)
    for orders in [(6,12),(9,16)]:
        print('simplex order, angular modes', orders, integrate(*orders),flush=True)
    print('independent draws', 262144, 'means and marginal SEs', direct(262144))
