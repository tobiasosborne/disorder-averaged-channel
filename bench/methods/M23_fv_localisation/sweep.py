"""Sparse real-energy fractional moments on Dirichlet squares."""

import argparse
import time
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu


HERE = Path(__file__).resolve().parent
EXPONENTS = np.array([
    .10, .15, .20, .25, .30, .35, .375, .40, .425, .45, .475,
    .50, .55, .60, .65, .70, .75, .80,
])


def moment_bound(w, s):
    return (8 / w)**s / (1 - s)


def prefactor(w, s, bonds, variant):
    k = moment_bound(w, s)
    if variant == "depleted_screen":
        return (bonds + 8) * k
    if variant == "full_optimistic":
        return (1 + k * bonds)**2
    if variant == "full_m11":
        d = 2**(1 + 7*s) / (1 - 2*s)
    elif variant == "full":
        d = (8*np.e/3)**s / (1 - 2*s)
    else:
        raise ValueError(variant)
    return (1 + k * d*d * bonds)**2


def uniform_pole(shift, half_width, exponents):
    """Uniform mean of |v-shift|^-s, including shifts far from the support."""
    shift = abs(shift)
    power = 1 - exponents
    hi = shift + half_width
    if shift <= half_width:
        total = hi**power + (half_width - shift)**power
    else:
        with np.errstate(divide="ignore"):
            total = -hi**power * np.expm1(power * np.log1p(-2*half_width / hi))
    return total / (2 * half_width * power)


def nested_order(ids):
    """Order rectangular subgrids before their central separators."""
    nx, ny = ids.shape
    if min(nx, ny) <= 7:
        return ids.ravel()
    x, y = nx//2, ny//2
    return np.concatenate([
        nested_order(ids[:x, :y]), nested_order(ids[:x, y+1:]),
        nested_order(ids[x+1:, :y]), nested_order(ids[x+1:, y+1:]),
        ids[x, :], ids[:x, y], ids[x+1:, y],
    ])


def diagonal_indices(template):
    diagonal = np.empty(template.shape[0], dtype=int)
    for i in range(len(diagonal)):
        start, end = template.indptr[i:i+2]
        diagonal[i] = start + np.searchsorted(template.indices[start:end], i)
    return diagonal


class Cavity:
    def __init__(self, radius):
        self.radius = radius
        l = 2*radius + 1
        self.n = l*l
        ids = np.arange(self.n).reshape(l, l)
        self.origin = ids[radius, radius]
        self.keep = np.arange(self.n) != self.origin
        x, y = np.indices((l, l))
        degree_out = ((x == 0).astype(int) + (x == l-1)
                      + (y == 0) + (y == l-1)).ravel()
        self.boundary = np.flatnonzero(degree_out[self.keep])
        self.multiplicity = degree_out[self.keep][self.boundary]
        self.bonds = int(self.multiplicity.sum())
        left = np.r_[ids[:, :-1].ravel(), ids[:-1, :].ravel()]
        right = np.r_[ids[:, 1:].ravel(), ids[1:, :].ravel()]
        row = np.r_[left, right]
        col = np.r_[right, left]
        self.hopping = coo_matrix((-np.ones(len(row)), (row, col)),
                                  shape=(self.n, self.n)).tocsc()
        self.rhs = -self.hopping[:, [self.origin]].toarray()[self.keep, 0].copy()
        self.neighbors = np.flatnonzero(self.rhs)
        template = self.hopping[self.keep][:, self.keep].tocsc()
        template.setdiag(np.ones(self.n-1))
        template.sort_indices()
        self.matrix = template
        self.diagonal = diagonal_indices(template)
        order = nested_order(ids)
        self.order = (np.cumsum(self.keep)-1)[order[order != self.origin]]
        self.nested_matrix = template[self.order][:, self.order].tocsc()
        self.nested_matrix.sort_indices()
        self.nested_diag = diagonal_indices(self.nested_matrix)
        self.nested_rhs = self.rhs[self.order]
        self.symbolic = None

    def response(self, v, energy, ordering="NESTED", pivot=.01):
        opts = {"SymmetricMode": True}
        if ordering == "STATIC":
            from static_ldl import solve, symbolic

            matrix = self.nested_matrix
            diag = v[self.order]-energy
            if self.symbolic is None:
                self.symbolic = symbolic(matrix.indptr, matrix.indices)
            z = solve(matrix.indptr, matrix.indices, *self.symbolic, diag, self.nested_rhs)
            matrix.data[self.nested_diag] = diag
            residual = np.max(abs(matrix @ z - self.nested_rhs))
            scale = 1 + (np.max(abs(diag))+4)*np.max(abs(z))
            if not np.isfinite(residual) or residual > 1e-10*scale:
                return self.response(v, energy, "NESTED", pivot)
            result = np.empty(self.n-1)
            result[self.order] = z
            return result
        if ordering == "NESTED":
            self.nested_matrix.data[self.nested_diag] = v[self.order] - energy
            z = splu(self.nested_matrix, permc_spec="NATURAL", diag_pivot_thresh=pivot,
                     options=opts).solve(self.nested_rhs)
            result = np.empty(self.n-1)
            result[self.order] = z
            return result
        self.matrix.data[self.diagonal] = v - energy
        return splu(self.matrix, permc_spec=ordering, diag_pivot_thresh=pivot,
                    options=opts).solve(self.rhs)

    def moments(self, v, energy, w, ordering="NESTED"):
        r = self.response(v, energy, ordering)
        shift = energy + r[self.neighbors].sum()
        logs = np.log(np.maximum(abs(r[self.boundary]), np.finfo(float).tiny))
        boundary_powers = self.multiplicity @ np.exp(logs[:, None] * EXPONENTS)
        return boundary_powers * uniform_pole(shift, w/2, EXPONENTS)


def sweep(w, radius, samples, step, seed, ordering, refine_to):
    rng = np.random.default_rng(np.random.SeedSequence([seed, w, radius]))
    cavity = Cavity(radius)
    band_edge = 4+w/2
    energy_grid = np.r_[np.arange(0, band_edge, step), band_edge]
    if refine_to:
        refinement = np.arange(step/2, min(refine_to, energy_grid[-1]), step)
        energy_grid = np.sort(np.r_[energy_grid, refinement])
    data = np.empty((len(energy_grid), samples, len(EXPONENTS)))
    timing = np.empty(len(energy_grid))
    cpu = np.empty_like(timing)
    if ordering == "STATIC":
        cv = Cavity(1)
        cv.response(np.arange(cv.n-1)+1., -10., ordering)
    for j, energy in enumerate(energy_grid):
        start = time.perf_counter()
        start_cpu = time.process_time()
        for k in range(samples):
            data[j, k] = cavity.moments(rng.uniform(-w/2, w/2, cavity.n-1), energy, w, ordering)
        timing[j] = time.perf_counter() - start
        cpu[j] = time.process_time() - start_cpu
    if not np.all(np.isfinite(data)):
        raise ArithmeticError("Nonfinite moment")
    return energy_grid, data, timing, cpu


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("w", type=int)
    parser.add_argument("radius", type=int)
    parser.add_argument("samples", type=int)
    parser.add_argument("--step", type=float, default=.5)
    parser.add_argument("--refine-to", type=float, default=0.)
    parser.add_argument("--seed", type=int, default=202623)
    parser.add_argument("--tag", default="main")
    parser.add_argument("--ordering", default="NESTED", choices=["NESTED", "STATIC"])
    args = parser.parse_args()
    if args.w <= 0 or args.radius < 1 or args.samples < 2:
        parser.error("Use positive disorder, a half-side of at least one, and at least two samples.")
    if not np.isfinite(args.step) or args.step <= 0:
        parser.error("The energy step must be positive and finite.")
    energies, data, wall, cpu = sweep(args.w, args.radius, args.samples, args.step, args.seed,
                                     args.ordering, args.refine_to)
    out = HERE / "runs"
    out.mkdir(exist_ok=True)
    np.savez_compressed(out / f"{args.tag}_W{args.w}_L{args.radius}.npz",
                        energy=energies, data=data, wall=wall, cpu=cpu, ordering=args.ordering)
    bonds = 4*(2*args.radius+1)
    for variant in ["full", "full_m11", "full_optimistic", "depleted_screen"]:
        ss = EXPONENTS[EXPONENTS < .5] if variant in ("full", "full_m11") else EXPONENTS
        estimate = data.mean(axis=1)[:, :len(ss)] * prefactor(args.w, ss, bonds, variant)
        k = np.argmin(estimate.max(axis=0))
        j = estimate[:, k].argmax()
        print(f"{variant} {estimate[j,k]:.5g} s={ss[k]:.3g} E={energies[j]:.2f}")
    print(f"W={args.w} L={args.radius} N={args.samples}"
          f" wall={wall.sum():.3f}s cpu={cpu.sum():.3f}s")


if __name__ == "__main__":
    main()
