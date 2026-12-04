"""Independent real-space calculation of the periodic lattice second-order kernel."""
from __future__ import annotations

import numpy as np
from scipy.linalg import expm

from lattice import geometry, solve as fixed_step
from tcl_only import solve as analytic_lag


def check():
    side = 3
    k = np.indices((side, side)).reshape(2, -1).T
    nk = len(k)
    F = np.exp(2j*np.pi*k @ k.T/side)/np.sqrt(nk)
    distance = (k[:, None] - k[None, :]) % side
    H0 = -((distance != 0).sum(axis=2) == 1).astype(float)
    q = np.array([1, 0])
    shift_sites = (k+q) % side
    shift = shift_sites[:, 0]*side+shift_sites[:, 1]
    rng = np.random.default_rng(22)
    vector = rng.normal(size=nk) + 1j*rng.normal(size=nk)
    momentum_matrix = np.zeros((nk, nk), complex)
    momentum_matrix[shift, np.arange(nk)] = vector
    X = F @ momentum_matrix @ F.conj().T
    errors = []

    for lag in (0., 0.13, 0.31):
        U = expm(-1j*H0*lag)
        exact = np.zeros_like(X)
        for site in range(nk):
            n = np.zeros((nk, nk))
            n[site, site] = 1.
            Bx = -1j*(n @ X - X @ n)
            free_Bx = U @ Bx @ U.conj().T
            exact += -1j*(n @ free_Bx - free_Bx @ n)

        phase, _, _ = geometry(side, 0.01, lag)
        u = phase[-1]
        v = phase[-1, shift].conj()
        acted = u*np.mean(v*vector) + v*np.mean(u*vector) - (u*v.mean()+v*u.mean())*vector
        predicted_momentum = np.zeros_like(exact)
        predicted_momentum[shift, np.arange(nk)] = acted
        errors.append(np.max(abs(F @ predicted_momentum @ F.conj().T - exact)))
    assert max(errors) < 1e-12
    print(f"Maximum difference from direct real-space kernel: {max(errors):.3g}")

    # Odd L=3 makes the free return amplitude complex, so this also
    # tests the conjugations in the TCL loss at nonzero momentum transfer.
    times = np.array([0.25, 0.5])
    fine, _, _ = analytic_lag(side, 2., times, 1e-10)
    coarse = fixed_step(side, 1/128, 2., times)[:, :, 0]
    finer = fixed_step(side, 1/256, 2., times)[:, :, 0]
    coarse_error = np.max(abs(fine-coarse))
    fine_error = np.max(abs(fine-finer))
    assert fine_error < coarse_error/3 and fine_error < 2e-6
    print(f"Analytic vs stepped TCL2, L=3 and h=1/128, 1/256: {coarse_error:.4g}, {fine_error:.4g}")


if __name__ == "__main__":
    check()
