"""Independent checks of the exact one-site SUSY integral and of the 0D model."""

import csv
from time import perf_counter

import numpy as np
from scipy.integrate import quad
from scipy.special import j0, jv


def one_site_susy(W, E, omega, eta):
    """Boson radials r,a, with Berezin coefficients transferred by parts."""
    def integrand(u):
        return np.exp((-eta + 0.5j * omega) * u) * np.cos(E * u) * np.sinc(W * u / (2 * np.pi))

    return 2 * quad(integrand, 0, np.inf, epsabs=2e-12, epsrel=2e-12,
                    limit=1000, complex_func=True)[0] / (2 * eta - 1j * omega)


def direct_average(W, E, omega, eta):
    z_r = E + omega / 2 + 1j * eta
    z_a = E - omega / 2 - 1j * eta
    return quad(lambda v: 1 / ((z_r - v) * (z_a - v)), -W / 2, W / 2,
                epsabs=2e-12, epsrel=2e-12, complex_func=True)[0] / W


def rmt_return():
    """Compute the GOE form factor and average the eigenvectors in two ways."""
    rng = np.random.default_rng(59177)
    n, count = 32, 2000
    times = np.array([0, 1, 4, 8, 16, 32, 64, 128], dtype=float)
    direct = np.empty((count, times.size))
    haar_average = np.empty_like(direct)
    for i in range(count):
        matrix = rng.standard_normal((n, n))
        eigenvalues, vectors = np.linalg.eigh((matrix + matrix.T) / np.sqrt(2 * n))
        phases = np.exp(-1j * times[:, None] * eigenvalues)
        direct[i] = abs(phases @ vectors[0]**2)**2
        form_factor = abs(phases.sum(axis=1))**2
        haar_average[i] = (form_factor + 2 * n) / (n * (n + 2))
    difference = direct - haar_average
    nonzero = difference[:, 1:]
    assert np.all(abs(nonzero.mean(axis=0)) < 5 * nonzero.std(axis=0, ddof=1) / np.sqrt(count))
    with open('goe_check.csv', 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('t', 'N', 'samples', 'P_return_Haar_formula', 'stderr_Haar_formula',
                         'P_return_direct', 'stderr_direct', 'stderr_difference'))
        writer.writerows(zip(times, [n] * len(times), [count] * len(times), haar_average.mean(axis=0),
                             haar_average.std(axis=0, ddof=1) / np.sqrt(count), direct.mean(axis=0),
                             direct.std(axis=0, ddof=1) / np.sqrt(count),
                             difference.std(axis=0, ddof=1) / np.sqrt(count)))
        writer.writerow(('inf', n, 0, 3 / (n + 2), 0, '', '', ''))


def clean_check():
    # Import the shared reference without writing bytecode into its directory.
    import sys
    sys.path.insert(0, '../../common')
    from anderson import escape_samples

    times = np.array([0.25, 0.5, 1, 2, 4])
    errors = []
    for R in (0, 3, 10):
        p = escape_samples(0, R, 'A', times, 1)[0]
        if R == 0:
            pin = j0(2 * times)**4
        else:
            pin = np.sum(jv(np.arange(-R, R + 1)[:, None], 2 * times)**2, axis=0)**2
        errors.append(np.max(abs(p - (1 - pin))))
    return max(errors)


def main():
    start = perf_counter()
    with open('susy_check.csv', 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('W', 'E', 'omega', 'eta', 'susy_real', 'susy_imag', 'direct_real',
                         'direct_imag', 'absolute_difference'))
        for args in [(1, 0.17, 0, 0.2), (4, -0.75, 0.7, 0.15), (8, 1.1, 1.8, 0.1),
                     (16, 3.2, -2.2, 0.35), (2, 1.5, 0.25, 0.08)]:
            susy = one_site_susy(*args)
            direct = direct_average(*args)
            difference = abs(susy - direct)
            writer.writerow((*args, susy.real, susy.imag, direct.real, direct.imag, difference))
            assert difference < 2e-10
    rmt_return()
    error = clean_check()
    print(f'W=0 shared Chebyshev vs Bessel max abs error = {error:.6g}')
    assert error < 1e-10
    print(f'Checks completed in {perf_counter() - start:.3f}s')


if __name__ == '__main__':
    main()
