"""Independent check of REPORT2 table: infinite-time (diagonal-ensemble) kernel on a periodic
side-L square, Gaussian disorder, averaged over all launch sites via eigenvector autocorrelation.
Also evaluates formula (13) for C_d."""
import sys, math, numpy as np
from math import comb, factorial, pi, sqrt

def C(d):
    s = sum((-1)**j*comb(d,j)*(d-2*j)**(d-1) for j in range(d//2+1))
    return 2**(d-1)*pi/((2*pi)**(d/2)*sqrt(d+1))*s/factorial(d)
print("C_d:", {d: round(C(d),6) for d in (1,2,4,11)}, " sqrt(pi)/2=%.6f 1/sqrt3=%.6f" % (sqrt(pi)/2, 1/sqrt(3)))

def kernel(L, sigma, rng):
    N = L*L
    idx = np.arange(N).reshape(L, L)
    H = np.zeros((N, N))
    for sh, ax in ((1,0),(1,1)):
        nb = np.roll(idx, sh, axis=ax)
        H[idx.ravel(), nb.ravel()] = -1.0
        H[nb.ravel(), idx.ravel()] = -1.0
    H[np.arange(N), np.arange(N)] = sigma*rng.standard_normal(N)
    w, U = np.linalg.eigh(H)
    P = (U**2).T.reshape(N, L, L)                 # |u_j(x)|^2
    F = np.fft.rfft2(P)
    K = np.fft.irfft2((np.abs(F)**2).sum(0), s=(L, L))/N   # K(dx) = (1/N) sum_j sum_x p_j(x)p_j(x+dx)
    return K

def obs(K, L):
    Ks = np.fft.fftshift(K); c = L//2
    box = lambda R: Ks[c-R:c+R+1, c-R:c+R+1].sum()
    nb = (Ks[c+1,c]+Ks[c-1,c]+Ks[c,c+1]+Ks[c,c-1])/4
    return np.array([Ks[c,c], nb, 1-box(3), 1-box(10)])

L = int(sys.argv[1]); sigma = float(sys.argv[2]); nf = int(sys.argv[3])
rng = np.random.default_rng(20261204 + L + int(1000*sigma))
vals = np.array([obs(kernel(L, sigma, rng), L) for _ in range(nf)])
m = vals.mean(0); se = vals.std(0, ddof=1)/math.sqrt(nf)
print(f"L={L} sigma={sigma} fields={nf}: return {m[0]:.4f}({se[0]:.4f})  nbr {m[1]:.5f}({se[1]:.5f})  P3 {m[2]:.4f}({se[2]:.4f})  P10 {m[3]:.5f}({se[3]:.5f})")
