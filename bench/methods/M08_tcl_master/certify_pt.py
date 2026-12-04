"""Exact-integer PT2 escape Taylor coefficients and rational error bounds."""
from __future__ import annotations

import csv
from fractions import Fraction
from math import comb, factorial, inf, nextafter
from time import perf_counter

import numpy as np


METHOD = "M08_tcl_master"
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
DEGREE = 28


def hopping(psi):
    out = np.zeros_like(psi)
    out[1:, :] -= psi[:-1, :]
    out[:-1, :] -= psi[1:, :]
    out[:, 1:] -= psi[:, :-1]
    out[:, :-1] -= psi[:, 1:]
    return out


def coefficients(radii):
    """Integer coefficients using psi(t)=sum_k (-it)^k H^k psi(0)/k!."""
    half = DEGREE // 2
    side = 2 * half + 1
    coordinates = np.arange(-half, half+1)
    distance = abs(coordinates[:, None]) + abs(coordinates[None, :])
    max_coordinate = np.maximum(abs(coordinates[:, None]), abs(coordinates[None, :]))
    masks = [max_coordinate > radius for radius in radii]
    shape = (DEGREE+1, side, side)
    # Object dtype stores arbitrary-precision Python integers. The walk
    # coefficients and dot products can exceed signed 64-bit range.
    free = np.zeros(shape, dtype=object)
    free[0, half, half] = 1
    for degree in range(1, DEGREE+1):
        free[degree] = hopping(free[degree-1])

    pairs = [[(degree, k, degree-k, (-1)**(degree//2+k) * comb(degree, k))
              for degree in range(0, DEGREE+1, 2) for k in range(radius+1, degree-radius)]
             for radius in radii]
    free_box = [free[:, mask] for mask in masks]
    clean = [[0] * (DEGREE+1) for _ in radii]
    born = [[0] * (DEGREE+1) for _ in radii]
    for i, a0 in enumerate(free_box):
        for degree, k, l, weight in pairs[i]:
            clean[i][degree] += weight * (a0[k] @ a0[l])

    first = np.zeros_like(free)
    second = np.zeros_like(free)
    for x, y in np.argwhere(distance <= (DEGREE-2)//2):
        first.fill(0)
        second.fill(0)
        for degree in range(distance[x, y]+1, DEGREE+1):
            first[degree] = hopping(first[degree-1])
            first[degree, x, y] += free[degree-1, x, y]
            second[degree] = hopping(second[degree-1])
            second[degree, x, y] += first[degree-1, x, y]
        for i, mask in enumerate(masks):
            a0, a1, a2 = free_box[i], first[:, mask], second[:, mask]
            for degree, k, l, weight in pairs[i]:
                response = a1[k] @ a1[l] + 2 * (a0[k] @ a2[l])
                born[i][degree] += weight * response
    return clean, born


def exp_tail(x, n):
    ratio = x / (n+1)
    if ratio >= 1:
        raise ValueError("Taylor tail estimate requires x < n+1.")
    return x**n / factorial(n) / (1-ratio)


def bounds(clean, born, t, W):
    variance = Fraction(W)**2/12
    value = sum((a+variance*b)*t**n/factorial(n)
                for n, (a, b) in enumerate(zip(clean, born)))
    x = 8*t
    z = W*t
    # The first omitted odd scalar coefficient vanishes
    # because H is real and the input and measured projector are diagonal.
    time_tail = (exp_tail(x, DEGREE+2) +
                 z**2/6 * exp_tail(x, DEGREE)) / 2
    # 1/3 from the covariance bound and 1/2 from trace-zero Hermiticity.
    disorder_tail = z**4 / 144 / (1-z**2/30)
    radius = time_tail + disorder_tail
    return value, radius


def float_lower(x):
    return max(0.0, nextafter(float(x), -inf))


def float_upper(x):
    return min(1.0, nextafter(float(x), inf))


def main():
    start = perf_counter()
    radii = [0, 3, 10]
    clean, born = coefficients(radii)
    # Nearest-neighbor escape gives 4t² - (7 + 2 sigma²/3)t⁴.
    assert clean[0][2] == 8 and clean[0][4] == -168 and born[0][4] == -16
    for r, a in zip(radii, clean):
        steps = r+1
        assert all(coefficient == 0 for coefficient in a[:2*steps])
        assert a[2*steps] == 4*comb(2*steps, steps)
    rows = []
    for W in (1, 2, 4, 8, 16):
        for r, a, b in zip(radii, clean, born):
            for t in (Fraction(1, 4), Fraction(1, 2), Fraction(1)):
                if W*t > 2:
                    continue
                value, radius = bounds(a, b, t, W)
                rows.append([METHOD, f"PT2_Taylor{DEGREE}", "uniform", W, r, "A", float(t), float(value),
                             float_lower(value-radius), float_upper(value+radius), "rigorous",
                             "", f"exact rational centre and radius, unclipped radius {float(radius):.9g}"])
    wall = (perf_counter() - start) / len(rows)
    with open("runs/certificates.csv", "w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(HEADER)
        for row in rows:
            row[11] = f"{wall:.6g}"
        writer.writerows(rows)
    print(f"{len(rows)} exact-arithmetic certificates in {wall*len(rows):.3f} s")


if __name__ == "__main__":
    main()
