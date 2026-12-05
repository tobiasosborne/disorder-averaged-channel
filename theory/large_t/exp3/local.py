"""Paired disorder resampling along the seam, and single-site Hermite projections."""
import argparse
from time import perf_counter

import numpy as np
from scipy import special
from core import ETA, RAW, SIGMA, Patch, fields, sparse_solve

RESAMPLE_SEEDS = (440411, 440419)
SITE_SEED = 440601


def locality(n=512):
    patch = Patch(20,20,20)
    a,b = (fields(patch,n,s) for s in RESAMPLE_SEEDS)
    exterior = np.flatnonzero(np.max(np.abs(patch.xy),axis=1)>10)
    outputs = [patch.lookup[(1,0)],patch.lookup[(11,0)]]
    selections = [outputs[:1],outputs[1:],exterior]
    bands = [0,1,2,4,6,8,12,16]
    outside = np.abs(patch.xy[:,1])[None,:] > np.array(bands)[:,None]
    src = patch.source
    residual = np.empty((n,len(ETA),len(bands),len(selections)))
    power = np.empty((n,len(ETA),len(selections)))
    clock = perf_counter()
    for i,eta in enumerate(ETA):
        z = 1j*eta
        for j in range(n):
            target = sparse_solve(patch.hopping,a[j],z,src)
            power[j,i] = [np.sum(np.abs(target[select])**2) for select in selections]
            for k,mask in enumerate(outside):
                alt = sparse_solve(patch.hopping,np.where(mask,b[j],a[j]),z,src)
                dev = target-alt
                residual[j,i,k] = [np.sum(np.abs(dev[select])**2)/2 for select in selections]
        print("locality",eta,f"{perf_counter()-clock:.1f} s",flush=True)
    np.savez_compressed(RAW/"locality.npz",eta=ETA,bands=bands,seeds=RESAMPLE_SEEDS,
                        residual=residual,power=power)


def hermite_design(kmax):
    # Positive half-axis Fourier representation; centered exponent at t≈sqrt(k).
    nodes, weights = special.roots_legendre(576)
    end = np.sqrt(kmax)+12
    t = end*(nodes+1)/2
    orders = np.arange(1,kmax+1)
    design = np.exp(orders[None,:]*np.log(t[:,None])-.5*(t[:,None]**2+special.gammaln(orders+1)))
    return t, (weights*end/2)[:,None]*design


def site(n=384,kmax=1024):
    patch = Patch(20,20,20)
    potentials = fields(patch,n,SITE_SEED)
    points = [(r,0) for r in [0,1,2,4,8,11,16,20]]+[(1,r) for r in [2,4,8,12,16,20]]
    targets = [(1,0),(11,0)]
    sites = np.array([patch.lookup[p] for p in points])
    dest = np.array([patch.lookup[p] for p in targets])
    coefficients = np.empty((len(ETA),len(sites),n,len(dest),2),complex)
    t, design = hermite_design(kmax)
    totals = np.empty(coefficients.shape[:-1])
    tails = np.empty(coefficients.shape[:-1]+(kmax+1,))
    poles = np.empty((len(ETA),len(sites),n),complex)
    rhs = np.zeros((len(patch.xy),len(sites)+1), complex, order="F")
    rhs[sites,np.arange(len(sites))] = 1
    rhs[:,len(sites)] = patch.source
    clock = perf_counter()
    for i,eta in enumerate(ETA):
        for j,v in enumerate(potentials):
            resolvent = sparse_solve(patch.hopping,v,1j*eta,rhs)
            diagonal = resolvent[sites,np.arange(len(sites))]
            coupling = (resolvent[dest,:len(sites)] *
                        (resolvent[sites,len(sites)]/diagonal)).T
            poles[i,:,j] = (v[sites]-1/diagonal)/SIGMA
            coefficients[i,:,j,:,0] = resolvent[dest,len(sites)]-coupling
            coefficients[i,:,j,:,1] = coupling/(SIGMA*diagonal[:,None])
        for r,zeta in enumerate(poles[i]):
            c0 = 1j*np.sqrt(np.pi/2)*special.wofz(zeta/np.sqrt(2))
            centered = c0.imag/zeta.imag-np.abs(c0)**2
            coeff2 = np.abs(np.exp(1j*zeta[:,None]*t) @ design)**2
            var_tail = np.maximum(0.,centered[:,None] - np.column_stack(
                (np.zeros(n),np.cumsum(coeff2,axis=1))))
            a,b = coefficients[i,r].transpose(2,0,1)
            totals[i,r] = np.abs(a+b*c0[:,None])**2 + abs(b)**2*centered[:,None]
            tails[i,r] = abs(b[:,:,None])**2*var_tail[:,None,:]
        print("site",eta,f"{perf_counter()-clock:.1f} s",flush=True)
    np.savez_compressed(RAW/"site.npz",eta=ETA,points=points,targets=targets,seed=SITE_SEED,
                        poles=poles,coefficients=coefficients,totals=totals,tails=tails)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("part",choices=["site","locality"])
    args = parser.parse_args()
    globals()[args.part]()
