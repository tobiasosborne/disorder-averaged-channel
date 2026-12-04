"""Functional population dynamics for degree-four trees and square cacti."""
import argparse
import csv
from time import perf_counter

import numpy as np
from numba import njit

TIMES = np.array([0, .05, .1, .2, .25, .5, 1, 2, 4, 8, 16, 32, 64, 128, 256])
FIELDS = ("method", "variant", "dist", "W", "R", "init", "t", "P_esc", "lo", "hi",
          "bound_type", "wall_s", "notes")
METHOD = "M16_cavity_tmt"


def frequency_grid(W, resolution, margin=8):
    bound = 4 + W / 2
    n = int(np.ceil((bound + margin) * resolution))
    E = np.arange(-n, n + 1) / resolution
    outer = np.clip(2 * (np.abs(E) - bound) / margin - 1, 0, 1)
    window = (1 + np.cos(np.pi * outer)) / 2
    return E, window


def transform_kernel(E, window, eta, times=TIMES):
    dE = E[1] - E[0]
    return (dE / np.pi) * window[:, None] * np.exp(
        np.outer(E, -1j * times) + eta * times
    )


def amplitudes(negative_imag, E, eta, onsite, kernel, times=TIMES):
    # Subtract an atomic LDOS with the same mass and first moment. Its
    # Fourier transform is known exactly, and the spectral tails cancel.
    atomic = eta / ((E - onsite[:, None]) ** 2 + eta**2)
    return (np.exp(np.outer(onsite, -1j * times))
            + (negative_imag - atomic) @ kernel)


def clean_hybridization(E, eta, cactus):
    z = E + 1j * eta
    if not cactus:
        edge = 2 * np.sqrt(3)
        return 6 / (z + np.sqrt(z - edge) * np.sqrt(z + edge))
    # The clean cavity resolvent solves 2g^3 - g + 1/z = 0.
    g = np.empty_like(z)
    for i, value in enumerate(z):
        roots = np.roots([2, 0, -1, 1 / value])
        g[i], = roots[roots.imag < 0]
    return 2 * g / (1 - 2 * g**2)


@njit(inline="always")
def square_bath(left, middle, right):
    ends = left + right
    denominator = 1 - middle * ends
    scale = 1 / (denominator.real**2 + denominator.imag**2)
    return (ends * denominator.conjugate()) * scale


@njit
def update(pool, E, eta, indices, onsite, output, cactus, root):
    for i in range(len(onsite)):
        child = indices[i]
        for j in range(len(E)):
            if cactus:
                sigma = square_bath(pool[child[0], j], pool[child[1], j], pool[child[2], j])
                if root:
                    sigma += square_bath(pool[child[3], j], pool[child[4], j],
                                         pool[child[5], j])
            else:
                sigma = pool[child[0], j] + pool[child[1], j] + pool[child[2], j]
                if root:
                    sigma += pool[child[3], j]
            real = E[j] - onsite[i] - sigma.real
            imag = eta - sigma.imag
            scale = 1 / (real * real + imag * imag)
            output[i, j] = complex(real * scale, -imag * scale)


def draw_children(rng, population, size, count, distinct):
    indices = rng.integers(population, size=(size, count))
    if distinct:
        for i in range(1, count):
            repeated = (indices[:, [i]] == indices[:, :i]).any(axis=1)
            while repeated.any():
                indices[repeated, i] = rng.integers(population, size=repeated.sum())
                repeated = (indices[:, [i]] == indices[:, :i]).any(axis=1)
    return indices


def sample_root(pool, E, eta, W, rng, cactus, draws, kernel, distinct, permute=False):
    results = []
    abel = []
    shuffle_rng = np.random.default_rng(8149) if permute else None
    for start in range(0, draws, 64):
        size = min(64, draws - start)
        indices = draw_children(rng, len(pool), size, 6 if cactus else 4, distinct)
        onsite = rng.uniform(-W / 2, W / 2, size=size)
        roots = np.empty((size, len(E)), dtype=complex)
        update(pool, E, eta, indices, onsite, roots, cactus, True)
        if permute:
            # Falsification test: preserve every sampled one-energy marginal.
            for j in range(len(E)):
                shuffle_rng.shuffle(roots[:, j])
        results.append(np.abs(amplitudes(-roots.imag, E, eta, onsite, kernel)) ** 2)
        abel.append((2 * eta / np.pi) * np.trapezoid(roots.imag**2, E, axis=1))
    return np.concatenate(results), np.concatenate(abel)


def population(W, graph, n, sweeps, draws, eta, resolution, seed, distinct=False,
               margin=8, permute=False, boundary="clean"):
    start = perf_counter()
    rng = np.random.default_rng(seed)
    root_rng = np.random.default_rng(seed + 50000)
    E, window = frequency_grid(W, resolution, margin)
    kernel = transform_kernel(E, window, eta)
    init = rng.uniform(-W / 2, W / 2, n)
    cactus = graph == "cactus"
    hybridization = clean_hybridization(E, eta, cactus) if boundary == "clean" else 0
    pool = 1 / (E[None, :] - init[:, None] + 1j * eta - hybridization)
    new = np.empty_like(pool)
    for sweep in range(sweeps):
        indices = draw_children(rng, n, n, 3, distinct)
        onsite = rng.uniform(-W / 2, W / 2, n)
        update(pool, E, eta, indices, onsite, new, cactus, False)
        pool, new = new, pool
        if sweep + 1 == sweeps // 2:
            mid = sample_root(pool, E, eta, W, np.random.default_rng(seed + 50000),
                              cactus, draws, kernel, distinct)[0].mean(axis=0)
    returns, abel = sample_root(pool, E, eta, W, root_rng, cactus, draws, kernel, distinct)
    centre_geomean = np.exp(np.log(-pool[:, len(E) // 2].imag / np.pi).mean())
    shuffled = None
    if permute:
        shuffled = sample_root(pool, E, eta, W, np.random.default_rng(seed + 50000),
                               cactus, draws, kernel, distinct, permute=True)[0].mean(axis=0)
    elapsed = perf_counter() - start
    return returns, mid, shuffled, centre_geomean, abel.mean(), elapsed


def result(variant, W, t, estimate, elapsed, notes):
    return dict(method=METHOD, variant=variant, dist="uniform", W=W, R=0, init="A",
                t=f"{t:g}", P_esc=f"{estimate:.12g}", lo="", hi="", bound_type="none",
                wall_s=f"{elapsed:.4f}", notes=notes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True)
    parser.add_argument("--variant", required=True)
    parser.add_argument("--W", type=float, nargs="+", required=True)
    parser.add_argument("--graph", choices=["tree", "cactus"], default="tree")
    parser.add_argument("--n", type=int, default=768)
    parser.add_argument("--sweeps", type=int, default=48)
    parser.add_argument("--draws", type=int, default=8192)
    parser.add_argument("--eta", type=float, default=.02)
    parser.add_argument("--resolution", type=int, default=128)
    parser.add_argument("--seed", type=int, default=72142)
    parser.add_argument("--margin", type=float, default=8)
    parser.add_argument("--boundary", choices=["atomic", "clean"], default="clean")
    parser.add_argument("--distinct", action="store_true")
    parser.add_argument("--permute", action="store_true")
    args = parser.parse_args()
    if args.sweeps < 2 or args.draws < 2 or args.n < 1:
        parser.error("Use at least two sweeps and root draws, and a nonempty population.")
    if args.distinct and args.n < (6 if args.graph == "cactus" else 4):
        parser.error("The population must be at least as large as the root's child count.")
    if min(args.eta, args.resolution, args.margin) <= 0:
        parser.error("The regulator, resolution, and margins must be positive.")
    with open(args.out, "w", newline="") as file:
        writer = csv.DictWriter(file, FIELDS)
        writer.writeheader()
        for W in args.W:
            vals, mid, shuffled, geomean, abel, elapsed = population(
                W, args.graph, args.n, args.sweeps, args.draws, args.eta,
                args.resolution, args.seed, args.distinct, args.margin, args.permute,
                args.boundary
            )
            print(f"{args.graph} W={W:g} {elapsed:.2f}s", flush=True)
            means = vals.mean(axis=0)
            errors = vals.std(axis=0, ddof=1) / np.sqrt(len(vals))
            for t, mean, se, halfway in zip(TIMES, means, errors, mid):
                if t == 0:
                    continue
                notes = (f"n={args.n}; sweeps={args.sweeps}; draws={args.draws}; "
                         f"eta={args.eta:g}; dE=1/{args.resolution}; margin={args.margin:g}; "
                         f"seed={args.seed}; distinct={int(args.distinct)}; boundary={args.boundary}; "
                         f"root_cond_SE={se:.4g}; "
                         f"half_sweep_shift={mean - halfway:.4g}; "
                         f"t0_mass_squared={means[0]:.8f}; center_cavity_typ_LDOS={geomean:.6g}; "
                         f"finite_eta_Abel_return={abel:.8g}")
                writer.writerow(result(f"{args.graph}_{args.variant}", W, t, 1 - mean,
                                       elapsed, notes))
            if shuffled is not None:
                for t, value in zip(TIMES, shuffled):
                    if t > 0:
                        writer.writerow(result(f"{args.graph}_shuffled_diagnostic", W, t,
                                               1 - value, elapsed,
                                               f"energy-wise shuffling of identical roots; parent={args.variant}"))
            file.flush()


if __name__ == "__main__":
    main()
