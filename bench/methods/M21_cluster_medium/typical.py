"""Finite-regulator TMDCA and two local spectral reconstructions."""
import argparse
import csv
from pathlib import Path
import time

import numpy as np
from scipy.signal import hilbert
from scipy.stats import qmc


def regions(cell, nk):
    coords = np.array(list(np.ndindex(cell, cell)))
    center = (2*np.pi/cell)*coords
    fine = (2*np.pi/(cell*nk))*(np.array(list(np.ndindex(nk, nk)))+.5-nk/2)
    eps = -2*np.cos(center[:, None, :] + fine[None, :, :]).sum(axis=-1)
    transform = np.exp(-1j*center @ coords.T) / cell
    return eps, transform


def densities(energy, eta, epsbar, bath, transform, disorder):
    samples, n = disorder.shape
    inv_weiss = (transform.conj().T[None, :, :] * (
        energy[:, None, None] + 1j*eta - epsbar - bath[:, None, :]
    )) @ transform
    site = np.empty((len(energy), samples, n))
    typical = np.empty((len(energy), n))
    diagonal = np.arange(n)
    for start in range(0, len(energy), 32):
        stop = min(start+32, len(energy))
        batch = np.repeat(inv_weiss[start:stop, None], samples, axis=1)
        batch[:, :, diagonal, diagonal] -= disorder
        green = np.linalg.inv(batch)
        rho = -green.diagonal(axis1=-2, axis2=-1).imag / np.pi
        site[start:stop] = rho
        momentum = -((transform @ green) @ transform.conj().T).diagonal(axis1=-2, axis2=-1).imag / np.pi
        typical_local = np.exp(np.log(rho).mean(axis=(1, 2)))
        typical[start:stop] = typical_local[:, None] * (
            momentum / rho.mean(axis=-1, keepdims=True)).mean(axis=1)
    return typical, site


def solve(energy, eta, eps, transform, disorder, tolerance):
    escale = np.max(abs(energy))
    taper = 0.5 + 0.5*np.cos(np.pi*np.clip((abs(energy)/escale-.8)/.2, 0, 1))
    mean_energy = eps.mean(axis=1)
    centered_eps = eps - mean_energy[:, None]
    bath = np.empty((len(energy), len(eps)), complex)
    for i, patch in enumerate(eps):
        z = energy[:, None] + eta*1j
        bubble = 1/(z-patch)
        bath[:, i] = (bubble*centered_eps[i]).mean(axis=1)/bubble.mean(axis=1)
    padding = 3*len(energy)
    for iteration in range(1, 251):
        typical, site = densities(energy, eta, mean_energy, bath, transform, disorder)
        input_density = typical * taper[:, None]
        padded = np.pad(input_density, ((padding, padding), (0, 0)))
        real = np.pi*hilbert(padded, axis=0).imag[padding:-padding]
        # At the outermost taper point the real-axis Hilbert transform has zero imaginary part.
        green = real - 1j*np.pi*input_density
        zeta = mean_energy + bath + 1/green
        floor = 1e-10
        projected = (zeta.imag < floor).sum()
        # The window intentionally suppresses the tails. Keep the finite-grid update causal.
        zeta = zeta.real + 1j*np.maximum(zeta.imag, floor)
        next_bath = np.empty_like(bath)
        for i, patch in enumerate(eps):
            bubble = 1/(zeta[:, i, None] - patch)
            next_bath[:, i] = (bubble*centered_eps[i]).mean(axis=1)/bubble.mean(axis=1)
        residual = np.max(abs(next_bath-bath))
        if residual < tolerance:
            break
        bath += .5*(next_bath-bath)
    return input_density, site, residual, int(projected), iteration, mean_energy, taper


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--w", type=float, required=True)
    parser.add_argument("--cell", type=int, required=True)
    parser.add_argument("--eta", type=float, required=True)
    parser.add_argument("--energies", type=int, default=1024)
    parser.add_argument("--power", type=int, default=7)
    parser.add_argument("--nk", type=int, default=24)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    start = time.perf_counter()
    cell, eta = args.cell, args.eta
    n = cell**2
    fine, transform = regions(cell, args.nk)
    points = qmc.Sobol(n, seed=210).random_base2(args.power)
    disorder = args.w*(np.concatenate((points, 1-points)) - .5)
    limit = 17 + args.w/2
    energy = np.linspace(-limit, limit, args.energies)
    step = energy[1]-energy[0]
    typ, site, residual, projected, iterations, epsbar, taper = solve(
        energy, eta, fine, transform, disorder, 3e-6
    )
    typical_local = typ.mean(axis=-1)
    mass = step*typical_local.sum()
    # Subtract exact isolated-cluster Lorentzian poles to reduce the window-tail error.
    hc = np.repeat(((transform.conj().T*epsbar) @ transform)[None], len(disorder), axis=0)
    idx = np.arange(n)
    hc[:, idx, idx] += disorder
    eigen, modes = np.linalg.eigh(hc)
    weights = np.abs(modes)**2
    lorentz = eta / (np.pi*((energy[:, None, None]-eigen[None])**2 + eta**2))
    background = np.einsum("esi,sji->esj", lorentz, weights)
    columns = ("W cell eta energies samples nk t typical_mass raw normalized arithmetic "
               "isolated residual projected iterations wall_s").split()
    with args.out.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(columns)
        for t in (0., .25, .5, 1., 2., 4., 8., 16., 32.):
            phase = np.exp(-1j*t*energy)
            transform_typ = step*(phase @ typical_local)
            transform0 = np.einsum("si,sji->sj", np.exp(-1j*t*eigen), weights)
            amplitudes = transform0 + np.exp(eta*t)*step*np.einsum(
                "e,esj->sj", phase*taper, site-background
            )
            p_per_sample = 1 - np.mean(abs(amplitudes)**2, axis=1)
            writer.writerow([args.w, cell, eta, len(energy), len(disorder), args.nk, t,
                             mass, 1-abs(transform_typ)**2, 1-abs(transform_typ/mass)**2,
                             p_per_sample.mean(), 1-np.mean(abs(transform0)**2),
                             residual, projected, iterations, time.perf_counter()-start])
    print(f"{args.out.name}: {iterations} iterations, residual {residual:.3g}, projected {projected}",
          flush=True)


if __name__ == "__main__":
    main()
