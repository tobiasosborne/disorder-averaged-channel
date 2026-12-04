"""Translation-covariant TCL2, NZ2 and bare PT on a square torus."""
from __future__ import annotations

import argparse
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.special import jv

from float_kernel import block, components


TIMES = np.array([0.25, 0.5, 1, 2, 4, 8, 16, 32, 64])
RADII = (0, 3, 10)
VARIANTS = ("TCL2", "NZ2", "PT2")


def momentum_geometry(side):
    """Return full and symmetry-reduced momentum grids with their index maps."""
    k1, k2 = np.indices((side, side)).reshape(2, -1)
    representatives = [(a, b) for a in range(side // 2 + 1) for b in range(a + 1)]
    indices = {q: i for i, q in enumerate(representatives)}
    expanded = np.array([
        indices[tuple(sorted((min(a, side-a), min(b, side-b)), reverse=True))]
        for a, b in zip(k1, k2)
    ])
    shifts = np.array([((k1+a) % side)*side + (k2+b) % side for a, b in representatives])
    return k1, k2, np.array(representatives), shifts, expanded


def geometry(side, h, stop):
    k1, k2, _, shifts, expanded = momentum_geometry(side)
    energy = -2 * (np.cos(2 * np.pi * k1 / side) + np.cos(2 * np.pi * k2 / side))
    lags = np.arange(round(stop / h) + 1) * h
    phase = np.exp(1j * lags[:, None] * energy)
    return phase, shifts, expanded


def solve(side, h, W, times):
    phase, shifts, expanded = geometry(side, h, times[-1])
    g = phase.mean(axis=1)
    outputs = np.round(times / h).astype(int)
    if not np.allclose(outputs * h, times):
        raise ValueError("Output times must coincide with the integration grid.")
    u = components(phase)
    blocks = np.empty((len(shifts), 3, len(times)), dtype=complex)
    for i, shift in enumerate(shifts):
        shifted = np.ascontiguousarray(phase[:, shift].conjugate())
        blocks[i] = block(phase, shifted, g, h, W**2/12, outputs, u)
    fourier = blocks[expanded].reshape(side, side, 3, len(times))
    populations = np.fft.ifft2(fourier, axes=(0, 1))
    imag = np.max(np.abs(populations.imag), axis=(0, 1))
    if imag.max() > 5e-10 * max(1, np.abs(populations).max()):
        raise RuntimeError(f"Populations have a significant imaginary part: {imag.max()}")
    return populations.real


def escape(populations, radii=RADII):
    side = populations.shape[0]
    p_esc = []
    for radius in radii:
        index = np.arange(-radius, radius+1) % side
        p_esc.append(1.0 - populations[index[:, None], index].sum(axis=(0, 1)))
    return np.array(p_esc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, required=True)
    parser.add_argument("--substeps", type=int, required=True, help="steps per unit time")
    parser.add_argument("--stop", type=float, required=True)
    parser.add_argument("--disorder", type=float, nargs="+", required=True)
    args = parser.parse_args()
    times = TIMES[TIMES <= args.stop]
    if args.side <= 2 * max(RADII) or not len(times):
        parser.error("side must exceed 20 and stop must be at least 0.25")
    h = 1 / args.substeps
    # Compile on a tiny instance, outside the per-disorder timings.
    started = perf_counter()
    block(np.ones((2, 1), complex), np.ones((2, 1), complex), np.ones(2, complex),
          h, 0., np.array([1]))
    print(f"JIT warmup {perf_counter() - started:.2f} s", flush=True)
    for W in args.disorder:
        started = perf_counter()
        populations = solve(args.side, h, W, times)
        wall = perf_counter() - started
        elapsed_seconds = np.array(wall)
        data = escape(populations)
        if W == 0:
            checks = np.array([1 - np.sum(jv(np.arange(-r, r+1)[:, None], 2*times)**2,
                                          axis=0)**2 for r in RADII])
            print(f"W=0 max escape difference from infinite lattice: {np.max(abs(data-checks[:, None, :])):.3g}",
                  flush=True)
        filename = f"lattice_L{args.side}_s{args.substeps}_W{W:g}_t{times[-1]:g}.npz"
        Path("runs").mkdir(exist_ok=True)
        np.savez(Path("runs") / filename, W=W, side=args.side, substeps=args.substeps, times=times,
                 escape=data, elapsed_seconds=elapsed_seconds, mass=populations.sum(axis=(0, 1)),
                 minimum=populations.min(axis=(0, 1)), maximum=populations.max(axis=(0, 1)))
        print(f"{filename} {wall:.3g} s", flush=True)


if __name__ == "__main__":
    main()
