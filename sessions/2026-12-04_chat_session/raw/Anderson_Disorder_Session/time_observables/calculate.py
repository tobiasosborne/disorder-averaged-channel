"""Return probability for Gaussian site disorder. Run with Python, NumPy and SciPy."""
import argparse
import csv
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy import sparse
from scipy.special import iv, j0, jv, gammaln, roots_legendre

ROOT = Path(__file__).parent
TIMES = np.arange(21) / 8
STRENGTHS = (0.35, 1.5)
RADIUS = 9
HOP = 1.0

def clean_and_born(d, order=40, spatial_cutoff=20):
    """Return clean probability and coefficient of W^2 on the infinite lattice."""
    nodes, weights = roots_legendre(order)
    degrees = np.arange(spatial_cutoff + 1)
    multiplicities = np.where(degrees == 0, 1, 2)
    result = []
    for t in TIMES:
        s, w = t*(1+nodes)/2, t*weights/2
        a = jv(degrees, 2*HOP*s[:, None]) * jv(degrees, 2*HOP*(t-s[:, None]))
        paired = (a*multiplicities) @ a.T
        cross = w @ (paired**d) @ w
        f = j0(2*HOP*t)**d
        same = np.dot(w, (t-s) * (j0(2*HOP*s)*j0(2*HOP*(t-s)))**d)
        result.append((f*f, cross-2*f*same))
    return np.array(result).T

def free_matrix(d, radius):
    size = 2*radius+1
    line = sparse.diags([-HOP*np.ones(size-1)]*2, [-1,1], format='csr')
    mat = line
    for _ in range(1, d):
        mat = sparse.kronsum(mat, line, format='csr')
    return mat

def cheb_batch(kinetic, potential, d, times):
    sites, batch = potential.shape
    # Gershgorin encloses every sampled Hamiltonian including Gaussian tails.
    scale = 2*d*abs(HOP) + np.max(np.abs(potential))
    x = scale * max(times)
    degree = max(1,int(np.ceil(x)))
    # 2 sum_{k>degree}|J_k(x)|, using (x/2)^k/k! and a geometric bound.
    while x > 0 and (np.log(2)+(degree+1)*np.log(x/2)-gammaln(degree+2)
                      -np.log1p(-x/(2*(degree+2))) > np.log(1e-13)):
        degree += 1
    moments = np.empty((degree+1, batch))
    prev = np.zeros_like(potential)
    prev[sites//2] = 1
    curr = (kinetic @ prev + potential*prev)/scale
    moments[0] = 1
    moments[1] = curr[sites//2]
    for k in range(2,degree+1):
        prev, curr = curr, (2/scale)*(kinetic @ curr + potential*curr)-prev
        moments[k] = curr[sites//2]
    k = np.arange(degree+1)
    coeff = jv(k, times[:,None]*scale) * ((-1j)**k) * np.where(k==0,1,2)
    return abs(coeff @ moments)**2

def calculate(d, samples, batch):
    tic = perf_counter()
    kinetic = free_matrix(d, RADIUS)
    clean, born_coeff = clean_and_born(d)
    check = np.max(abs(np.array([clean,born_coeff])-clean_and_born(d,64,28)))
    born_seconds = perf_counter()-tic
    rng = np.random.default_rng(20261204+d)
    clean_check = np.max(abs(cheb_batch(kinetic,np.zeros((kinetic.shape[0],1)),d,TIMES)[:,0]-clean))
    accumulated = {W: [] for W in STRENGTHS}
    secs = {W: 0. for W in STRENGTHS}
    for start in range(0,samples,batch):
        g = rng.standard_normal((kinetic.shape[0], min(batch,samples-start)))
        for W in STRENGTHS:
            tic = perf_counter()
            accumulated[W].append(cheb_batch(kinetic,W*g,d,TIMES))
            secs[W] += perf_counter()-tic
    # Conservative counting: hopping expansion for return amplitude. Reflect
    # a closed walk after it first hits a specified exterior face. Its absolute
    # weight is at most the free positive walk weight, independently of V.
    box_bound = 4*d*iv(2*(RADIUS+1),2*HOP*TIMES)*iv(0,2*HOP*TIMES)**(d-1)
    with (ROOT/f'return_{d}d.csv').open('w',newline='') as f:
        out = csv.writer(f)
        out.writerow(['d','W_over_J','Jt','clean','W2_coefficient','order_W2','chebyshev_mean','standard_error','samples','box_bound'])
        for W in STRENGTHS:
            arr = np.concatenate(accumulated[W],axis=1)
            mean = arr.mean(axis=1)
            sem = arr.std(axis=1,ddof=1)/np.sqrt(samples)
            for i,t in enumerate(TIMES):
                out.writerow([d,W,t,clean[i],born_coeff[i],clean[i]+W**2*born_coeff[i],mean[i],sem[i],samples,box_bound[i]])
    print('d',d,'samples',samples,'seconds per W',secs,'analytic seconds, both quadratures',born_seconds,'quadrature refinement',check,'clean check',clean_check,'max box bound',max(box_bound),flush=True)

if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--dim',type=int,choices=(2,3),required=True)
    p.add_argument('--samples',type=int,default=1024)
    p.add_argument('--batch',type=int,default=16)
    a=p.parse_args()
    calculate(a.dim,a.samples,a.batch)
