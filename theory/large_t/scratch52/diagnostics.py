"""Sampled positive-height surface ranks and cylinder depth checks."""
import argparse
import csv
import sys
import time

import numpy as np
from scipy import linalg, sparse
from scipy.sparse.linalg import splu

from sweep import folded, layer, neighbors

HEIGHTS = (0.5, 0.15, 0.05, 0.015)
TOLS = (1e-2, 1e-3, 1e-4)


def ranks(block):
    sv = linalg.svdvals(block)
    return [int(np.sum(sv > tol)) for tol in TOLS]


def emit(out, tag, seed, width, depth, b, label, vals):
    out.writerow([tag, seed, width, depth, b, label, *vals])
    sys.stdout.flush()


def periodic(fields, b):
    length = fields.shape[1]
    g = np.zeros((length, length), complex)
    for v in fields[::-1]:
        left = g + np.roll(g, -1, axis=0)
        load = left + np.roll(left, -1, axis=1)
        g = linalg.inv(np.diag(v-1j*b)-load, check_finite=False)
    return g


def cylinder(out):
    for seed in range(520100, 520106):
        rng = np.random.default_rng(seed)
        all_fields = 2.309*rng.standard_normal((768,128))
        for length in (64,128):
            fields = all_fields[:,:length]
            for b in HEIGHTS:
                g = periodic(fields,b)
                shorter = periodic(fields[:384],b)
                emit(out,"cyl",seed,length,768,b,"depth_diff",
                     [np.max(np.abs(g-shorter)),np.linalg.norm(g-shorter,"fro")])
                emit(out,"cyl",seed,length,768,b,"diag_quantiles",
                     np.quantile(g.diagonal().imag,[.1,.5,.9]))
                mid = length//2
                emit(out,"cyl",seed,length,768,b,"two_seams",ranks(g[:mid,mid:]))
                ix = np.arange(mid//2,mid+mid//2)
                double = len(ix)//2
                emit(out,"cyl",seed,length,768,b,"one_cut",
                     ranks(g[np.ix_(ix[:double],ix[double:])]))
                for d in (1,2,4,8,12,16,24,32):
                    vals = np.maximum(1e-300,np.abs(g[np.arange(length),(np.arange(length)+d)%length]))
                    emit(out,"cyl",seed,length,768,b,f"log_abs_d{d}",
                         [np.mean(np.log(vals)), np.median(np.log(vals))])


def diamond_g(v, n_shell, nb, b):
    rows, slots = np.nonzero(nb != len(v))
    cols = nb[rows,slots]
    matrix = sparse.diags(v-1j*b,format="csc")-sparse.csc_matrix(
        (np.ones(len(rows)),(rows,cols)),shape=(len(v),len(v)))
    fac = splu(matrix,permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0)
    result = np.empty((n_shell,n_shell), complex)
    for start in range(0,n_shell,24):
        stop = min(start+24,n_shell)
        basis = np.zeros((len(v),stop-start), complex, order="F")
        basis[np.arange(start,stop),np.arange(stop-start)] = 1
        solved = fac.solve(basis)
        if np.max(np.abs(matrix @ solved-basis)) > 1e-8:
            raise ArithmeticError("large diagnostic solve residual")
        result[:,start:stop] = solved[:n_shell]
    return result


def annulus(field, radius, depth):
    cyclic = [folded(radius)[2*j if j<2*radius else 2*(4*radius-j)-1]
              for j in range(4*radius)]
    points = cyclic+[p for r in range(radius+1,radius+depth+1) for p in layer(r)]
    ix = {p:j for j,p in enumerate(points)}
    n = len(points)
    nb = np.array([[ix.get(t,n) for t in neighbors(p)] for p in points], np.int32)
    return np.array([field[p] for p in points]), nb


def diamond(out):
    # Reuse the same frozen plane across radii and compare depths on a subset.
    for seed in (520200, 520201):
        rng = np.random.default_rng(seed)
        field = {}
        for r in range(130+96):
            pts = layer(r)
            field.update(zip(pts,2.309*rng.standard_normal(len(pts))))
        for radius in (65,97,129):
            depth = 48
            v,nb = annulus(field,radius,depth)
            for b in HEIGHTS:
                t0 = time.perf_counter()
                g = diamond_g(v,4*radius,nb,b)
                for edge in range(4):
                    # Edge positions j=1..r-1. Compare balanced tangential windows
                    # (radius 32 around cut when available) and full edge splits.
                    base = edge*radius
                    for j in (8,16,radius//2):
                        ll,ur = max(1,j-31), min(radius,j+33)
                        emit(out,"dia",seed,radius,depth,b,f"edge{edge}_j{j}",
                             ranks(g[base+ll:base+j+1,base+j+1:base+ur]))
                    j = radius//2
                    emit(out,"dia",seed,radius,depth,b,f"edge{edge}_full",
                         ranks(g[base+1:base+j+1,base+j+1:base+radius]))
                emit(out,"dia",seed,radius,depth,b,"two_seams",
                     ranks(g[:2*radius,2*radius:]))
                emit(out,"dia",seed,radius,depth,b,"seconds",[time.perf_counter()-t0])
                if seed == 520200 and radius == 65 and b == .015:
                    # Only the first face and the same prefix of the field are compared.
                    v2,nb2=annulus(field,radius,96)
                    g2=diamond_g(v2,4*radius,nb2,b)
                    emit(out,"dia",seed,radius,96,b,"depth_diff",
                         [np.max(np.abs(g-g2)),np.linalg.norm(g-g2,"fro")])
                    emit(out,"dia",seed,radius,96,b,"two_seams",
                         ranks(g2[:2*radius,2*radius:]))


def deep_diamond(out):
    seed=520200
    rng=np.random.default_rng(seed)
    field={}
    for r in range(129+192+1):
        pts=layer(r)
        field.update(zip(pts,2.309*rng.standard_normal(len(pts))))
    for radius in (65,129):
        for b in (.05,.015):
            prev=None
            for depth in (48,96,192):
                t0=time.perf_counter()
                v,nb=annulus(field,radius,depth)
                g=diamond_g(v,4*radius,nb,b)
                emit(out,"deep",seed,radius,depth,b,"two_seams",ranks(g[:2*radius,2*radius:]))
                if prev is not None:
                    emit(out,"deep",seed,radius,depth,b,"depth_diff",
                         [np.max(np.abs(g-prev)),np.linalg.norm(g-prev,"fro")])
                emit(out,"deep",seed,radius,depth,b,"seconds",[time.perf_counter()-t0])
                prev=g


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("geometry",choices=["cylinder","diamond","deep"])
    args=p.parse_args()
    out=csv.writer(sys.stdout)
    out.writerow("geometry seed size depth b statistic values".split())
    {"cylinder": cylinder, "diamond": diamond, "deep": deep_diamond}[args.geometry](out)
