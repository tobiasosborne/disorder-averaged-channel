"""Single-site typical medium for the clean square-lattice dispersion."""
import argparse
import csv
from time import perf_counter

import numpy as np
from scipy.signal import hilbert
from scipy.special import elliprf, j0, j1

from cavity import FIELDS, TIMES, result


def square_green(z):
    return (2 / np.pi) * elliprf(0, 1 - 16 / z**2, 1) / z


def semicircle_green(z):
    return 2 / (z + np.sqrt(z - 4) * np.sqrt(z + 4))


def lattice_hybridization(z):
    """z - 1/G_square(z), with a large-z series to avoid cancellation."""
    out = np.empty_like(z)
    far = np.abs(z) > 200
    inverse = 1 / z[far]
    out[far] = inverse * (4 + inverse**2 * (20 + 176 * inverse**2))
    nearby = z[~far]
    out[~far] = nearby - 1 / square_green(nearby)
    return out


def typical_ldos(x, y, W):
    if W == 0:
        return y / (np.pi * (x**2 + y**2))

    def primitive(u):
        return u * np.log(u**2 + y**2) - 2 * u + 2 * y * np.arctan2(u, y)

    log_denominator = (primitive(x + W / 2) - primitive(x - W / 2)) / W
    return (y / np.pi) * np.exp(-log_denominator)


def solve(W, eta, resolution, margin=12, padding=8, tolerance=1e-7, iterations=1200,
          mixing=.5, verbose=False, bare="square", causal_bath=False):
    a = 4 + W / 2
    n = int(np.ceil((a + margin) * resolution))
    E = np.arange(-n, n + 1) / resolution
    fft_size = 1 << (padding * len(E) - 1).bit_length()
    fft_start = (fft_size - len(E)) // 2
    fft_slice = slice(fft_start, fft_start + len(E))
    padded = np.zeros(fft_size)
    z = E + 1j * eta
    free = square_green(z) if bare == "square" else semicircle_green(z)
    free_bath = lattice_hybridization(z) if bare == "square" else 4 * free
    delta = free_bath.copy()
    for step in range(1, iterations + 1):
        cavity = z - delta
        rho = typical_ldos(cavity.real, cavity.imag, W)
        # Analytically restore the clean Hilbert transform after transforming
        # the difference, which has smaller tails and vanishes at W=0.
        padded[fft_slice] = rho + free.imag / np.pi
        Gtyp = free.real + np.pi * (hilbert(padded).imag[fft_slice] - 1j * rho)
        if bare == "square":
            z_lattice = delta + 1 / Gtyp
            projection = np.maximum(eta / 100 - z_lattice.imag, 0)
            z_lattice += 1j * projection
            proposed = lattice_hybridization(z_lattice)
            if causal_bath:
                # Restore the dispersive part of the causal hybridization.
                padded[fft_slice] = free_bath.imag - proposed.imag
                proposed.real = free_bath.real + hilbert(padded).imag[fft_slice]
        else:
            projection = np.zeros_like(E)
            proposed = 4 * Gtyp
        residual = np.max(np.abs(proposed - delta))
        if verbose and step in [2, 10, 30, 100, 300, 600, 1200]:
            print(f"W={W:g} iteration={step} res={residual:.3g} "
                  f"E_at_max={E[np.argmax(np.abs(proposed - delta))]:.5g} "
                  f"n_projected={np.count_nonzero(projection)} "
                  f"mass={np.trapezoid(rho, E):.7g}", flush=True)
        if residual < tolerance:
            break
        delta += mixing * (proposed - delta)
    return E, rho, residual, step, projection


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True)
    parser.add_argument("--W", type=float, nargs="+", required=True)
    parser.add_argument("--eta", type=float, default=.01)
    parser.add_argument("--resolution", type=int, default=128)
    parser.add_argument("--margin", type=float, default=12)
    parser.add_argument("--padding", type=int, default=8)
    parser.add_argument("--variant", default="base")
    parser.add_argument("--iterations", type=int, default=1200)
    parser.add_argument("--mixing", type=float, default=.5)
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--bare", choices=["square", "semicircle"], default="square")
    parser.add_argument("--causal-bath", action="store_true")
    args = parser.parse_args()
    with open(args.out, "w", newline="") as file:
        writer = csv.DictWriter(file, FIELDS)
        writer.writeheader()
        for W in args.W:
            start = perf_counter()
            E, rho, residual, steps, projection = solve(
                W, args.eta, args.resolution, args.margin, args.padding,
                iterations=args.iterations, mixing=args.mixing, verbose=args.verbose,
                bare=args.bare, causal_bath=args.causal_bath
            )
            A = np.trapezoid(rho[:, None] * np.exp(np.outer(E, -1j * TIMES)), E, axis=0)
            mass = A[0].real
            elapsed = perf_counter() - start
            if W == 0:
                if args.bare == "square":
                    clean = j0(2 * TIMES)**2
                else:
                    clean = np.ones_like(TIMES)
                    clean[1:] = j1(4 * TIMES[1:]) / (2 * TIMES[1:])
                clean *= np.exp(-args.eta * TIMES)
                clean_error = np.max(np.abs(A - clean))
                print(f"TMT clean transform absolute amplitude error {clean_error:.3g}",
                      flush=True)
                assert clean_error < .003
            print(f"TMT W={W:g} eta={args.eta:g} mass={mass:.7f} steps={steps} "
                  f"residual={residual:.3g} projected_bins={np.count_nonzero(projection)} "
                  f"max_projection={projection.max():.3g} wall={elapsed:.2f}s", flush=True)
            notes = (f"proxy; typical DOS mass={mass:.8g}; eta={args.eta:g}; "
                     f"dE=1/{args.resolution}; margin={args.margin:g}; "
                     f"padding={args.padding}; steps={steps}; bath_residual={residual:.4g}; "
                     f"bare_DOS={args.bare}; mixing={args.mixing:g}; causal_bath={int(args.causal_bath)}; "
                     f"projected_bins={np.count_nonzero(projection)}; "
                     f"max_projection={projection.max():.4g}; "
                     f"central_typ_LDOS={rho[len(E)//2]:.8g}; no regulator correction")
            for t, amplitude in zip(TIMES, A):
                writer.writerow(result(f"tmt_typical_raw_{args.variant}", W, t,
                                       1 - abs(amplitude)**2, elapsed, notes))
                writer.writerow(result(f"tmt_typical_normalized_{args.variant}", W, t,
                                       1 - abs(amplitude / mass)**2, elapsed, notes))
            file.flush()


if __name__ == "__main__":
    main()
