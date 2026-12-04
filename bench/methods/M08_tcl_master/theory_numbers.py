"""Numerical evaluations of the analytic bounds and secular term."""
from __future__ import annotations

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import j0


def radii(z):
    u = z*z/6
    D = (np.cosh(z)-1-z*z/2)/3
    return np.array([D+np.expm1(u)-u, D+np.cosh(z/np.sqrt(3))-1-u, D])/2


def main():
    for tol in (1e-4, 1e-3, 1e-2):
        cutoffs = [brentq(lambda z: radii(z)[i]-tol, 0.01, 2.) for i in range(3)]
        print(f"Tolerance {tol:g}, TCL2 NZ2 PT2 Wt thresholds:", *cutoffs)
    for t in (4, 16, 64, 256, 1024):
        value, estimated_quad_error = quad(lambda s: j0(2*s)**2, 0, t, limit=4000)
        print(f"t={t}, -diagonal/sigma^2 at E_k=0: {2*value:.9g}, "
              f"quadrature error estimate: {2*estimated_quad_error:.2g}")


if __name__ == "__main__":
    main()
