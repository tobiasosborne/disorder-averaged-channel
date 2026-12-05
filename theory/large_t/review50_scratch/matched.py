"""Recompute the 25-square Gram on the same 200 seeds as the published 33-square spectrum."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh
from sample import SEED, SIGMA, MASTER, core, geometry
from analyze import permutations, spectrum, fraction, ranks
n = 625
ts = (4.7,64.)
grams = np.zeros((2,n,n))
means = np.zeros((2,n))
hop, radius = geometry(25)
work=Path(__file__).resolve().parent
for batch in map(int,sys.argv[1:]):
    for k in range(50):
        rng = np.random.default_rng(np.random.SeedSequence([SEED,batch,k]))
        field = rng.standard_normal((MASTER,MASTER))[8:33,8:33]
        hop[np.diag_indices(n)] = SIGMA*field.ravel()
        energy, cols = eigh(hop, driver='evd',check_finite=False)
        vectors = np.asfortranarray(cols.T)
        for j,t in enumerate(ts):
            core(grams,means,np.zeros((2,6)),j,t,vectors,vectors[:,n//2],energy[:,None]-energy[None,:],radius)
    np.savez(work/f"matched-{batch}.npz", grams=grams,means=means)
    grams.fill(0)
    means.fill(0)
if len(sys.argv)>1:
    sys.exit(0)
for batch in range(4):
    with np.load(work/f"matched-{batch}.npz") as saved:
        grams+=saved["grams"]
        means+=saved["means"]
for t,lo,mu in zip(ts,grams/200,means/200):
    full=lo+np.tril(lo,-1).T
    perms=list(permutations(25))
    gram=np.mean([full[np.ix_(p,p)] for p in perms],axis=0)
    mean=np.mean([mu[p] for p in perms],axis=0)
    spec=spectrum(gram,mean,(SIGMA*t)**2)
    print(t, spec.sum(axis=1),ranks(fraction(spec)).tolist(),flush=True)
