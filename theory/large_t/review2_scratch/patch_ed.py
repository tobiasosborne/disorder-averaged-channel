"""Axial transfer on a full 7x7 square by quadrature in physical potentials.

The only reweighted potentials are the axial midpoint and endpoint. The
midpoint uses a uniform asinh-detuning stratum plus a Gaussian stratum.
The endpoint uses Cauchy strata centered by a regularized bare onsite shift.
Evaluate the observable by dense diagonalization of each full Hamiltonian.
"""
import argparse
import numpy as np
from scipy.special import ndtri
from scipy.stats import qmc


def normal_pdf(v):
    return np.exp(-v**2 / 2) / np.sqrt(2 * np.pi)


def cauchy_pdf(v, scale):
    return scale / (np.pi * (scale**2 + v**2))


def run(hopping, reps, exponent):
    side = 7
    nsites = side**2
    sites = np.arange(nsites).reshape(side, side)
    coords = np.indices((side, side)).reshape(2, nsites).T
    adjacency = (np.abs(coords[:, None] - coords).sum(axis=-1) == 1)
    root, middle, target = sites[3, 3:6]
    other = np.setdiff1d(np.arange(nsites), [middle, target])
    root_nb = np.flatnonzero(adjacency[root] & (np.arange(nsites) != middle))
    target_nb = np.flatnonzero(adjacency[target] & (np.arange(nsites) != middle))
    length = np.arcsinh(2 / hopping)
    replicate_means = []
    for rep in range(reps):
        draw = qmc.Sobol(nsites + 2, scramble=True, seed=98274 + rep)
        samples = []
        for _ in range(2**(exponent - 8)):
            point = draw.random(256)
            field = np.zeros((len(point), nsites))
            field[:, other] = ndtri(point[:, 4:])
            origin = field[:, root]
            delta = hopping * np.sinh(length * (2 * point[:, 1] - 1))
            field[:, middle] = np.where(point[:, 0] < .90, origin + delta, ndtri(point[:, 1]))
            delta = field[:, middle] - origin
            midpoint_density = (.10 * normal_pdf(field[:, middle])
                                + .90 * (np.abs(delta) <= 2)
                                / (2 * length * np.hypot(delta, hopping)))
            ratio = normal_pdf(field[:, middle]) / midpoint_density
            difference = field - origin[:, None]
            reciprocal = difference / (difference**2 + (3 * hopping)**2)
            center = origin + hopping**2 * (reciprocal[:, target_nb].sum(axis=1)
                                           - reciprocal[:, root_nb].sum(axis=1))
            width = 2 * hopping**2 / np.hypot(delta, hopping)
            scale = np.where(point[:, 2] < .85, width, 16 * width)
            deviation = scale * np.tan(np.pi * (point[:, 3] - .5))
            field[:, target] = center + deviation
            endpoint_density = .85 * cauchy_pdf(deviation, width) + .15 * cauchy_pdf(deviation, 16 * width)
            ratio *= normal_pdf(field[:, target]) / endpoint_density

            # Subtract the root potential uniformly to reduce numerical error in
            # resolving the small doublet without changing any eigenvectors.
            matrix = np.broadcast_to(-hopping * adjacency, (len(point), nsites, nsites)).copy()
            diagonal = np.arange(nsites)
            matrix[:, diagonal, diagonal] = field - origin[:, None]
            _, vectors = np.linalg.eigh(matrix)
            plateau = np.sum((vectors[:, root, :] * vectors[:, target, :])**2, axis=-1)
            samples.extend(plateau * ratio / (hopping**2 * np.log(1 / hopping)))
        replicate_means.append(np.mean(samples))
        print(f"h={hopping:g} rep={rep + 1} axial_scaled={replicate_means[-1]:.8f}"
              f" max_scaled_sample={np.max(samples):.5f}", flush=True)
    print(f"h={hopping:g} mean={np.mean(replicate_means):.8f}"
          f" replicate_SE={np.std(replicate_means, ddof=1) / np.sqrt(reps):.8f}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reps", type=int, default=12)
    parser.add_argument("--exponent", type=int, default=14)
    parser.add_argument("h", type=float, nargs="+")
    args = parser.parse_args()
    for h in args.h:
        run(h, args.reps, args.exponent)
