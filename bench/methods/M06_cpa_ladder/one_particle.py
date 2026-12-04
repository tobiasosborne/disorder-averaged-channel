"""Compare Born, SCBA, and CPA DOS and return amplitude with sampled moments."""

import csv
from pathlib import Path
import sys
from time import perf_counter

import numpy as np
from scipy.special import jv

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import cheb_box_moments, cheb_tail_bound, sample_potential

from cpa import solve
from ladder import ellipse

METHODS = ("born", "scba", "cpa")
WS = (1, 2, 4, 8, 16)
TIMES = np.array([0, .25, .5, 1, 2, 4, 8])


def equivalent_models(z, w):
    return np.array([[solve(zi, w, method=method)[1] for zi in z] for method in METHODS])


def main():
    rng = np.random.default_rng(128996)
    samples = 512
    all_amplitudes = []
    all_dos = []
    for w in WS:
        start = perf_counter()
        a = 4 + w / 2
        order = 160 if w <= 8 else 224
        k = np.arange(order + 1)
        n = 2 * int(np.ceil(order / 2)) + 1
        moment = np.empty((samples, order + 1))
        for i in range(samples):
            potential = sample_potential((n, n), w, rng)
            moment[i] = cheb_box_moments(potential, np.ones((1, 1)), 0, order, a)[:, 0, 0]
        # Distributional particle-hole symmetry makes the mean of every odd moment zero.
        moment[:, 1::2] = 0

        energy = np.arange(0, a + 1.001, 0.125)
        z_eval = energy + 0.5j
        z_scaled = z_eval / a
        root = np.sqrt(z_scaled - 1) * np.sqrt(z_scaled + 1)
        rho = 1 / (z_scaled + root)
        coeff = 2 * rho[:, None]**k / (a * root[:, None])
        coeff[:, 0] *= 0.5
        dos_mc = -(moment @ coeff.T).imag / np.pi
        dos_tail = 2 * abs(rho)**(order + 1) / (np.pi * a * abs(root) * (1 - abs(rho)))
        dos_model = -equivalent_models(z_eval, w).imag / np.pi

        coeff = 2 * jv(k[None, :], a * TIMES[:, None]) * (-1j)**(k % 4)
        coeff[:, 0] *= 0.5
        amp_mc = (moment @ coeff.T).real
        z, weights = ellipse(1408, 4.5 + w / np.sqrt(3), 0.22)
        gf = equivalent_models(z, w)
        phase = np.exp(-1j * TIMES[:, None] * z)
        amp_model = (gf * weights) @ phase.T + (gf * weights).conj() @ (1 / phase.conj()).T

        # Use the same filter for all methods; G(E+i eta) smears the DOS by a Lorentzian.
        amp_tail = [cheb_tail_bound(a * t, order) for t in TIMES]
        for value, obs, theory, tail in ((energy, dos_mc, dos_model, dos_tail),
                                          (TIMES, amp_mc, amp_model.real, amp_tail)):
            rows = all_dos if value is energy else all_amplitudes
            for i, x in enumerate(value):
                rows.append([w, x, obs[:, i].mean(), obs[:, i].std(ddof=1) / np.sqrt(samples),
                             *theory[:, i], tail[i], samples, order])
        print(f"W={w:g} one-particle: {perf_counter() - start:.2f} s", flush=True)

    for name, axis, rows in (("dos.csv", "E", all_dos), ("return_amplitude.csv", "t", all_amplitudes)):
        with open(name, "w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["W", axis, "sample_mean", "stderr", *METHODS,
                             "max_cheb_tail", "samples", "cheb_order"])
            writer.writerows(rows)


if __name__ == "__main__":
    main()
