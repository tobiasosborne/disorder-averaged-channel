"""Independent comparisons using shared Chebyshev moments, one draw for all R and t."""

import argparse
import csv
import sys
from time import perf_counter, process_time

import numpy as np

from compute import RADII, TIMES

sys.path.insert(0, '../../common')
from anderson import (cheb_box_moments, initial_state, pin_from_moments, sample_potential,
                      spectral_radius_bound)


def bessel_order(z, tol):
    """Cauchy bound for the full tail, via exp[(z/2)(r - 1/r)]."""
    K = int(np.ceil(z))
    while True:
        log_r = np.arccosh((K + 1) / z)
        log_bound = np.log(2) + z * np.sinh(log_r) - (K + 1) * log_r - np.log(-np.expm1(-log_r))
        if log_bound < np.log(tol):
            return K
        K += 1


def reference(W, times, count):
    a = spectral_radius_bound(W)
    order = bessel_order(a * max(times), 1e-11)
    max_radius = max(RADII)
    domain = order // 2 + max_radius + 1
    side = 2 * domain + 1
    rng = np.random.default_rng(np.random.SeedSequence([13049, W, int(max(times))]))
    initial = initial_state(max_radius, 'A')
    samples = np.empty((count, len(RADII), len(times)))
    for sample in samples:
        v = sample_potential((side, side), W, rng)
        moments = cheb_box_moments(v, initial, max_radius, order, a)
        for row, radius in enumerate(RADII):
            box = slice(max_radius - radius, max_radius + radius + 1)
            sample[row] = 1 - pin_from_moments(moments[:, box, box], times, a)
    return samples, order, domain


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--W', type=int, nargs='+', required=True)
    parser.add_argument('--samples', type=int, default=32)
    parser.add_argument('--max-time', type=int, choices=(16, 32, 64, 128, 256), default=64)
    args = parser.parse_args()
    times = [t for t in TIMES if t <= args.max_time]
    file = f'reference_mc_t{args.max_time}_w{"_".join(str(W) for W in args.W)}.csv'
    with open(file, 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('W', 'R', 't', 'P_esc', 'stderr', 'samples', 'K', 'Ldom', 'cpu_s', 'wall_s'))
        for W in args.W:
            start, cpu = perf_counter(), process_time()
            samples, order, domain = reference(W, times, args.samples)
            mean = samples.mean(axis=0)
            stderr = samples.std(axis=0, ddof=1) / np.sqrt(args.samples)
            wall, cpu = perf_counter() - start, process_time() - cpu
            for i, radius in enumerate(RADII):
                for j, t in enumerate(times):
                    writer.writerow((W, radius, t, mean[i, j], stderr[i, j], args.samples,
                                     order, domain, cpu, wall))
            stream.flush()
            print(f'W={W:g} t_max={times[-1]:g} N={args.samples} K={order} L={domain} '
                  f'cpu={cpu:.3f}s wall={wall:.3f}s', flush=True)


if __name__ == '__main__':
    main()
