"""Infinite-lattice W^4 coefficient for the local return (J=1), in 2D and 3D."""
import argparse
import csv
from itertools import product
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy.special import jv, roots_legendre

PAIR_LABELS=((1,1,2,2),(1,2,1,2),(1,2,2,1))

def ordered_intervals(k, nodes, weights):
    if k==0:
        return np.ones((1,1)), np.ones(1)
    ids=np.array(list(product(range(len(nodes)),repeat=k)))
    v=nodes[ids]
    backwards=np.cumprod(v,axis=1)
    points=np.column_stack([np.zeros(len(v)),backwards[:,::-1],np.ones(len(v))])
    jac=np.prod(v**np.arange(k-1,-1,-1),axis=1)
    return np.diff(points,axis=1), np.prod(weights[ids],axis=1)*jac

def coefficient(t, q=8, radius=8):
    if t==0:
        return np.zeros(2)
    grid, weights=roots_legendre(q)
    grid, weights=(1+grid)/2,weights/2
    sites=np.arange(-radius,radius+1)
    x,y=np.meshgrid(sites,sites,indexing='ij')
    pos=[np.zeros(x.size,dtype=int),x.ravel(),y.ravel()]
    orders=np.arange(-2*radius,2*radius+1)
    total=np.zeros(2)
    for k,l in [(4,0),(3,1),(2,2)]:
        sk,wk=ordered_intervals(k,grid,weights)
        sl,wl=ordered_intervals(l,grid,weights)
        # One Cartesian quadrature with the empty branch contributing J_0(2t).
        intervals=np.column_stack((np.repeat(sk,len(sl),axis=0),np.tile(sl,(len(sk),1))))
        angular_weights=np.outer(wk,wl).ravel()
        unique, lookup=np.unique(intervals.ravel(),return_inverse=True)
        lookup=lookup.reshape(intervals.shape)
        table=jv(orders,2*t*unique[:,None])
        factor=(1 if k==l else 2)*((-1j)**k*(1j)**l).real*t**4
        for labels in PAIR_LABELS:
            edges=[]
            for branch in (labels[:k],labels[k:]):
                path=(0,)+branch+(0,)
                edges.extend(pos[v]-pos[u]+2*radius for u,v in zip(path,path[1:]))
            # Collapse repeated spatial patterns to reduce work for diagrams
            # that visit only one coordinate on either branch.
            for first in range(0,len(lookup),64):
                batch=lookup[first:first+64]
                term=np.ones((len(batch),x.size))
                for col,index in enumerate(edges):
                    term*=table[batch[:,col,None],index[None,:]]
                spatial=term.sum(axis=1)
                w=angular_weights[first:first+len(batch)]
                total+=factor*np.array([w @ spatial**d for d in (2,3)])
    return total

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--order',type=int,default=8)
    p.add_argument('--radius',type=int,default=8)
    p.add_argument('--step',type=int,default=1,help='stride across the grid of 21 times')
    a=p.parse_args()
    times=np.arange(21)[::a.step]/8
    out=Path(__file__).with_name(f'fourth_q{a.order}_r{a.radius}.csv')
    start=perf_counter()
    with out.open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['Jt','coefficient_2d','coefficient_3d'])
        for t in times:
            writer.writerow([t,*coefficient(t,a.order,a.radius)])
            f.flush()
    print(f'{len(times)} times, both dimensions: {perf_counter()-start:.3f} s',flush=True)
