"""Product-grid resolvent spectra. Each cell stores the Gram eigenvalues."""
import argparse
import json
from time import perf_counter

import numpy as np
from core import (ETA, NATIVE_SEEDS, RAW, SIGMA, TARGETS, Patch, exterior_spectra,
                  fields, half_data, join, scalar_spectra)


def make_cases(mode):
    if mode == "width":
        for l in [4,6,8,10,12,16,20]:
            for eta in ETA:
                yield f"square{l}", Patch(l,l,l), 1024 if l == 20 else 512, 0., eta, SIGMA, False
    if mode == "large":
        for l, widths in [(4, ETA), (20, [.1,.01])]:
            for eta in widths:
                yield f"large{l}", Patch(l,l,l), 2048, 0., eta, SIGMA, False
    if mode == "contrast":
        for sigma in [6.,12.]:
            for l in [4,12,20]:
                for eta in ETA:
                    yield f"contrast{l}", Patch(l,l,l), 512, 0., eta, sigma, False
    if mode == "energy":
        for e in [-2.,2.,4.,6.,8.]:
            for eta in ETA:
                yield "energy12", Patch(12,12,12), 512, e, eta, SIGMA, False
    if mode == "geometry":
        for depth in [5,9,13,17,20,28,40]:
            for eta in ETA:
                yield f"depth{depth}", Patch(20,depth,depth), 512, 0., eta, SIGMA, False
        for corner in [0,-2,-4,-8,-16]:
            for eta in ETA:
                yield f"corner{corner}", Patch(16,16,16,corner=corner), 512, 0., eta, SIGMA, False
    if mode == "exterior":
        for l in [11,12,16,20]:
            for eta in ETA:
                yield f"escape{l}", Patch(l,l,l), 256 if l == 20 else 128, 0., eta, SIGMA, True
        for cut in [5,10]:
            for eta in ETA:
                yield f"escape20c{cut}", Patch(20,20,20,cut=cut), 128, 0., eta, SIGMA, True


def run_case(label, patch, n, energy, eta, sigma, exterior):
    key = f"{label}_{sigma:g}_{energy:g}_{eta:g}_{n}"
    path = RAW / f"{key}.npz"
    if path.exists():
        return
    start = perf_counter()
    left, right = patch.sides(*(fields(patch,n,seed,sigma) for seed in NATIVE_SEEDS))
    wants = patch.targets(TARGETS)
    if n > 1024:
        wants = [t for t in wants if t in [(1,0),(11,0)]]
    data = half_data(patch,left,right,energy,eta,wants,exterior)
    result, boundary = join(data,exterior)
    saved = {}
    for target, matrix in zip(wants,result):
        for block, spectrum in scalar_spectra(matrix,n>1024).items():
            saved[f"scalar_{target[0]}_{target[1]}_{block}"] = spectrum
        # First-order two-sample projection SE for empirical squared norm.
        power = np.abs(matrix)**2
        saved[f"norm_se_{target[0]}_{target[1]}"] = np.sqrt(
            (power.mean(0).var(ddof=1)+power.mean(1).var(ddof=1))/n)
    if exterior:
        for block, values in exterior_spectra(data,boundary,True).items():
            for kind, spectrum in zip(["all","left","right"],values):
                saved[f"exterior_{kind}_{block}"] = spectrum
    meta = dict(label=label, height=patch.height, west=patch.west, east=patch.east,
                cut=patch.cut, corner=patch.corner, W=len(patch.lb), n=n, E=energy,
                eta=eta, sigma=sigma, seeds=NATIVE_SEEDS, seconds=perf_counter()-start)
    np.savez_compressed(path,meta=json.dumps(meta),**saved)
    print(key, f"{meta['seconds']:.2f} s", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("modes",nargs="+",choices=["width","large","energy","geometry","contrast","exterior"])
    parser.add_argument("--n",type=int)
    parser.add_argument("--part",default="0/1",help="zero-based part index / number of parts")
    args = parser.parse_args()
    part, parts = map(int,args.part.split("/"))
    for mode in args.modes:
        for index, case in enumerate(make_cases(mode)):
            if index%parts == part:
                label,patch,n,*rest = case
                run_case(label,patch,args.n or n,*rest)
