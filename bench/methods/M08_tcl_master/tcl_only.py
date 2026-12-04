"""TCL2 with analytic lag integrals and grouped free energies."""
from __future__ import annotations

import argparse
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit
from scipy.integrate import solve_ivp

from lattice import RADII, TIMES, escape, momentum_geometry


@njit(cache=True)
def group(field, labels, shifted_labels, ngroups):
    nq, nk = field.shape
    grouped = np.zeros((2, ngroups, nq), np.complex128)
    for i in range(nq):
        for k in range(nk):
            value = field[i, k]
            grouped[0, labels[k], i] += value
            grouped[1, shifted_labels[i, k], i] += value
    return grouped


def solve(side, W, times, rtol):
    _, _, pairs, shifts, labels = momentum_geometry(side)
    shifted_labels = labels[shifts]
    energy = -2*np.cos(2*np.pi*pairs/side).sum(axis=1)
    multiplicity = np.bincount(labels)
    delta = energy[:, None] - energy
    kinetic = -1j*(energy[shifted_labels] - energy[labels])
    nk = side**2
    ngroups = len(energy)
    variance = W**2/12
    block_index = np.arange(ngroups)[:, None]

    def rhs(t, flat):
        f = flat.reshape(ngroups, nk)
        g = group(f, labels, shifted_labels, ngroups)
        x = delta*t/2
        integral = t*np.exp(1j*x)*np.sinc(x/np.pi)/nk
        diag = integral @ multiplicity
        gain_left = (integral @ g[0]).T
        gain_right = (integral.conj() @ g[1]).T
        gain = gain_left[:, labels] + gain_right[block_index, shifted_labels]
        # The commutator loss uses the column sums of the two gain kernels.
        loss = diag.conj()[labels] + diag[shifted_labels]
        return (kinetic*f + variance*(gain - loss*f)).ravel()

    state = np.ones(ngroups*nk, complex)
    group(state.reshape(ngroups, nk), labels, shifted_labels, ngroups)
    start = perf_counter()
    sol = solve_ivp(rhs, (0, times[-1]), state, t_eval=times, method="DOP853",
                    atol=rtol/100, rtol=rtol)
    wall = perf_counter() - start
    if not sol.success:
        raise RuntimeError(sol.message)
    average = sol.y.reshape(ngroups, nk, len(times)).mean(axis=1)
    populations = np.fft.ifft2(average[labels].reshape(side, side, len(times)), axes=(0, 1))
    if abs(populations.imag).max() > 5e-10:
        raise RuntimeError("The reconstructed populations must be real.")
    return populations.real, sol.nfev, wall


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, required=True)
    parser.add_argument("--stop", type=float, required=True)
    parser.add_argument("--disorder", type=float, nargs="+", required=True)
    parser.add_argument("--rtol", type=float, required=True)
    args = parser.parse_args()
    times = TIMES[TIMES <= args.stop]
    if args.side <= 2*max(RADII) or not len(times):
        parser.error("side must exceed 20 and stop must be at least 0.25")
    for W in args.disorder:
        p, calls, wall = solve(args.side, W, times, args.rtol)
        fname = f"tcl_L{args.side}_rtol{args.rtol:g}_W{W:g}_t{times[-1]:g}.npz"
        Path("runs").mkdir(exist_ok=True)
        np.savez(Path("runs")/fname, W=W, side=args.side, tolerance=args.rtol, times=times,
                 escape=escape(p), elapsed_seconds=wall, nfev=calls,
                 mass=p.sum(axis=(0, 1)), minimum=p.min(axis=(0, 1)), maximum=p.max(axis=(0, 1)))
        print(f"{fname}: {wall:.3g} s for {calls} RHS evaluations", flush=True)


if __name__ == "__main__":
    main()
