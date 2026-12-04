"""Cross-check the propagation against exact free motion and the shared implementation."""

import json
from pathlib import Path
import sys

import numpy as np
from scipy.special import jv

from solver import Solver

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import cheb_box_moments, cheb_order, initial_state, pin_from_moments


def main():
    checks = []
    rng = np.random.default_rng(71203)
    for R, t in [(0, 0.25), (3, 4), (0, 32), (3, 64)]:
        solver = Solver(0, R, t)
        got = solver(rng.random((1, solver.dimension)))[0]
        expected = 1 - np.sum(jv(np.arange(-R, R + 1), 2 * t)**2)**2
        error = abs(got - expected)
        assert error <= solver.bias()
        checks.append(dict(check="free Bessel", W=0, R=R, t=t, error=error))
    for W, R, t in [(4, 0, 1), (4, 3, 4), (8, 0, 8), (16, 3, 64)]:
        solver = Solver(W, R, t)
        K = cheb_order(solver.a * t, 1e-13)
        L = max(solver.L, (K + 1) // 2 + R + 1)
        potential = rng.uniform(-W / 2, W / 2, size=(2 * L + 1, 2 * L + 1))
        samples = np.array([0.5 + potential[L+i, L+j] / W for i, j in solver.coordinates])
        M = cheb_box_moments(potential, initial_state(R, "A"), R, K, solver.a)
        expected = 1 - pin_from_moments(M, [t], solver.a)[0]
        got = solver(samples[None, :])[0]
        error = abs(got - expected)
        assert error <= solver.bias() + 1e-11
        checks.append(dict(check="shared Chebyshev", W=W, R=R, t=t, error=error))
    for item in checks:
        print(item)
    Path("validation.json").write_text(json.dumps(checks, indent=2) + "\n")


if __name__ == "__main__":
    main()
