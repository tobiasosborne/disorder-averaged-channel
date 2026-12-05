"""Schmidt spectra along a tagged surface column of an open half-patch."""
import json
from time import perf_counter

import numpy as np
from core import ETA, NATIVE_SEEDS, RAW, Patch, exterior_spectra, fields, half_data, join


for depth, cut, n in [(8,0,128),(20,0,256),(20,4,128),(20,8,128),(20,12,128)]:
    patch = Patch(0,20,20,cut=cut,south=depth)
    patch.ext_l = np.flatnonzero(patch.xy[patch.left,1]==0)
    patch.ext_r = np.flatnonzero(patch.xy[patch.right,1]==0)
    left,right = patch.sides(*(fields(patch,n,s) for s in NATIVE_SEEDS))
    for eta in ETA:
        path = RAW/f"boundary_{depth}_{cut}_{eta:g}_{n}.npz"
        if path.exists():
            continue
        start = perf_counter()
        data = half_data(patch,left,right,0.,eta,[],True)
        _, boundary = join(data,True)
        saved = {}
        for block, values in exterior_spectra(data,boundary,True).items():
            for kind,spectrum in zip(["all","left","right"],values):
                saved[f"boundary_{kind}_{block}"] = spectrum
        meta = dict(depth=depth,cut=cut,eta=eta,n=n,W=len(patch.lb),seeds=NATIVE_SEEDS,
                    seconds=perf_counter()-start)
        np.savez_compressed(path,meta=json.dumps(meta),**saved)
        print(path.name,f"{meta['seconds']:.2f} s",flush=True)
