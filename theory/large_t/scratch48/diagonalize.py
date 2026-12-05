"""Sample exact-in-fibre (up to floating point) banded diagonalization."""
import argparse
import csv
import numpy as np
from scipy.linalg import eig_banded

p=argparse.ArgumentParser()
p.add_argument('radius',type=int)
p.add_argument('samples',type=int)
p.add_argument('seed',type=int)
p.add_argument('output')
args=p.parse_args()
r=args.radius
w=2*r+1
n=w*w
ab=np.zeros((w+1,n))
ab[1,:-1]=-1
ab[1,w-1::w]=0
ab[w,:-w]=-1
ix=np.arange(-r,r+1)
far=np.maximum(abs(ix[:,None]),abs(ix[None,:])).reshape(-1)>10
rng=np.random.default_rng(args.seed)
z=np.linspace(0,6,13)
with open(args.output,'w',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['sample',*[f'{t:g}' for t in z]])
    for i in range(args.samples):
        ab[0]=(2309/1000)*rng.standard_normal(n)
        e,u=eig_banded(ab,lower=True,check_finite=False)
        amplitudes=u[far]@(u[n//2,:,None]*np.exp(-1j*e[:,None]*z))
        writer.writerow([i,*np.sum(abs(amplitudes)**2,axis=0)])
        f.flush()
