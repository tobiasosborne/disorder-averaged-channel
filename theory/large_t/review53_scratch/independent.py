"""Exact anchored Hermite moment check and optional independent torus sampling."""
import argparse
import csv
from collections import defaultdict
from fractions import Fraction
from math import factorial, prod
from pathlib import Path


def moment_check():
    # A polynomial is keyed by ((x,y,degree), ...). Coefficients are Gaussian
    # integers for successive powers of 1000 H_k at k=(pi/2,0).
    vectors = [{(): (1, 0)}]
    for _ in range(8):
        result = defaultdict(lambda: [0, 0])

        def add(key, a, b):
            result[key][0] += a
            result[key][1] += b

        for key, (a, b) in vectors[-1].items():
            degrees = {(x, y): d for x, y, d in key}
            old = degrees.get((0, 0), 0)
            for degree, factor in ((old + 1, 2309), (old - 1, 2309 * old)):
                if factor == 0:
                    continue
                new = degrees.copy()
                new[(0, 0)] = degree
                index = tuple(sorted((x, y, d) for (x, y), d in new.items() if d))
                add(index, factor * a, factor * b)
            for dx, dy, re, im in ((1, 0, 0, -1000), (-1, 0, 0, 1000),
                                   (0, 1, -1000, 0), (0, -1, -1000, 0)):
                index = tuple((x + dx, y + dy, d) for x, y, d in key)
                add(index, re * a - im * b, re * b + im * a)
        vectors.append({key: value for key, value in result.items() if any(value)})

    def moment(n):
        low, high = vectors[n // 2], vectors[(n + 1) // 2]
        re = im = 0
        for key, (a, b) in low.items():
            c, d = high.get(key, (0, 0))
            norm2 = prod(factorial(degree) for _, _, degree in key)
            re += norm2 * (a * c + b * d)
            im += norm2 * (a * d - b * c)
        assert im == 0
        return Fraction(re, 1000**n)

    z = Fraction(1, 4)
    degree = 16
    re = im = Fraction(0)
    for n in range(degree):
        term = (-1)**(n // 2) * moment(n) * z**n / factorial(n)
        if n % 2:
            im -= term
        else:
            re += term
    error = z**degree * moment(degree) / factorial(degree)
    assert error < Fraction(3753, 10**14)
    with (Path(__file__).parent / "replay" / "grid.csv").open() as grid:
        row = next(r for r in csv.DictReader(grid) if r["z"] == str(z)
                   and r["k1_in_pi_over_8"] == "4" and r["k2_in_pi_over_8"] == "0")
    scale = 10**8
    rr, ri, rad = (Fraction(int(row[name]), scale)
                   for name in ("Re_center", "Im_center", "disk_radius"))
    assert abs(re - rr) + abs(im - ri) + error < rad
    print("basis sizes", [len(v) for v in vectors])
    print("z=1/4, k=(pi/2,0): exact centre and upper radius")
    print(re, im, error)
    print("displayed in decimal", f"{float(re):.13f} {float(im):+.13f}i",
          f"{float(error):.4g}")
    print("entire independent disc inside reported disc", rr, ri, rad)


def sample_check():
    import numpy as np
    from scipy.sparse import diags, eye, kron
    from scipy.sparse.linalg import expm_multiply
    side, count, seed = 64, 384, 531017
    rng = np.random.default_rng(seed)
    line = diags([np.ones(side - 1), np.ones(side - 1), [1], [1]],
                 [1, -1, side - 1, 1 - side], format="csr")
    hop = -(kron(line, eye(side)) + kron(eye(side), line)).tocsr()
    x = np.indices((side, side))[0]
    incoming = (1j**(x % 4)).ravel() / side
    amplitudes = np.empty(count, dtype=complex)
    max_norm_error = 0.0
    for i in range(count):
        v = 2.309 * rng.standard_normal(side**2)
        out = expm_multiply(-1j*(hop+diags(v)), incoming, traceA=-1j*v.sum())
        max_norm_error = max(max_norm_error, abs(np.vdot(out, out).real - 1))
        amplitudes[i] = np.vdot(incoming, out)
    assert max_norm_error < 1e-10
    mean = amplitudes.mean()
    se = np.stack((amplitudes.real, amplitudes.imag)).std(axis=1, ddof=1)/np.sqrt(count)
    print("SAMPLED float64, z=1, k=(pi/2,0), torus side, samples and seed",
          side, count, seed)
    print("mean, SE(Re), SE(Im), max norm drift", mean, *se, max_norm_error)
    print("SE offsets from the archived centre",
          *((np.array([mean.real, mean.imag])-[-.20539886,.12153697])/se))
    np.savetxt(Path(__file__).parent / "independent_samples.csv",
               np.column_stack((amplitudes.real, amplitudes.imag)), delimiter=",",
               header="real,imag", comments="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()
    moment_check()
    if args.sample:
        sample_check()
