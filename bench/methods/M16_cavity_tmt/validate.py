"""Check the recursive resolvent against finite-graph ED and the clean infinite tree."""
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad_vec
from scipy.special import j0

from cavity import amplitudes, frequency_grid, population, transform_kernel, update

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import escape_samples


def hierarchy(cactus, depth):
    groups = []
    level = [0]
    count = 1
    for _ in range(depth):
        children = []
        for parent in level:
            width = (6 if cactus else 4) if parent == 0 else 3
            new = list(range(count, count + width))
            groups.append((parent, new))
            children.extend(new)
            count += width
        level = children
    H = np.zeros((count, count))
    for parent, child in groups:
        if cactus:
            for a, b, c in np.reshape(child, (-1, 3)):
                for i, j in [(parent, a), (a, b), (b, c), (c, parent)]:
                    H[i, j] = H[j, i] = -1
        else:
            H[parent, child] = H[child, parent] = -1
    return H, groups


def validate_finite(cactus, W, rng):
    graph = "cactus" if cactus else "tree"
    depth = 3 if cactus else 4
    H0, hierarchy_rows = hierarchy(cactus, depth)
    E, window = frequency_grid(W, 256)
    eta = .0125
    times = np.array([.25, .5, 1, 4, 16, 64, 128, 256])
    kernel = transform_kernel(E, window, eta, times)
    worst_G = 0.0
    worst_A = np.zeros(len(times))
    for _ in range(6):
        onsite = rng.uniform(-W / 2, W / 2, len(H0))
        values, vectors = np.linalg.eigh(H0 + np.diag(onsite))
        weights = vectors[0, :] ** 2
        expected_G = np.sum(weights / (E[:, None] + 1j * eta - values), axis=1)
        expected_A = weights @ np.exp(-1j * np.outer(values, times))
        pool = 1 / (E[None, :] - onsite[:, None] + 1j * eta)
        for parent, children in reversed(hierarchy_rows):
            update(pool, E, eta, np.array([children]), onsite[parent:parent + 1],
                   pool[parent:parent + 1], cactus, parent == 0)
        worst_G = max(worst_G, np.max(np.abs(pool[0] - expected_G)))
        recovered_A = amplitudes(-pool[:1].imag, E, eta, onsite[:1], kernel, times)[0]
        worst_A = np.maximum(worst_A, np.abs(recovered_A - expected_A))
    print(f"{graph} W={W}, depth={depth}, vertices={len(H0)}, max_G_error={worst_G:.3g}")
    print("  amplitude errors at", times.tolist(), ":", np.round(worst_A, 9).tolist())
    assert worst_G < 1e-8
    assert np.max(worst_A) < 3e-4


def clean_checks():
    vals, _, _, _, _, _ = population(0, "tree", 12, 72, 12, .02, 128, 1)
    from cavity import TIMES
    scale = 2 * np.sqrt(3)

    def tree_density(E):
        return 2 * np.sqrt(max(0, scale**2 - E**2)) / (np.pi * (16 - E**2))

    exact = quad_vec(lambda E: tree_density(E) * np.cos(E * TIMES), -scale, scale,
                     epsabs=1e-11)[0] ** 2
    print("clean infinite tree max probability error, t=.25..256:",
          np.max(np.abs(vals[0, 4:] - exact[4:])))
    print("clean t=0 windowed mass squared:", vals[0, 0])
    assert np.max(np.abs(vals[0, 4:] - exact[4:])) < 2e-4
    times = np.array([.25, .5, 1, 2, 4])
    check = escape_samples(0, 0, "A", times, 1)[0]
    print("clean square Chebyshev vs Bessel max error:", np.max(abs(check - 1 + j0(2 * times)**4)))
    for t in [.025, .05, .1]:
        a = quad_vec(lambda E: tree_density(E) * np.cos(E * t), -scale, scale)[0]
        print(f"clean geometry diff / t^4 at {t:g}:", (j0(2*t)**4 - a**2) / t**4)


if __name__ == "__main__":
    rng = np.random.default_rng(9987)
    for cactus in [False, True]:
        for W in [4, 16]:
            validate_finite(cactus, W, rng)
    clean_checks()
