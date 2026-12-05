"""Independent finite Abel recurrence, with directed rounding of all certificates.

The solver only proposes vectors. We verify them using directed sparse residuals.
Freeze the IEEE potentials, but use the exact rational clock rate.
"""
from pathlib import Path
import argparse
import csv
import ctypes
from fractions import Fraction
import math
import mpmath as mp
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

HERE = Path(__file__).resolve().parent
mp.iv.dps = 45
iv = mp.iv
check = ctypes.CDLL(str(HERE / 'libdirected.so')).verify
check.argtypes = [ctypes.c_int]*2 + [ctypes.c_void_p]*8 + [ctypes.c_double]*2 + [ctypes.c_void_p]
check.restype = ctypes.c_int

def sites_at(radius):
    # Reconstruct only the published seed-to-site convention.
    if radius == 0:
        return [(0, 0)]
    points = []
    for x in range(-radius, radius+1):
        y = radius-abs(x)
        points.append((x, -y))
        if y:
            points.append((x, y))
    return points

def neighbors(site):
    x, y = site
    return ((x-1, y), (x+1, y), (x, y-1), (x, y+1))

def maxrad(site):
    return max(map(abs, site))

def setup(seed, shape, radius):
    rng = np.random.default_rng(seed)
    potentials = {}
    for shell in range(radius+1 if shape == 'diamond' else 2*radius+1):
        points = sites_at(shell)
        potentials.update(zip(points, rng.standard_normal(len(points))*2.309))
    sites = sorted(p for p in potentials if shape == 'diamond' or maxrad(p) <= radius)
    n = len(sites)
    index = {p: j for j, p in enumerate(sites)}
    missing = sorted({q for p in sites for q in neighbors(p) if q not in index})
    inner = np.array([[index.get(q, n) for q in neighbors(p)] for p in sites], dtype=np.int32)
    outer = np.array([[index.get(q, n) for q in neighbors(p)] for p in missing], dtype=np.int32)
    v = np.array([potentials[p] for p in sites])
    q = np.array([maxrad(p)>10 for p in sites], dtype=np.uint8)
    q_out = np.array([maxrad(p)>10 for p in missing], dtype=np.uint8)
    rows, slots = np.nonzero(inner != n)
    cols = inner[rows, slots]
    D = sparse.diags(4+1j*v, format='csc') + sparse.csc_matrix(
        (np.full(len(rows), -1j), (rows, cols)), shape=(n, n))
    return v, q, q_out, inner, outer, D, index[(0, 0)]

def fraction(value):
    sign, mantissa, exponent, _ = value
    return Fraction((-1)**sign * mantissa) * Fraction(2)**exponent

def report(enclosure, ndigits=13):
    scale = 10**ndigits
    lo, hi = map(fraction, enclosure._mpi_)
    low_i = math.floor(lo * scale)
    high_i = math.ceil(hi * scale)
    return Fraction(low_i, scale), Fraction(high_i, scale)

def positive_part(value):
    return max(value, iv.mpf(0))

def probability_interval(seed, shape, radius, rate, target):
    v, q, q_out, inner, outer, D, origin = setup(seed, shape, radius)
    n, m = len(v), len(outer)
    exact_rate = Fraction(rate)
    shift = exact_rate - 8
    coeff = float(shift)
    coefflo = coeff if Fraction(coeff) <= shift else math.nextafter(coeff, -math.inf)
    coeffhi = coeff if Fraction(coeff) >= shift else math.nextafter(coeff, math.inf)
    b = iv.mpf(exact_rate.numerator) / (2*exact_rate.denominator)
    a = 4-b
    scale = iv.sqrt(4*a*b)
    factor = splu(D, permc_spec='MMD_AT_PLUS_A')
    h = np.zeros(n, dtype=complex)
    h[origin] = 1
    w = np.zeros(n+1, dtype=complex)
    info = np.empty(9)
    update = iv.mpf(0)
    direct = iv.mpf(0)
    sums = [iv.mpf(0) for _ in range(3)]
    for k in range(1, 200001):
        w[:-1] = factor.solve(h)
        nxt = h + coeff*w[:-1]
        args = (inner, outer, q, q_out, v, w, h, nxt)
        if check(n, m, *(arr.ctypes.data for arr in args), coefflo, coeffhi, info.ctypes.data):
            raise RuntimeError('directed verification failed')
        if not np.all(np.isfinite(info)):
            raise ArithmeticError('nonfinite arithmetic in certificate')
        for j in range(3):
            sums[j] += iv.mpf([info[2*j], info[2*j+1]])
        solve_error = iv.sqrt(iv.mpf(info[6]))/4
        update += iv.sqrt(iv.mpf(info[7])) + 2*a*solve_error
        direct += scale*solve_error
        h = nxt
        if k % 16:
            continue
        if info[8] <= target**2:
            break
    else:
        raise RuntimeError('iteration cap')
    defect = (update+direct).b
    tail = (iv.sqrt(iv.mpf(info[8]))+update).b
    energies = []
    for j, (power, gain) in enumerate(zip(sums, (1, 4, 4))):
        prefix = scale*iv.sqrt(power)
        lower = positive_part(prefix.a-gain*defect).a
        upper = iv.sqrt((prefix.b+gain*defect)**2+(gain*tail)**2).b
        energies.append((lower, upper))
    p = iv.mpf([energies[0][0], energies[0][1]])**2
    if shape == 'square':
        return k, report(p)
    d = iv.mpf([energies[1][0], energies[1][1]])/(2*b)
    dq = iv.mpf([energies[2][0], energies[2][1]])/(2*b)
    # The upper centre norm may use min(d,dq), since the cut projection contracts.
    center_low = iv.sqrt(p.a+dq.a**2)
    center_high = iv.sqrt(p.b+min(d.b,dq.b)**2)
    lower = positive_part(center_low-d.b)**2
    upper = min(iv.mpf(1), (center_high+d.b)**2)
    return k, report(iv.mpf([lower.a, upper.b]))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('cases', nargs='+', help='seed:shape:radius:rate')
    parser.add_argument('--tail', type=float, default=3e-8)
    args = parser.parse_args()
    writer = csv.writer(__import__('sys').stdout)
    writer.writerow(['seed','shape','radius','rate','terms','low','high','width'])
    for case in args.cases:
        seed, shape, radius, rate = case.split(':')
        k, (l, u) = probability_interval(int(seed), shape, int(radius), rate, args.tail)
        writer.writerow([seed, shape, radius, rate, k, f'{float(l):.13f}', f'{float(u):.13f}', f'{float(u-l):.13f}'])
        __import__('sys').stdout.flush()

if __name__ == '__main__':
    main()
