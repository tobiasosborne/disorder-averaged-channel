"""Channel-level tests on a two-site Anderson system."""
from __future__ import annotations

import csv

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre


SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
CHOI_TERMS = np.array([[np.kron(sj.T, si) for sj in SIGMA] for si in SIGMA])
IDENTITY = np.eye(3)


def cross(h):
    x, y, z = h
    return np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])


A = 2 * cross((-1, 0, 0))
B = 2 * cross((0, 0, 1))


def choi_min(M):
    choi = (np.eye(4) + np.einsum("...ij,ijab->...ab", M, CHOI_TERMS)) / 4
    return np.linalg.eigvalsh(choi)[..., 0]


def exact(times, W, order=160, hopping=1):
    """Average rotations over the triangular distribution of |(v1-v2)/2|."""
    x, weight = roots_legendre(order)
    z = W * (x+1) / 4
    weight = weight * (1-(x+1)/2)
    if hopping == 0:
        dephasing = np.sinc(W*np.asarray(times)/(2*np.pi))**2
        return np.array([np.diag([a, a, 1.0]) for a in dephasing])
    h = np.column_stack((-hopping*np.ones_like(z), np.zeros_like(z), z))
    norm = np.linalg.norm(h, axis=1)
    axis = h / norm[:, None]
    projection = np.einsum("ni,nj->nij", axis, axis)
    projection[:, 0, 2] = projection[:, 2, 0] = 0
    cross_matrices = np.array([cross((a, 0, 0)) for a in axis[:, 0]])
    angle = 2*np.asarray(times)[:, None]*norm[None, :]
    c = np.cos(angle)
    s = np.sin(angle)
    return (np.sum(c*weight, axis=1)[:, None, None] * IDENTITY +
            np.einsum("tn,nij->tij", (1-c)*weight, projection) +
            np.einsum("tn,nij->tij", s*weight, cross_matrices))


def approximate(times, W):
    variance = W**2/24
    fourth_moment = W**4/240

    def derivative(_, flat):
        g0, g1, g2, g3, tcl2, tcl4, nz, aux = flat.reshape(8, 3, 3)
        k2 = variance * B @ g1 @ g0.T
        k4 = fourth_moment * B @ g3 @ g0.T - k2 @ (variance * g2 @ g0.T)
        return np.array([
            A @ g0, A @ g1 + B @ g0, A @ g2 + B @ g1, A @ g3 + B @ g2,
            (A + k2) @ tcl2, (A + k2 + k4) @ tcl4, A @ nz + variance * B @ aux,
            A @ aux + B @ nz,
        ]).ravel()

    state = np.zeros((8, 3, 3))
    state[[0, 4, 5, 6]] = IDENTITY
    sol = solve_ivp(derivative, (0, times[-1]), state.ravel(), t_eval=times, method="DOP853",
                    atol=2e-12, rtol=2e-11)
    if not sol.success:
        raise RuntimeError(sol.message)
    g0, _, g2, _, tcl2, tcl4, nz, _ = sol.y.reshape(8, 3, 3, -1).transpose(0, 3, 1, 2)
    return {"TCL2": tcl2, "TCL4": tcl4, "NZ2": nz, "PT2": g0+variance*g2}


def main():
    W = 4
    times = np.arange(401)/100
    truth = exact(times, W)
    quadrature_difference = np.max(abs(truth - exact(times, W, order=80)))
    print(f"Dimer exact Gauss refinement: {quadrature_difference:.3g}")
    print(f"Smallest exact channel Choi eigenvalue: {choi_min(truth).min():.8g}")
    pair = exact([1.0, 1.5], W)
    intermediate = np.linalg.solve(pair[0].T, pair[1].T).T
    print(f"Exact intermediate 1.0 -> 1.5 min Choi {choi_min(intermediate):.9g}, "
          f"smin earlier {np.linalg.svd(pair[0], compute_uv=False)[-1]:.9g}")
    distances = np.linalg.norm(truth[:, :, 2], axis=1)
    i = 50 + np.argmax(np.diff(distances)[50:])
    print(f"Trace distance at {times[i]:g},{times[i+1]:g}: {distances[i]:.9g},{distances[i+1]:.9g}")
    singular_time = 2*np.pi/W
    dephasing = exact([singular_time, 1.5*singular_time], W, hopping=0)
    print(f"No-hopping first singular t={singular_time:.9g}, revival {dephasing[1, 0, 0]:.9g}")

    predictions = approximate(times, W)
    with open("runs/dimer.csv", "w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["method", "t", "min_normalized_choi", "P_esc", "exact_P_esc"])
        for name, matrices in {"exact": truth, **predictions}.items():
            choi = choi_min(matrices)
            populations = (1-matrices[:, 2, 2])/2
            exact_populations = (1-truth[:, 2, 2])/2
            cp_bad = np.flatnonzero(choi < -1e-9)
            prob_bad = np.flatnonzero((populations < -1e-9) | (populations > 1+1e-9))
            print(name, "first non-CP", times[cp_bad[0]] if len(cp_bad) else None,
                  "first nonphysical escape", times[prob_bad[0]] if len(prob_bad) else None,
                  "min Choi at .25", f"{choi[25]:.7g}", "escape error at .5",
                  f"{populations[50]-exact_populations[50]:.7g}")
            writer.writerows(zip([name]*len(times), times, choi, populations, exact_populations))


if __name__ == "__main__":
    main()
