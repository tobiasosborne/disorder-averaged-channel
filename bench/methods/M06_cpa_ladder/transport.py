"""Write DOS and small-q CPA ladder coefficients in lattice units."""

import csv
from time import perf_counter

import numpy as np

from cpa import dispersion, solve


def main():
    start = perf_counter()
    eta = 1e-8
    n = 768
    eps, vx = dispersion(n)
    rows = []
    for w in (1, 2, 4, 8, 16):
        for e in np.arange(0, 4.001 + w / 2, 0.25):
            sigma, green = solve(e + 1j * eta, w)
            nu = -green.imag / np.pi
            gamma = -sigma.imag
            if gamma < 10 * eta:
                tau = d = ell = ""
                resolved = False
            else:
                g2 = 1 / ((e - sigma.real - eps)**2 + (eta + gamma)**2)
                chi0 = g2.mean()
                tau = 1 / (2 * gamma)
                d = gamma * ((vx[:, None] * g2)**2).mean() / chi0
                ell = np.sqrt(4 * d * tau)
                # Compare the finite-grid Ward bubble and D with a coarser k mesh.
                d2 = gamma * ((vx[::2, None] * g2[::2, ::2])**2).mean() / g2[::2, ::2].mean()
                resolved = (abs(chi0 * (eta + gamma) / (-green.imag) - 1) < 0.01
                            and abs(d2 / d - 1) < 0.01)
            es = (e, -e) if e else (e,)
            for signed_e in es:
                rows.append(dict(dist="uniform", W=w, E=signed_e, nu=nu, D=d, ell=ell,
                                 tau=tau, gamma=gamma, Sigma_re=np.sign(signed_e) * sigma.real,
                                 eta=eta, nk=n, resolved=int(resolved)))
    rows.sort(key=lambda row: (row["W"], row["E"]))
    with open("transport_inputs.csv", "w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Transport: {len(rows)} rows, {perf_counter() - start:.3f} s")


if __name__ == "__main__":
    main()
