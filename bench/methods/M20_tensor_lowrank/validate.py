"""Cross-check two sampled fibres against the shared per-fibre propagator."""
import csv
from pathlib import Path
import sys

import numpy as np

from diagnostic import lattice, potential_draws, propagate, weights

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "common"))
from anderson import cheb_box_moments, cheb_order, initial_state, pin_from_moments


def main():
    rows = []
    L, world, seed, m = 24, 49, 382, 2
    x, y, neighbors, origin = lattice(L)
    mask = np.abs(x) + np.abs(y) <= 1
    select = (x + world // 2) * world + y + world // 2
    for W in (1, 4, 16):
        times = np.array([0.25, 0.5, 1.0])
        a = 4 + W / 2
        order = cheb_order(a * max(times), 1e-13)
        near, far = potential_draws(seed, world**2, select, m, W)
        coeff, orders = weights(a, times)
        state = propagate(near, far, mask, neighbors, origin, a, coeff, orders, m)
        for i in range(m):
            for j in range(m):
                v = np.where(mask, near[i], far[j]).reshape((2 * L + 1, 2 * L + 1))
                for R in (0, 3):
                    inside = np.maximum(np.abs(x), np.abs(y)) <= R
                    moments = cheb_box_moments(v, initial_state(R, "A"), R, order, a)
                    exact = 1 - pin_from_moments(moments, times, a)
                    test = 1 - np.sum(np.abs(state[:, i, j, :][:, inside])**2,
                                      axis=1, dtype=np.float64)
                    for t, reference, value in zip(times, exact, test, strict=True):
                        error = abs(reference - value)
                        assert error < 5e-7
                        rows.append(dict(W=W, R=R, t=t, near=i, far=j, shared=reference,
                                         diagnostic=value, abs_error=error))
    with (HERE / "validate_fibres.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
