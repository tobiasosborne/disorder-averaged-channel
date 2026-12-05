"""Small two-dimensional formula checks independent of the production diagonalization path."""
import numpy as np
from scipy.linalg import expm, eigh
from sample import SEED, SIGMA, core, geometry
from analyze import hierarchy
from weighted_count import models

hop, radius = geometry(3)
n = len(radius)
src = np.eye(n)[:,n//2]
v = np.random.default_rng(SEED).standard_normal(n)
t = .81
h = hop + np.diag(SIGMA*v)
base = expm(-1j*t*h)
manual = np.zeros((n,n),complex)
for k in range(n):
    eps = 2.e-5
    perturb = np.zeros_like(h)
    perturb[k,k] = SIGMA*eps
    plus = expm(-1j*t*(h+perturb)) @ src
    minus = expm(-1j*t*(h-perturb)) @ src
    manual[:,k] = (base.conj().T @ (plus-minus))/(2*eps*(-1j*SIGMA*t))

energy, columns = eigh(h,driver='evd')
matrices = np.zeros((1,n,n))
means = np.zeros((1,n))
core(matrices, means, np.zeros((1,6)), 0, t, np.asfortranarray(columns.T),
     columns[n//2], energy[:,None]-energy[None,:], radius)
lower = matrices[0]
gram = lower + np.tril(lower,-1).T
fd_gram = (manual.conj().T @ manual).real
gram_error = np.max(abs(fd_gram-gram))
mean_error = np.max(abs(manual[n//2].real-means[0]))
print('3 by 3 central finite-difference Gram max defect',gram_error)
print('3 by 3 central finite-difference mean max defect',mean_error)
assert gram_error < 2.e-9 and mean_error < 2.e-9

h_zero = np.diag(SIGMA*v)
energy, columns = eigh(h_zero,driver='evd')
matrices.fill(0.)
means.fill(0.)
core(matrices, means, np.zeros((1,6)), 0, t, np.asfortranarray(columns.T),
     columns[n//2], energy[:,None]-energy[None,:], radius)
assert np.allclose(matrices[0],np.outer(src,src))
assert np.allclose(means[0],src)
print('Decoupled calculation gives G/(sigma*t)^2 equal to |o><o> before centering, zero afterward')

for h in hierarchy(25):
    defect = np.max(abs(h @ h.T-np.eye(len(h))))
    print('Hierarchy axes',len(h),'max orthogonality defect',defect)
    assert defect < 3.e-14

for eps, score, mass, log_keys, _ in models(np.array([1.])):
    # For q=1/2, level 0,...,K retains mass 1-2^(-K-1).
    levels = int(np.ceil(np.log2(1/eps)))
    assert np.isclose(mass,1.-2.**(-levels)) and np.isclose(log_keys,np.log10(levels))
    print('One-mode geometric count',eps,levels,score)
