"""Time-domain product-grid spectra from real Chebyshev recurrence."""
import argparse
import json
from time import perf_counter

import numpy as np
from scipy import special
from core import (NATIVE_SEEDS, RAW, SIGMA, TARGETS, Patch, fields, native,
                  normalized_eigen, ptr, scalar_spectra)

TIMES = np.array([4.,8.,16.,32.,64.])


def time_amplitudes(patch,left,right,pairs,landings,times=TIMES):
    maxima = np.maximum(np.max(np.abs(left),axis=1)[pairs[:,0]],
                        np.max(np.abs(right),axis=1)[pairs[:,1]])
    scale = np.ceil(maxima+4)
    unique, scale_idx = np.unique(scale,return_inverse=True)
    argument = unique[-1]*max(times)
    degree = int(np.ceil(argument+60+16*argument**(1/3)))
    k = np.arange(degree+1)
    weights = special.jv(k,unique[:,None,None]*times[None,:,None]).astype(complex)
    weights[...,1:] *= 2
    weights *= (-1j)**(k%4)
    weights[np.abs(weights)<1e-18] = 0
    scale_idx = np.ascontiguousarray(scale_idx,dtype=np.int32)
    weights = np.ascontiguousarray(weights)
    values = np.zeros((len(times),len(pairs),len(landings)),complex)
    native().propagate(len(pairs),patch.west+patch.east+1,2*patch.height+1,
                       patch.origin,degree,len(times),len(landings),ptr(patch.lmap),
                       ptr(patch.rmap),ptr(left),ptr(right),left.shape[1],right.shape[1],
                       ptr(pairs),ptr(landings),ptr(scale),
                       ptr(scale_idx),ptr(weights),
                       ptr(values))
    return values, degree


def routed(values, split):
    n = len(values)
    spectra = {}
    blocks = {"full": values, "first": values[:n//2,:n//2], "second": values[n//2:,n//2:]}
    for key, block in blocks.items():
        m = len(block)
        a = block.reshape(m,m*block.shape[2]) if split == "right" else block.transpose(0,2,1).reshape(-1,m)
        gram = a@a.conj().T if split == "right" else a.conj().T@a
        spectra[key] = normalized_eigen(gram)/m**2
    return spectra


def run(l,n,sigma,exterior):
    path = RAW/f"time_{l}_{n}_{sigma:g}_{int(exterior)}.npz"
    if path.exists():
        return
    start = perf_counter()
    patch = Patch(l,l,l)
    left,right = patch.sides(*(fields(patch,n,s,sigma) for s in NATIVE_SEEDS))
    wants = patch.targets(TARGETS)
    landings = [patch.lookup[s] for s in wants]
    if exterior:
        landings += list(patch.left[patch.ext_l])+list(patch.right[patch.ext_r])
    pairs = np.ascontiguousarray(np.indices((n,n)).reshape(2,-1).T,dtype=np.int32)
    values,degree = time_amplitudes(patch,left,right,pairs,np.asarray(landings,np.int32))
    values = values.reshape(len(TIMES),n,n,len(landings))
    saved = {}
    for ti,(t,row) in enumerate(zip(TIMES,values)):
        for x,target in enumerate(wants):
            for block,spectrum in scalar_spectra(row[:,:,x]).items():
                saved[f"t{t:g}_scalar_{target[0]}_{target[1]}_{block}"] = spectrum
        if exterior:
            border = len(wants)+len(patch.ext_l)
            left_s = routed(row[:,:,len(wants):border],"left")
            right_s = routed(row[:,:,border:],"right")
            for key, ls in left_s.items():
                saved[f"t{t:g}_exterior_all_{key}"] = np.sort(np.r_[ls,right_s[key]])[::-1]
    meta = dict(height=l,W=2*l+1,n=n,sigma=sigma,exterior=exterior,
                seeds=NATIVE_SEEDS,max_degree=degree,seconds=perf_counter()-start)
    np.savez_compressed(path,meta=json.dumps(meta),**saved)
    print(path.name, f"{meta['seconds']:.2f} s", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--vector",action="store_true")
    args = parser.parse_args()
    if args.vector:
        for l,n in [(12,48),(20,32),(20,48)]:
            run(l,n,SIGMA,True)
    else:
        for l,n,sigma in [(4,128,SIGMA),(12,128,SIGMA),(20,96,SIGMA),(20,128,SIGMA),(12,64,6.),(12,64,12.)]:
            run(l,n,sigma,False)
