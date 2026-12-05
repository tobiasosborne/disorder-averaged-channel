"""Independent checks of the kernel, geometry, and conditional proposal."""
from itertools import combinations
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import brentq
from analyze import multiplicities
from run import (CELLS, NT, TIMES, cauchy_pdf, crop, diagonalize, geodesic_weight,
                 library, normal_pdf, patch, regions, resonance, rng_for, site_windows,
                 targeted_fields)


def main():
    for r in range(1, 11):
        for k in range(r + 1):
            orbit = {(a*x, b*y) for x,y in [(r,k),(k,r)] for a in [-1,1] for b in [-1,1]}
            counted = multiplicities(np.array([r]), np.array([k]), 12)[0]
            for d in range(1, 13):
                assert counted[0,d-1] == sum(x >= d for x,y in orbit)
                assert counted[1,d-1] == sum(max(abs(x),abs(y)) >= d for x,y in orbit)
    print('All 65 orbit multiplicities match explicit square symmetries')
    rng = np.random.default_rng(939028)
    t_idx = [35, 60, 75, 96]
    nodes, gauss_weights = np.polynomial.legendre.leggauss(128)
    max_quadrature = 0.
    max_sinc = 0.
    max_site = 0.
    max_cov = 0.
    for sigma in (2.309, 4., 6., 12., 24.):
        side = 7
        field = rng.normal(0, sigma, (side, side))
        e, u = diagonalize(field)
        n = len(e)
        origin = n // 2
        rotated, _, _ = regions(e, u, side, 3)
        b = u * u[origin]
        x = np.arange(n) % side - side // 2
        y = np.arange(n) // side - side // 2
        diff = e[:, None] - e
        for i in t_idx:
            time = TIMES[i]
            # Composite time-domain quadrature to avoid aliasing the highest frequency.
            breaks = np.linspace(0, time, max(2, int(time * np.ptp(e) / 80) + 2))
            width = np.diff(breaks) / 2
            points = (breaks[:-1, None] + width[:, None] * (nodes + 1)).ravel()
            weights = (gauss_weights * width[:, None]).ravel() / time
            amplitudes = b @ np.exp(-1j * e[:, None] * points)
            density = abs(amplitudes) ** 2 @ weights
            independent = np.sum((b @ np.sinc(diff * time / np.pi)) * b, axis=1)
            for d in range(1, 4):
                multiplicity = np.mean([x >= d, -x >= d, y >= d, -y >= d], axis=0)
                square = np.maximum(abs(x), abs(y)) >= d
                assert square @ density / 4 <= multiplicity @ density <= square @ density / 2
                for obs, mask in enumerate([multiplicity, square]):
                    max_quadrature = max(max_quadrature, abs(mask @ density - rotated[obs, d-1, i]))
                    max_sinc = max(max_sinc, abs(mask @ independent - rotated[obs, d-1, i]))
        target = origin + 2
        direct, _, _ = site_windows(e, b[target])
        reference = np.einsum('i,tij,j->t', b[target],
                              np.sinc(TIMES[:, None, None] * diff / np.pi), b[target])
        # At very late times different argument rounding has an envelope of order ulp.
        max_site = max(max_site, np.max(abs(reference - direct[:NT])))
        h = patch(side).copy()
        h.flat[::n+1] = field.ravel()
        ev, uv = eigh(h, driver='evr')
        alternate, _, _ = regions(ev, uv, side, 3)
        max_cov = max(max_cov, np.max(abs(alternate[:, :, t_idx] - rotated[:, :, t_idx])))
    print(f'Absolute discrepancy | time quadrature {max_quadrature:.3g} | NumPy kernel {max_sinc:.3g}'
          f' | site kernel {max_site:.3g} | alternate LAPACK {max_cov:.3g}')
    assert max(max_quadrature, max_sinc, max_site, max_cov) < 1e-10

    phases = np.ascontiguousarray(np.exp(rng.uniform(-25, 39, 65536)))
    unity = np.ones(1)
    observed = np.empty_like(phases)
    library().kernel_tile(len(phases), 1, phases.ctypes.data, unity.ctypes.data,
                          observed.ctypes.data)
    reference = np.sin(phases) / phases
    error = np.max(abs(reference - observed))
    print(f'Absolute sinc discrepancy over exp([-25, 39]): {error:.3g}')
    assert error < 1e-14

    # Compare the dynamic program with explicit products over all monotone paths.
    field = rng.normal(0, 4., (9, 9))
    r, k, center = 3, 2, 4
    mixtures = []
    for scale in (2., 6.):
        values = []
        for vertical in combinations(range(r+k), k):
            x, y = center, center
            ratio = 1.
            for i in range(r+k-1):
                y += i in vertical
                x += i not in vertical
                w = field[y,x]
                ratio *= .25 + .75 * cauchy_pdf(w,field[center,center],scale) / normal_pdf(w,4.)
            values.append(ratio)
        mixtures.append(np.mean(values))
    direct_path = 1 / (.18 + .41 * sum(mixtures))
    assert abs(direct_path - geodesic_weight(field,r,k,4.)) < 1e-14
    print('Marginal geodesic weight agrees with all ten explicitly enumerated paths')

    # An easy-to-integrate independent two-Gaussian/Cauchy weighting check.
    sigma = 24.
    f = lambda z: (z >= 0) * (1 + z / sigma) ** -2
    density = lambda z: .08 * normal_pdf(z, sigma) + .92 * cauchy_pdf(z, 8, .035)
    integrals = [quad(lambda z: func(z), 0, np.inf, epsabs=1e-10)[0] for func in
                 [lambda z: f(z)*normal_pdf(z, sigma),
                  lambda z: f(z)*normal_pdf(z,sigma)/density(z)*density(z)]]
    assert abs(integrals[0] - integrals[1]) < 1e-10
    r, k = 2, 0
    field = rng.normal(0, sigma, (7, 7))
    z, weight = resonance(field, r, k, [sigma, .4, .4, .4, .4, .4])
    assert np.isfinite(z) and 0 <= weight <= 12.5
    j = np.arange(-30, 31)
    cdf = lambda z: np.sum((1 - 4*j*j*z*z)*np.exp(-2*j*j*z*z))
    print('Bridge crossing constants:', [round(2 / np.sqrt(3) * brentq(lambda z: cdf(z)-f, .4, 4), 8)
                                        for f in (.1, .25, .5, .75, .9)])


def check_resonant_field():
    label, stratum, sample = 's24', 6, 950
    sigma, side, paired_side, split, *_ = CELLS[label]
    r, k, _, field, draw, _ = targeted_fields(
        rng_for(label, 'tilt', stratum, sample), sigma, split, stratum,
        max(side, paired_side)//2, 'tilt')
    field = crop(field, side).copy()
    n = side * side
    landing = n//2 + r + k*side
    field.flat[landing], _ = resonance(field, r, k, draw)
    hamiltonian = patch(side).copy(order='F')
    hamiltonian.flat[::n+1] = field.ravel()
    windows = []
    for driver in ('evd', 'evr'):
        e, u = eigh(hamiltonian, driver=driver, check_finite=False)
        marks = u[n//2] * u[landing]
        window, _, _ = site_windows(e, marks, roundoff_prune=False)
        pair = np.argsort(abs(marks))[-2:]
        print(driver, 'sample 950 site plateau', window[NT+1],
              'leading pair gap', abs(e[pair[0]] - e[pair[1]]))
        windows.append(window)
    relative = np.max(abs(windows[0][:NT] - windows[1][:NT])) / windows[0][NT+1]
    print(f'Maximum relative window difference on sample 950: {relative:.3g}')
    assert relative < 1e-8


if __name__ == '__main__':
    main()
    check_resonant_field()
