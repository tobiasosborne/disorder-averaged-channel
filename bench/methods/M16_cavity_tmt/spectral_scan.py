"""Regulator scan of the degree-four tree's energy-resolved root LDOS."""
import csv
from time import perf_counter

import numpy as np

from cavity import clean_hybridization, update


def scan(W, eta, E, seed, n=32768, sweeps=250):
    rng = np.random.default_rng(seed)
    v = rng.uniform(-W / 2, W / 2, size=n)
    pool = 1 / (E - v[:, None] + 1j * eta - clean_hybridization(E, eta, False))
    output = np.empty_like(pool)
    for _ in range(sweeps):
        indices = rng.integers(n, size=(n, 3))
        v = rng.uniform(-W / 2, W / 2, size=n)
        update(pool, E, eta, indices, v, output, False, False)
        pool, output = output, pool
    indices = rng.integers(n, size=(n, 4))
    v = rng.uniform(-W / 2, W / 2, size=n)
    update(pool, E, eta, indices, v, output, False, True)
    ldos = -output.imag / np.pi
    return np.exp(np.log(ldos).mean(axis=0)), ldos.mean(axis=0)


if __name__ == "__main__":
    with open("spectral_scan.csv", "w", newline="") as file:
        fields = ["W", "E", "eta", "seed", "geometric_root_LDOS", "mean_root_LDOS", "wall_s"]
        writer = csv.writer(file)
        writer.writerow(fields)
        for W in [1, 2, 4, 8, 16, 28, 33, 38]:
            # Probe the middle and a shoulder within the almost-sure spectrum.
            E = np.array([0, (2 * np.sqrt(3) + W / 2) * .85])
            for eta in [.02, .005, .001, .0002]:
                for seed in [5234, 5235]:
                    start = perf_counter()
                    geometric, arithmetic = scan(W, eta, E, seed)
                    elapsed = perf_counter() - start
                    for energy, g, a in zip(E, geometric, arithmetic):
                        writer.writerow([W, f"{energy:.6g}", eta, seed, f"{g:.8g}",
                                         f"{a:.8g}", f"{elapsed:.4g}"])
                file.flush()
