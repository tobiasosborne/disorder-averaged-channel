"""Evaluate the two Brownian series and test the moving-width finite-d transfer."""
import argparse
import importlib.util
from pathlib import Path

import mpmath as mp
from riccati_split import density as split_density
import numpy as np
from scipy.special import roots_legendre

source = Path(__file__).resolve().parents[1] / "scratch20" / "riccati.py"
module_spec = importlib.util.spec_from_file_location("report20_transfer", source)
transfer = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(transfer)

HOPPING = 1000 / 2309
SCALE = 1.308637871050


def brownian_check():
    mp.mp.dps = 100
    for value in (".25", ".5", ".8", "1", "1.22348801972478", "1.6", "3"):
        z = mp.mpf(value)
        cutoff = 128
        direct = 1 + 2 * mp.fsum(
            (1 - 4 * (j * z) ** 2) * mp.exp(-2 * (j * z) ** 2)
            for j in range(1, cutoff + 1)
        )
        heat = mp.sqrt(2 * mp.pi) * mp.pi**2 / z**3 * mp.fsum(
            r**2 * mp.exp(-(r * mp.pi / z) ** 2 / 2)
            for r in range(1, cutoff + 1)
        )
        print(value, mp.nstr(heat, 18), mp.nstr(abs(heat - direct), 5), flush=True)


def check_transfer(mesh, order, distances, arguments, split_zero, energy_cap, trace_energy):
    nodes, weights = roots_legendre(order)
    for distance in distances:
        # Panels follow the expected energy concentration, with fixed outer endpoints.
        panels = [0, 2 / np.sqrt(distance), 6 / np.sqrt(distance), 4, 12, 64, 200]
        panels = [point for point in panels if point < energy_cap] + [energy_cap]
        eta = [0] + [HOPPING / 2 * np.exp(-x * SCALE * np.sqrt(distance)) for x in arguments]
        integral = np.zeros(len(eta))
        for lo, hi in zip(panels, panels[1:]):
            subtotal = np.zeros(len(eta))
            for node, weight in zip(nodes, weights):
                energy = lo + (hi - lo) * (node + 1) / 2
                integrands = [(split_density if split_zero and width == 0 else transfer.density)
                              (HOPPING, width, distance, mesh, energy) for width in eta]
                subtotal += (hi - lo) * weight * np.array(integrands)
                if trace_energy:
                    print("point", mesh, energy, integrands, flush=True)
            integral += subtotal
            if trace_energy:
                print("panel", mesh, lo, hi, subtotal.tolist(), flush=True)
        print(distance, mesh, order, eta, integral.tolist(),
              (integral[1:] / integral[0]).tolist(), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--brownian", action="store_true")
    parser.add_argument("--mesh", type=int, default=3)
    parser.add_argument("--order", type=int, default=3)
    parser.add_argument("--d", type=int, nargs="+", default=[12, 24, 48])
    parser.add_argument("--xi", type=float, nargs="*", default=[0.8, 1.22348801972478])
    parser.add_argument("--split-zero", action="store_true")
    parser.add_argument("--energy-cap", type=float, default=200.)
    parser.add_argument("--trace-energy", action="store_true")
    args = parser.parse_args()
    if args.brownian:
        brownian_check()
    else:
        check_transfer(args.mesh, args.order, args.d, args.xi,
                       args.split_zero, args.energy_cap, args.trace_energy)
