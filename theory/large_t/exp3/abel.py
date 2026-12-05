"""Deterministic finite-dictionary cut contraction and independent spectral Monte Carlo."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import repeat
from time import perf_counter

import numpy as np
from scipy import linalg, special
from scipy.stats import qmc
from core import RAW, SIGMA, Patch, exterior_spectra, fields, half_data, join

RATES = np.array([1.,.3,.1,.03,.01])
ED_SEED = 440801
QUAD_SEEDS = (440811,440821)
RANKS = np.array([1,2,4,8,16,32,64,128,256,512])
PATCH = Patch(12,12,12)


HOPPING = PATCH.hopping.toarray()
EXTERIOR = np.max(np.abs(PATCH.xy),axis=1)>10


def spectral_one(potential):
    h = HOPPING.copy(order="F")
    h.flat[::len(h)+1] = potential
    e,u = linalg.eigh(h,overwrite_a=True,check_finite=False,driver="evd")
    gaps = e[:,None]-e[None,:]
    marks = u[EXTERIOR]*u[PATCH.origin]
    products = marks.T@marks
    return np.array([np.sum(products/(1+(gaps/rate)**2)) for rate in RATES])


def direct(n=1024):
    potentials = fields(PATCH,n,ED_SEED)
    values = np.empty((n,len(RATES)))
    for i, potential in enumerate(potentials):
        values[i] = spectral_one(potential)
        if (i+1)%128 == 0:
            print("ED",i+1, values[:i+1].mean(axis=0),flush=True)
    np.savez_compressed(RAW/"abel_ed.npz", rates=RATES, seed=ED_SEED, values=values)


def checked_dictionary(n, workers):
    left,right = [dictionary(ids,n,seed) for ids,seed in zip(
        (PATCH.left,PATCH.right),QUAD_SEEDS)]
    potentials = np.empty((n*n,len(PATCH.xy)))
    potentials[:,PATCH.left] = np.repeat(left,n,axis=0)
    potentials[:,PATCH.right] = np.tile(right,(n,1))
    # Global sign changes leave the spectral observable unchanged, so use one
    # representative from each orbit of that involution.
    indices = np.flatnonzero(np.arange(n*n)//n%2==0)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        values = np.array(list(pool.map(spectral_one,potentials[indices],chunksize=4)))
    np.savez_compressed(RAW/f"abel_dictionary_ed_{n}.npz",rates=RATES,indices=indices,
                        left=left,right=right,values=values,seeds=QUAD_SEEDS)
    print("SAME-DICTIONARY ED",n,values.mean(axis=0),flush=True)


def dictionary(indices, n, seed):
    xy = PATCH.xy[indices]
    order = np.lexsort((xy[:,1],xy[:,0],np.sum(xy**2,axis=1)))
    rule = qmc.Sobol(d=len(indices),scramble=True,rng=np.random.default_rng(seed))
    q = SIGMA*special.ndtri(rule.random_base2(int(np.log2(n))-1))
    v = np.empty((n,len(indices)))
    v[::2,order] = q
    v[1::2,order] = -q
    return v


def energy(x, eta, left, right, split):
    data = half_data(PATCH,left,right,x,eta,[],True)
    _, contact = join(data,True)
    out = {}
    for key, (eig,*_) in exterior_spectra(data,contact,split).items():
        out[key] = np.r_[eig.sum(),np.cumsum(eig)[np.minimum(RANKS,len(eig))-1]]
    return out


def contract(rate, n, grid, workers):
    path = RAW/f"abel_contract_{rate:g}_{n}_{grid:g}.npz"
    if path.exists():
        return
    clock = perf_counter()
    eta = rate/2
    # Positive half energy axis. Antithetic dictionaries make the trace even.
    cutoff = 15.
    intervals = int(np.ceil(cutoff/(eta*grid)))
    e = np.linspace(0,cutoff,intervals+1)
    left,right = [dictionary(ids,n,seed) for ids,seed in zip(
        (PATCH.left,PATCH.right),QUAD_SEEDS)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        out = list(pool.map(energy,e,repeat(eta),repeat(left),repeat(right),repeat(True),chunksize=4))
    grids = {key: np.stack([row[key] for row in out]) for key in out[0]}
    np.savez_compressed(path, rate=rate,ranks=RANKS,energies=e,seeds=QUAD_SEEDS,
                        left=left,right=right,**grids)
    estimate = 2*eta/np.pi*np.trapezoid(grids["full"],e,axis=0)
    print(path.name,f"{perf_counter()-clock:.1f} s",estimate,flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("part",choices=["direct","contract","control"])
    parser.add_argument("--workers",type=int,default=2)
    parser.add_argument("--n",type=int)
    parser.add_argument("--grid",type=float,default=1.5)
    parser.add_argument("--rates",type=float,nargs="+",default=RATES)
    args = parser.parse_args()
    if args.part == "direct":
        direct(args.n or 1024)
    elif args.part == "control":
        checked_dictionary(args.n or 32,args.workers)
    else:
        for rate in args.rates:
            contract(rate,args.n or (64 if rate>=.1 else 32),args.grid,args.workers)
