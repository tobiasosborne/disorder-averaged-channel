"""One-core checks for REPORT37. The angular calculation is uncertified."""
from fractions import Fraction
from math import exp, log, log10, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_hermitenorm


H = 1000 / 2309
SCALE = (1.308636 + 1.308644) / 2


def range_cdf(argument):
    return 1 + 2 * sum(
        (1 - 4 * (j * argument) ** 2) * exp(-2 * (j * argument) ** 2)
        for j in range(1, 24)
    )


def compare_profiles():
    tables = Path(__file__).resolve().parents[1] / "scratch32" / "tables.txt"
    benchmark = tables.read_text().split("strong:")[0]
    median = brentq(lambda value: range_cdf(value) - 0.5, 1, 1.5)
    print("Archived benchmark rows and inverse shifts (floating point)")
    for line in benchmark.splitlines():
        if not line.startswith("|"):
            continue
        columns = [column.strip() for column in line.split("|")[1:-1]]
        if columns[0] not in {"48", "192", "1000"} or len(columns) != 9:
            continue
        distance, argument, _, fraction = map(float, columns[:4])
        if argument not in {0.8, 1.22349}:
            continue
        if argument == 1.22349:
            argument = median
        displacement = SCALE * sqrt(distance) * (
            brentq(lambda value: range_cdf(value) - fraction, 0.4, 3) - argument
        )
        log_time_fit = 3.40440956
        model = range_cdf(argument + log_time_fit / (SCALE * sqrt(distance)))
        print(
            f"{int(distance):4d}  {argument:.8f}  {fraction:.8f}  "
            f"{displacement:.6f}  {model:.8f}"
        )


def onset_bound():
    density_max = 1 / sqrt(2 * pi)
    gamma_floor = min(0.25, H * density_max * exp(-(1 + H) ** 2 / 2) / 2)
    small_parameter = min(0.25, gamma_floor**4 / (2**16 * (1 + H)))
    cutoff = 1 + 2 * H / small_parameter + 2 * sqrt(
        2 * log(128 * sqrt(2 * (1 + H) / small_parameter) / gamma_floor**2)
    )
    log_inverse_a = (
        20 - 6 * log10(H * density_max) + 3 * (cutoff + 200 * H) ** 2 / log(10)
    )
    print(f"Cutoff (floating point) {cutoff:.12g}")
    print(f"Original triple-log onset lower bound (floating point) {21 * log_inverse_a:.12g}")
    lower = log10(100 * (6 + 20 * log_inverse_a) - log10(log(10)))
    upper = log10(100 * (13 + 20 * log_inverse_a) - log10(log(10)) + 13)
    print(f"Revised triple-log onset bounds (floating point) {lower:.12g} {upper:.12g}")


def upper_intercept(angular_nodes, gaussian_nodes):
    coefficients, weights = roots_hermitenorm(gaussian_nodes)
    coefficients /= H
    weights /= sqrt(2 * pi)

    angles = np.arange(angular_nodes) * pi / angular_nodes
    first = np.sin(angles)[:, None]
    second = np.cos(angles)[:, None]
    out_first = first * coefficients - second
    out_second = first
    stretch = np.hypot(out_first, out_second)
    out_index = np.mod(
        np.arctan2(out_first, out_second) * angular_nodes / pi, angular_nodes
    )
    lower_index = np.floor(out_index).astype(np.int64)
    interpolation = out_index - lower_index
    upper_index = (lower_index + 1) % angular_nodes
    tilted_weights = weights / stretch

    g = np.ones(angular_nodes)
    for _ in range(256):
        updated = np.sum(
            tilted_weights
            * ((1 - interpolation) * g[lower_index] + interpolation * g[upper_index]),
            axis=1,
        )
        eigenvalue = np.mean(updated)
        updated /= eigenvalue
        if np.max(np.abs(updated - g)) < 1e-12:
            g = updated
            break
        g = updated
    else:
        raise RuntimeError("angular iteration did not converge")

    # Circular convolution defined by the singularity-subtracted integral (1).
    kernel_weights = np.zeros(angular_nodes)
    kernel_weights[1:] = (pi / angular_nodes) / np.sin(angles[1:])
    finite_part = np.fft.irfft(
        np.fft.rfft(kernel_weights) * np.fft.rfft(g), angular_nodes
    ) - g * np.sum(kernel_weights)
    swapped = g[(angular_nodes // 2 - np.arange(angular_nodes)) % angular_nodes]
    intercept = log(2) + 0.25 * np.dot(swapped, finite_part) / np.dot(g, swapped)
    return eigenvalue, intercept


def matrix_product(left, right):
    return tuple(
        tuple(sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def frame(x, y):
    radius_squared = x * x + y * y
    return ((x, -y / radius_squared), (y, x / radius_squared))


def inverse_unit_determinant(matrix):
    (a, b), (c, d) = matrix
    assert a * d - b * c == 1
    return ((d, -b), (-c, a))


def check_frames():
    coefficients = [Fraction(2, 3), Fraction(-5, 7), Fraction(7, 4)]
    x, y = Fraction(2, 5), Fraction(-3, 5)
    first_frame = frame(x, y)
    total = ((1, 0), (0, 1))
    shear_sum = 0

    for coefficient in coefficients:
        current_frame = frame(x, y)
        transfer = ((coefficient, -1), (1, 0))
        x, y = coefficient * x - y, x
        next_frame = frame(x, y)
        triangular = matrix_product(
            inverse_unit_determinant(next_frame),
            matrix_product(transfer, current_frame),
        )
        assert triangular[0][0] == triangular[1][1] == 1
        assert triangular[1][0] == 0
        shear_sum += triangular[0][1]
        total = matrix_product(transfer, total)

    assert matrix_product(
        inverse_unit_determinant(frame(x, y)), matrix_product(total, first_frame)
    ) == ((1, shear_sum), (0, 1))
    print("Exact rational determinant-one frame and additive shear check passed.")


if __name__ == "__main__":
    check_frames()
    onset_bound()
    compare_profiles()
    print("Upper boundary angular quadrature (floating point)")
    for angular_resolution, gaussian_resolution in ((4096, 384), (8192, 512), (8192, 1024)):
        base, intercept = upper_intercept(angular_resolution, gaussian_resolution)
        contribution = log(2) + 2 * intercept
        print(
            f"{angular_resolution:4d}  {gaussian_resolution:3d}  "
            f"base={base:.9f}  delta_plus={intercept:.9f}  partial_b={contribution:.9f}"
        )
