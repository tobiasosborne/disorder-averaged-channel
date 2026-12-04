"""Finite-time CPA Bethe-Salpeter calculation on the square lattice."""

from argparse import ArgumentParser
import csv
from time import perf_counter

import numpy as np
from scipy.fft import dctn, fft2, ifft2
from scipy.special import jv

from cpa import dispersion, solve, uniform_vertex_diagonal

RADII = (0, 3, 10)
TIMES = np.array([0, .25, .5, 1, 2, 4, 8, 16, 32, 64, 128, 256])


def ellipse(n, bound, height):
    theta = (2 * np.pi / n) * (np.arange(n // 2) + 0.5)
    z = bound * np.cos(theta) + 1j * height * np.sin(theta)
    dz = -bound * np.sin(theta) + 1j * height * np.cos(theta)
    return z, dz / (1j * n)


def evaluate_time(krr, kra, z, weights, times):
    """Combine the upper/upper, upper/lower and conjugate contour pairs."""
    phase = np.exp(-1j * times[:, None] * z)
    minus = phase * weights
    plus = weights / phase
    rr = np.einsum("ti,bij,tj->bt", minus, krr, plus, optimize=True)
    ra = np.einsum("ti,bij,tj->bt", minus, kra, minus.conj(), optimize=True)
    ar = np.einsum("ti,bij,tj->bt", plus, kra, plus.conj(), optimize=True)
    return (2 * rr + ra + ar).real, 2 * rr.real, (ra + ar).real


def box_weights(n, radius):
    occupied = np.zeros(n)
    occupied[np.arange(-radius, radius + 1) % n] = 1
    weights = np.fft.fft(occupied).real
    return weights[:, None] * weights / n**2


def medium(z, w, n):
    eps, _ = dispersion(n)

    def local(q):
        return (1 / (q - eps)).mean()

    sigma = np.empty(z.size, complex)
    green = np.empty_like(sigma)
    gk = np.empty((z.size, n, n), complex)
    for i, zi in enumerate(z):
        guess, _ = solve(zi, w)
        sigma[i], green[i] = solve(zi, w, local=local, start=guess)
        gk[i] = 1 / (zi - sigma[i] - eps)
    return sigma, green, gk


def two_particle(w, n, ne, height, times, crossed=False):
    """Return contour-integrated boxes and total mass, preserving the raw Ward check."""
    start = perf_counter()
    if n % 2 or ne % 2 or n <= 2 * max(RADII) + 1:
        raise ValueError("Both grids must be even, and nk must accommodate the largest box")
    z, weights = ellipse(ne, 4.5 + w / 2, height)
    sigma, green, gk = medium(z, w, n)
    gx = ifft2(gk)
    windows = np.stack([box_weights(n, r) for r in RADII])
    if crossed:
        bubble_transform = fft2
    else:
        # Restrict the even momentum transform to one quadrant. A type-I DCT
        # agrees with the full FFT at these frequencies, including the endpoints.
        half = n // 2 + 1
        multiplicity = np.full(half, 2)
        multiplicity[[0, -1]] = 1
        windows = windows[:, :half, :half] * multiplicity[:, None] * multiplicity
        gx = np.ascontiguousarray(gx[:, :half, :half])

        def bubble_transform(product):
            return dctn(product, type=1, overwrite_x=True)

        del gk

    box = windows.reshape(len(RADII), -1).astype(complex)
    nout = len(RADII) + 1
    kernels = np.empty((2, nout * (1 + 2 * crossed), z.size, z.size), complex)
    ward = 0.0
    cross = Crossed(n, box) if crossed else None
    last = z.size - 1
    for sector in range(2):
        advanced = sector == 1
        g2 = gx.conj() if advanced else gx
        sigma2 = sigma.conj() if advanced else sigma
        green2 = green.conj() if advanced else green
        z2 = z.conj() if advanced else z
        if cross is not None:
            gk2 = gk.conj() if advanced else gk
        for i in range(z.size):
            for j in range(min(i, last - i) + 1):
                dg = green[i] - green2[j]
                if w == 0:
                    vertex = 0
                elif abs(dg) < 1e-10:
                    vertex = uniform_vertex_diagonal((green[i] + green2[j]) / 2, w)
                else:
                    vertex = (sigma[i] - sigma2[j]) / dg
                bubble = bubble_transform(gx[i] * g2[j])
                phi = bubble / (1 - vertex * bubble)
                full = kernels[sector, :, i, j]
                full[:nout-1] = box @ phi.ravel()
                full[nout-1] = phi[0, 0]
                dz = z[i] - z2[j]
                if dz:
                    ward = max(ward, abs(phi[0, 0] + dg / dz) / (1 + abs(phi[0, 0])))
                if cross is not None:
                    full[nout:] = cross(gk[i], gk2[j], vertex * (phi * vertex))
                if i != j:
                    kernels[sector, :, j, i] = full.conj() if advanced else full
                # Bipartite symmetry: z[last-i] = -conj(z[i]).
                if i + j != last:
                    kernels[sector, :, last-i, last-j] = full.conj()
                    if i != j:
                        kernels[sector, :, last-j, last-i] = full if advanced else full.conj()
    result = evaluate_time(*kernels, z, weights, times)
    return result, ward, perf_counter() - start


class Crossed:
    """Direct insertion of a maximally crossed ladder in the particle-hole bubble."""

    def __init__(self, n, box):
        kx, ky = np.indices((n, n))
        self.qx, self.qy = np.where((kx <= n // 2) & (ky <= kx))
        ix = (self.qx[:, None, None] + kx) % n
        iy = (self.qy[:, None, None] + ky) % n
        self.indices = (ix, iy)
        self.phase = np.exp(2j * np.pi / n *
                            (self.qx[:, None, None] * kx + self.qy[:, None, None] * ky))
        multiplicity = np.where(self.qx == self.qy, 1, 2)
        for q in (self.qx, self.qy):
            multiplicity *= np.where((q == 0) | (q == n // 2), 1, 2)
        assert multiplicity.sum() == n * n
        self.weights = box[:, self.qx * n + self.qy] * multiplicity

    def __call__(self, g1, g2, vertex):
        cx = ifft2(vertex)
        legs = g1[self.indices]
        legs *= g2
        inner = ifft2(legs, overwrite_x=True)
        # C(k+k'+q) couples two Fourier transforms at the same x.
        inner *= inner
        inner *= self.phase
        bare = np.einsum("qij,ij->q", inner, cx)
        # Also remove the momentum-independent part (the x=0 projection).
        nonlocal_only = bare - cx[0, 0] * inner[:, 0, 0]
        return np.r_[self.weights @ bare, bare[0],
                     self.weights @ nonlocal_only, nonlocal_only[0]]


def write_run(path, values, ws, radii, times, ne, nk, height, crossed):
    with open(path, "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["W", "R", "t", "P_in", "RR_AA", "RA_AR", "mass", "ward",
                         "nk", "ne", "height", "wall_s", "crossed_dPin", "crossed_dMass",
                         "nonlocal_dPin", "nonlocal_dMass"])
        nout = len(radii) + 1
        for w, (sectors, ward, elapsed) in zip(ws, values):
            total, rr, ra = sectors
            for i, r in enumerate(radii):
                for j, t in enumerate(times):
                    corrections = (
                        [total[nout+i, j], total[2*nout-1, j],
                         total[2*nout+i, j], total[3*nout-1, j]]
                        if crossed else [""] * 4
                    )
                    writer.writerow([w, r, t, total[i, j], rr[i, j], ra[i, j], total[nout-1, j],
                                     ward, nk, ne, height, elapsed, *corrections])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--w", nargs="+", type=float, default=[1, 2, 4, 8, 16])
    parser.add_argument("--nk", type=int, required=True)
    parser.add_argument("--ne", type=int, required=True)
    parser.add_argument("--height", type=float, required=True)
    parser.add_argument("--tmax", type=float, required=True)
    parser.add_argument("--crossed", action="store_true")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    times = TIMES[TIMES <= args.tmax]
    values = []
    for w in args.w:
        result, ward, elapsed = two_particle(w, args.nk, args.ne, args.height, times, args.crossed)
        values.append((result, ward, elapsed))
        write_run(args.out, values, args.w, RADII, times, args.ne, args.nk, args.height, args.crossed)
        err = np.max(abs(result[0][len(RADII)] - 1))
        print(f"W={w:g}: {elapsed:.2f} s, Ward residual {ward:.2e}, mass error {err:.2e}", flush=True)
        if w == 0:
            bessel = np.array([(jv(np.arange(-r, r+1)[:, None], 2*times)**2).sum(axis=0)**2
                               for r in RADII])
            error = np.max(np.abs(bessel - result[0][:len(RADII)]))
            print(f"W=0 Bessel probability max difference {error:.3g}", flush=True)


if __name__ == "__main__":
    main()
