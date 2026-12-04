"""Independent quadrature and dense inverse checks of the conditional estimator."""

import json
import time

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_jacobi

from sweep import Cavity, EXPONENTS, HERE, uniform_pole


def direct_check():
    rng = np.random.default_rng(744902)
    largest = 0.
    cases = 0
    for radius in (1, 2):
        cv = Cavity(radius)
        hopping = cv.hopping.toarray()
        for energy in (0., 1.25, 4.):
            w = 8
            v = rng.uniform(-w/2, w/2, cv.n)
            cavity_v = v[cv.keep]
            v[cv.origin] = 0.
            h0 = hopping + np.diag(v - energy)
            cavity_det = np.linalg.det(h0[cv.keep][:, cv.keep])
            pole = -np.linalg.det(h0) / cavity_det
            cv_moments = cv.moments(cavity_v, energy, w)
            for exponent in (.20, .425, .65):
                result_index = int(np.flatnonzero(EXPONENTS == exponent)[0])

                def direct(site_potential):
                    v[cv.origin] = site_potential
                    h = hopping + np.diag(v - energy)
                    column = np.linalg.solve(h, np.eye(cv.n)[:, cv.origin])
                    return cv.multiplicity @ abs(column[cv.keep][cv.boundary])**exponent

                if abs(pole) < w/2:
                    nodes, weights = roots_jacobi(32, 0, -exponent)
                    result = 0.
                    for direction in [-1, 1]:
                        length = w/2 - direction*pole
                        distance = (1+nodes)*length/2
                        values = [direct(pole + direction*d) * d**exponent for d in distance]
                        result += weights @ values * (length/2)**(1-exponent)
                else:
                    result = quad(direct, -w/2, w/2, epsabs=1e-10, epsrel=1e-10,
                                  limit=200)[0]
                result /= w
                largest = max(largest, abs(result/cv_moments[result_index] - 1))
                cases += 1
    assert largest < 1e-7
    return {"dense_quadrature_cases": cases, "dense_quadrature_max_rel": largest}


def comparison():
    rng = np.random.default_rng(698746)
    cv = Cavity(8)
    w, energy, n = 16, 0., 4096
    ss = np.array([.30, .40, .475])
    raw = np.empty((n, len(ss)))
    integrated = np.empty_like(raw)
    order_error = 0.
    for j in range(n):
        v = rng.uniform(-w/2, w/2, cv.n-1)
        v0 = rng.uniform(-w/2, w/2)
        r = cv.response(v, energy)
        a = energy + r[cv.neighbors].sum()
        power = cv.multiplicity @ abs(r[cv.boundary, None])**ss
        raw[j] = power * abs(v0-a)**(-ss)
        integrated[j] = power * uniform_pole(a, w/2, ss)
        if j < 32:
            r2 = cv.response(v, energy, "COLAMD", 1.)
            a2 = energy + r2[cv.neighbors].sum()
            x2 = (cv.multiplicity @ abs(r2[cv.boundary, None])**ss) * uniform_pole(a2, w/2, ss)
            order_error = max(order_error, np.max(abs(x2 / integrated[j] - 1)))
    assert order_error < 1e-7
    return {
        "w": w, "L": cv.radius, "energy": energy, "n": n, "s": ss.tolist(),
        "raw_mean": raw.mean(axis=0).tolist(),
        "conditional_mean": integrated.mean(axis=0).tolist(),
        "variance_ratio_raw_to_conditional": (raw.var(axis=0)/integrated.var(axis=0)).tolist(),
        "paired_z": ((raw-integrated).mean(axis=0) / ((raw-integrated).std(axis=0)/np.sqrt(n))).tolist(),
        "ordering_draws": 32, "ordering_max_rel": float(order_error),
    }


if __name__ == "__main__":
    start = time.process_time()
    result = direct_check() | comparison()
    result["cpu_s"] = time.process_time() - start
    (HERE / "validation.json").write_text(json.dumps(result, indent=2) + "\n")
    print(result)
