"""Exact independent checks of selected T6b calculations."""

import json
import re
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path


THEORY = Path(__file__).resolve().parents[1]
NODES = THEORY.parents[1] / "nodes"


def exp_bounds(x, degree=90):
    """Enclose exp(x) for 0 <= x < degree + 2 by a geometric tail."""
    assert 0 <= x < degree + 2
    terms = [x**j / factorial(j) for j in range(degree + 1)]
    lower = sum(terms)
    remainder = terms[-1] * x / (degree + 1)
    return lower, lower + remainder / (1 - x / (degree + 2))


def check_clock_envelopes():
    enclosure_tex = (NODES / "ft-enclosure.tex").read_text()
    finite_time_tex = (NODES / "z-finite-time.tex").read_text()
    rows = [(Q(1), Q("2.28e-15")), (Q(2), Q("6.92711118e-9")),
            (Q(3), Q("0.00002956604256144"))]
    for spelling in (r"2.28\cdot10^{-15}", r"6.92711118\cdot10^{-9}",
                     "$.00002956604256144$", "$.999944565749$"):
        assert spelling in finite_time_tex
    rows += [(Q(t), Q(p)) for t, p in re.findall(
        r"^\$([\d.]+)\$ & \$([\d.]+)\$(?:\\\\)?$", enclosure_tex, re.M
    )]
    assert len(rows) == 17
    assert all(t < t_next and p < p_next
               for (t, p), (t_next, p_next) in zip(rows, rows[1:]))

    def clock_bounds(rate, points, ceiling):
        lower = upper = points[0][1]
        for (t, p), p_next in zip(points, [p for _, p in points[1:]] + [ceiling]):
            exp_lower, exp_upper = exp_bounds(rate * t, 80)
            assert p_next > p
            lower += (p_next - p) / exp_upper
            upper += (p_next - p) / exp_lower
        return lower, upper

    cuts = [(Q(1), "0.002323478"), (Q("0.1"), "0.515253234"),
            (Q("0.01"), "0.935186860"), (Q("0.001"), "0.993265433"),
            (Q(2), "0.000017371"), (Q("0.2"), "0.269269831"),
            (Q("0.02"), "0.874750270"), (Q("0.002"), "0.986632353")]
    for rate, endpoint in cuts:
        lower, upper = clock_bounds(rate, rows, Q("0.999944565749"))
        assert Q(endpoint) - Q(1, 10**9) < lower <= upper < Q(endpoint)
    _, cheap_upper = clock_bounds(Q(1), rows[3:4], Q(1))
    assert cheap_upper < Q("0.018")
    _, true_upper = clock_bounds(Q(1), rows, Q(1))
    assert true_upper < Q("0.00232348403167")
    assert Q("0.00283788560720") - Q("0.00232348403167") == Q("0.00051440157553")
    print("TN3/SP4: exact clock endpoints, cheap bound and clean excess subtraction passed")


def check_constants():
    assert 2 * (Q(32, 15) + 2) / 16 == Q(31, 60)
    assert exp_bounds(Q(1))[1] < 3
    assert 32 / exp_bounds(Q(20))[0] < Q("0.000257")**2
    assert 7 / (6 * factorial(6) * exp_bounds(Q(1))[0]) < Q(1, 1000)
    for m in range(65):
        beta = Q(factorial(m)**2, factorial(2*m + 1))
        mean = Q(factorial(m + 1)*factorial(m), factorial(2*m + 2)) / beta
        second = Q(factorial(m + 2)*factorial(m), factorial(2*m + 3)) / beta
        assert mean == Q(1, 2) and second - mean**2 == Q(1, 4*(2*m + 3))
        multiplier = sum(Q(comb(m, j), m+j+1) for j in range(m+1)) / beta
        lower = 2**m * comb(2*m, m)
        assert Q(8**m, 2*m+1) <= lower <= multiplier <= lower*Q(2*m+1, m+1)
    assert 4 / Q("2.75")**2 < 1
    assert Q("29.092")**4 < 25200 * Q("2.309")**4 < Q("29.093")**4
    print("TN1/TN3/SP4: rational coefficient, factorial, beta and threshold checks passed")


def check_bessel_coefficients():
    # Compare sufficient low orders of the axial retention, by squaring the
    # amplitudes and by extracting Fourier coefficients of the characteristic function.
    for k in range(26):
        from_amplitudes = Q(0)
        for j in range(min(10, k) + 1):
            for h in range(k-j+1):
                other = k-j-h
                denom = factorial(h)*factorial(h+j)*factorial(other)*factorial(other+j)
                from_amplitudes += Q((1 if j == 0 else 2)*(-1)**(k-j), denom)
        from_characteristic = Q(
            sum((-1)**((k+j) % 2)*comb(2*k, k+j)
                for j in range(-min(10, k), min(10, k)+1)), factorial(k)**2
        )
        assert from_amplitudes == from_characteristic
    print("SP4: axial Bessel and characteristic-function coefficients agree through order 50")


def gaussian_integer_product(left, right):
    a, b = left
    c, d = right
    return a*c - b*d, a*d + b*c


def check_witness_sign():
    source = THEORY / "review45_scratch" / "root_witness.json"
    witnesses = json.loads(source.read_text())
    heights = {"0": Q(0), "-100": Q(1, 2), "-10": Q(1, 20), "-1": Q(1, 200)}
    assert witnesses.keys() == heights.keys()
    side, scale = 43, 10**10
    center = side**2 // 2

    def residuals(coordinates, energy):
        for i, current in enumerate(coordinates):
            row, col = divmod(i, side)
            adjacent = [
                (r, c) for r, c in ((row-1, col), (row+1, col), (row, col-1), (row, col+1))
                if 0 <= r < side and 0 <= c < side
            ]
            hopping = [sum(coordinates[r*side+c][axis] for r, c in adjacent)
                       for axis in (0, 1)]
            cube = gaussian_integer_product(gaussian_integer_product(current, current), current)
            energy_product = gaussian_integer_product(energy, current)
            yield tuple(scale*(value-scale*hop)-power
                        for value, hop, power in zip(energy_product, hopping, cube))

    for label, gamma in heights.items():
        coordinates = witnesses[label]
        assert len(coordinates) == side**2
        assert int(label) == -200*gamma
        imaginary = int(scale*gamma)
        correct_residuals = list(residuals(coordinates, (8*scale, -imaginary)))
        assert 10**7 * max(abs(a)+abs(b) for a, b in correct_residuals) < scale**3
        if gamma:
            wrong_center = list(residuals(coordinates, (8*scale, imaginary)))[center]
            assert 10**14 * sum(x*x for x in wrong_center) > scale**6
    print("SP5: all four witnesses pass at 8-i*gamma; reversed sign fails at all positive heights")


if __name__ == "__main__":
    check_clock_envelopes()
    check_constants()
    check_bessel_coefficients()
    check_witness_sign()
