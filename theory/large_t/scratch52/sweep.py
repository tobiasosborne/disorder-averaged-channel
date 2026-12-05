"""Compressed shell proposals and a residual-based Abel enclosure."""
import argparse
import csv
import ctypes
from pathlib import Path
import sys
import time

import mpmath as mp
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scratch51"))
from shells import layer

iv = mp.iv
iv.dps = 45
run = ctypes.CDLL(str(HERE / "libshell52.so")).run_sweep
run.argtypes = [ctypes.c_int] + [ctypes.c_void_p]*3 + [ctypes.c_int] + [ctypes.c_void_p]*2 + [
    ctypes.c_int, ctypes.c_double, ctypes.c_double, ctypes.c_void_p]
run.restype = ctypes.c_int


def neighbors(p):
    x, y = p
    return ((x-1, y), (x+1, y), (x, y-1), (x, y+1))


def folded(r):
    if not r:
        return [(0, 0)]
    cyc = [(r-j,j) for j in range(r)] + [(-j,r-j) for j in range(r)] + [
        (-r+j,-j) for j in range(r)] + [(j,-r+j) for j in range(r)]
    return [cyc[k//2 if k % 2 == 0 else 4*r-(k+1)//2] for k in range(4*r)]


def setup(field, L):
    points = [p for r in range(L+1) for p in folded(r)]
    n = len(points)
    ix = {p: j for j,p in enumerate(points)}
    offsets = np.array([0] + [1+2*r*(r-1) for r in range(1,L+2)], np.int32)
    nb = np.array([[ix.get(t,n) for t in neighbors(p)] for p in points], np.int32)
    outer = np.array([[ix.get(t,n) for t in neighbors(p)] for p in layer(L+1)], np.int32)
    q = np.array([max(map(abs,p))>10 for p in points], np.uint8)
    v = np.array([field[p] for p in points])
    return offsets, nb, outer, q, v


def evaluate(field, L, b, width, shift):
    offsets, nb, outer, q, v = setup(field,L)
    data = np.zeros(8)
    rc = run(L, offsets.ctypes.data, nb.ctypes.data, outer.ctypes.data, len(outer), q.ctypes.data,
             v.ctypes.data, width, float(b.mid), shift, data.ctypes.data)
    if rc or not np.all(np.isfinite(data)):
        raise ArithmeticError(f'sweep failed at radius {L}: {rc}')
    k, pn, rn, defect, tail, cut, setup_s, refinements = data
    ep = iv.mpf(defect)
    er = 4*ep+iv.mpf(cut)
    # The norm measurements are rounded, with the established relative and absolute allowances.
    slack = iv.mpf('1e-9')
    tiny = iv.mpf('1e-125')
    p0, r0 = iv.mpf(pn), iv.mpf(rn)
    p_lo = max(iv.mpf(0), (p0*(1-slack)-ep-tiny).a)
    p_hi = iv.sqrt((p0*(1+slack)+ep+tiny)**2+iv.mpf(tail)**2).b
    d_lo = max(iv.mpf(0), ((r0*(1-slack)-er-tiny)/(2*b)).a)
    d_hi = (iv.sqrt((r0*(1+slack)+er+tiny)**2+(4*iv.mpf(tail))**2)/(2*b)).b
    center_lo = iv.sqrt(p_lo**2+(d_lo if L >= 20 else 0)**2)
    center_hi = iv.sqrt(p_hi**2+d_hi**2)
    low = max(iv.mpf(0), (center_lo-d_hi).a)**2
    high = min(iv.mpf(1), ((center_hi+d_hi)**2).b)
    factor = 10**13
    # mpmath interval endpoints are dyadics, extract their integer floor/ceiling exactly.
    def decimal_box(p, ceil):
        sign, mant, exp, _ = p._mpi_[0]
        num = (-1 if sign else 1)*mant*factor
        den = 1 << max(-exp,0)
        num <<= max(exp,0)
        return (-(-num//den) if ceil else num//den)
    return (int(k), pn**2, decimal_box(low.a,False), decimal_box(high.b,True),
            defect, tail, setup_s, int(refinements))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rate")
    parser.add_argument("count", type=int)
    parser.add_argument("--stride", type=int, required=True)
    parser.add_argument("--first", type=int, default=10)
    parser.add_argument("--cap", type=int, default=280)
    parser.add_argument("--seed", type=int, default=510000)
    parser.add_argument("--width", type=int, default=14)
    parser.add_argument("--shift", type=float, default=4.)
    args = parser.parse_args()
    b = iv.mpf(args.rate)/2
    out = csv.writer(sys.stdout)
    out.writerow("seed rate L sites terms open low high defect tail setup_seconds refinements elapsed_seconds".split())
    for seed in range(args.seed,args.seed+args.count):
        rng = np.random.default_rng(seed)
        field = {}
        low_bound, high_bound = 0, 10**13
        for L in range(args.cap+1):
            s = layer(L)
            field.update(zip(s,2.309*rng.standard_normal(len(s))))
            if L < args.first or (L-args.first)%args.stride:
                continue
            start = time.perf_counter()
            k,p,lo,hi,err,tail,setup_s,it = evaluate(field,L,b,args.width,args.shift)
            sec = time.perf_counter()-start
            low_bound, high_bound = max(low_bound, lo), min(high_bound, hi)
            if low_bound > high_bound:
                raise ArithmeticError(f"inconsistent prefix bounds at radius {L}")
            lo, hi = low_bound, high_bound
            out.writerow([seed,args.rate,L,len(field),k,p,f'{lo//10**13}.{lo%10**13:013d}',
                          f'{hi//10**13}.{hi%10**13:013d}',err,tail,setup_s,it,sec])
            sys.stdout.flush()
            if hi-lo <= 10**10:
                break


if __name__ == "__main__":
    main()
