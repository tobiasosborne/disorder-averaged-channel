"""Arithmetic molecular CPA on square tiles with open internal bonds."""
import argparse
import csv
from pathlib import Path
import sys
import time

import numpy as np
from scipy.special import roots_legendre
from scipy.stats import qmc

M06 = Path(__file__).resolve().parents[1] / "M06_cpa_ladder"
sys.path.insert(0, str(M06))
from cpa import solve as solve_m06


def geometry(side, nk):
    coords = np.array(list(np.ndindex(side, side)))
    k = 2*np.pi*np.array(list(np.ndindex(nk, nk))) / nk
    n = side**2
    hop = np.zeros((len(k), n, n), dtype=complex)
    for i, site in enumerate(coords):
        for step in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            target = site + step
            j = (target[0] % side)*side + target[1] % side
            hop[:, i, j] -= np.exp(1j * (k @ (target//side)))
    index = np.arange(n).reshape(side, side)
    symmetry = np.array([np.rot90(a, k).ravel() for a in (index, index.T) for k in range(4)])
    return hop, symmetry


def symmetrize(matrix, permutations):
    return matrix[permutations[:, :, None], permutations[:, None, :]].mean(axis=0)


def solve(z, w, hop, symmetry, values, weights, start=None):
    n = hop.shape[1]
    eye = np.eye(n)
    diagonal = np.arange(n)
    sigma = np.zeros((n, n), dtype=complex) if start is None else start
    for iteration in range(1, 501):
        local = np.linalg.inv(z*eye - hop - sigma).mean(axis=0)
        local = symmetrize((local + local.T)*.5, symmetry)
        inverse_bath = sigma + np.linalg.inv(local)
        inverse_sample = np.broadcast_to(inverse_bath, (len(values), n, n)).copy()
        inverse_sample[:, diagonal, diagonal] -= values*w
        mean = np.einsum("s,sij->ij", weights, np.linalg.inv(inverse_sample))
        mean = symmetrize(mean, symmetry)
        updated = inverse_bath - np.linalg.inv(mean)
        residual = np.max(abs(updated-sigma))
        if residual < 5e-10:
            return sigma, local, residual, iteration
        sigma += .65*(updated-sigma)
    raise RuntimeError(f"Molecular iteration failed at W={w}, z={z}: residual={residual}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cell", type=int, required=True)
    parser.add_argument("--power", type=int, default=8)
    parser.add_argument("--nk", type=int, default=16)
    parser.add_argument("--eta", type=float, default=.30)
    parser.add_argument("--spectrum", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    side, power = args.cell, args.power
    n = side**2
    hop, symmetry = geometry(side, args.nk)
    if n == 1:
        points, weights = roots_legendre(2**power)
        values = points[:, None]/2
        weights /= 2
    else:
        values = qmc.Sobol(n, seed=210).random_base2(power) - .5
        weights = np.full(len(values), 1 / len(values))
    with (M06 / "transport_inputs.csv").open() as stream:
        transport = {int(row["W"]): row for row in csv.DictReader(stream) if float(row["E"]) == 0}
    columns = ("W cell E eta nk quadrature dos sigma_diagonal_im offdiag sigma_max_im residual iterations wall_s "
               "m06_dos m06_sigma_im dos_delta sigma_delta m06_D m06_ell m06_tau").split()
    with args.out.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        for w in (1, 2, 4, 8, 16):
            energies = [0., *np.arange(.5, 4.5+w/2, .5)] if args.spectrum else [0.]
            sigma = None
            for energy in energies:
                start = time.perf_counter()
                z = energy + args.eta*1j
                sigma, local, residual, it = solve(z, w, hop, symmetry, values, weights, sigma)
                if n == 1:
                    if args.eta == float(transport[w]["eta"]) and energy == 0:
                        m06_sigma_im = -float(transport[w]["gamma"])
                        m06_dos = float(transport[w]["nu"])
                    else:
                        m06_sigma, m06_local = solve_m06(z, w)
                        m06_dos = -m06_local.imag/np.pi
                        m06_sigma_im = m06_sigma.imag
                else:
                    m06_sigma_im = m06_dos = np.nan
                row = dict(W=w, cell=side, E=energy, eta=args.eta, nk=args.nk, quadrature=len(values),
                           dos=-np.trace(local).imag/(np.pi*n),
                           sigma_diagonal_im=np.trace(sigma).imag/n,
                           offdiag=np.max(abs(sigma - np.diag(np.diag(sigma)))),
                           sigma_max_im=np.linalg.eigvalsh(sigma.imag)[-1],
                           residual=residual, iterations=it, wall_s=time.perf_counter()-start,
                           m06_dos=m06_dos, m06_sigma_im=m06_sigma_im,
                           m06_D=transport[w]["D"], m06_ell=transport[w]["ell"], m06_tau=transport[w]["tau"])
                row["dos_delta"] = row["dos"]-m06_dos
                row["sigma_delta"] = row["sigma_diagonal_im"]-m06_sigma_im
                writer.writerow(row)
                stream.flush()
    print(args.out.name, flush=True)


if __name__ == "__main__":
    main()
