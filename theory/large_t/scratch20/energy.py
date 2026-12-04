"""Finite energy quadrature of the full-line Abel observable, positive weights."""
import argparse
import numpy as np
from scipy.special import roots_legendre
from riccati import density

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--n',type=int,default=5)
    p.add_argument('--order',type=int,default=5)
    args = p.parse_args()
    nodes,weights = roots_legendre(args.order)
    d,xi = 9,.25
    for disorder,scale in [(2.309,1.309),(6.,2.292),(12.,3.056)]:
        h = 1/disorder
        eta = h/2*np.exp(-xi*scale*np.sqrt(d))
        ans = 0.
        for lo,hi in [(0,1),(1,2.5),(2.5,5),(5,12),(12,64),(64,200)]:
            for node,weight in zip(nodes,weights):
                E = lo+(hi-lo)*(node+1)/2
                ans += (hi-lo)*weight*density(h,eta,d,args.n,E)
        print(disorder,args.n,args.order,ans,flush=True)
