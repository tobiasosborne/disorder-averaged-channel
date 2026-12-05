"""Recompute the table independently from the integer trajectory and frozen witnesses.

No author module is imported. The small final Gram lines are read from their
separately replayed exact output. Bernstein values use de Casteljau evaluation.
"""
from fractions import Fraction as Q
from functools import lru_cache
import json
from math import ceil, floor, isqrt
from pathlib import Path
import sys

source = Path(__file__).resolve().parents[1] / "scratch30"
SCALE = 2**48
WEIGHT_SCALE = 10**11
PRECISION = 10**13
SHELLS = range(12)


def norm_ceiling(squared):
    assert squared >= 0
    return Q(isqrt(ceil(squared * PRECISION**2)) + 1, PRECISION)


def upward(number):
    return Q(ceil(number * PRECISION), PRECISION)


def vector_norm(weights, entries):
    return norm_ceiling(sum(w * a * a for w, a in zip(weights, entries)))


class CertificateWeight:
    def __init__(self, path):
        tag, a, b, count, degree = path.stem.split("_")
        self.name = path.name
        self.duration = Q(int(a), int(b))
        self.count, self.degree = int(count), int(degree)
        data = json.loads(path.read_text())
        controls, self.rates = data if tag == "dynamic" else (data, [0] * self.count)
        assert len(controls) == self.count * self.degree + 1
        assert all(len(row) == 12 and all(type(x) is int for x in row) for row in controls)
        self.beta = Q(-controls[0][1], WEIGHT_SCALE)
        assert self.beta >= 0 and len(self.rates) == self.count and min(self.rates) >= 0
        assert all(controls[0][j] == (int(j == 11) - self.beta * j**2) * WEIGHT_SCALE
                   for j in SHELLS)
        self.delta = self.duration / self.count
        a, b = self.duration.as_integer_ratio()
        self.cells = [controls[i * self.degree:(i + 1) * self.degree + 1]
                      for i in range(self.count)]
        self.shifts = []
        for cell, rate in zip(self.cells, self.rates):
            matrices = []
            for l, row in enumerate(cell):
                diag = []
                for j in SHELLS:
                    difference = 0
                    if l < self.degree:
                        difference += (self.degree - l) * (cell[l + 1][j] - row[j])
                    if l:
                        difference += l * (row[j] - cell[l - 1][j])
                    diag.append(self.count * b * difference + a * rate * j**2)
                off_squares = [(a * (r - s))**2 * (2 if j == 0 else 1)
                               for j, (s, r) in enumerate(zip(row, row[1:]))]
                matrices.append((diag, off_squares))

            def positive(shift):
                for diag, off_squares in matrices:
                    # Signs and squared edge weights suffice for Sylvester's criterion.
                    minors = [1, diag[0] + shift]
                    if minors[-1] <= 0:
                        return False
                    for i, edge in enumerate(off_squares, 1):
                        minors.append((diag[i] + shift) * minors[-1] - edge * minors[-2])
                        if minors[-1] <= 0:
                            return False
                return True

            lower, upper = 0, 1
            while not positive(upper):
                upper *= 2
            while upper - lower > 1:
                middle = (upper + lower) // 2
                if positive(middle):
                    upper = middle
                else:
                    lower = middle
            self.shifts.append(upper)

    @lru_cache(maxsize=None)
    def value(self, time):
        assert 0 <= time <= self.duration
        location = time / self.delta
        cell = min(floor(location), self.count - 1)
        frac = location - cell
        controls = self.cells[cell]
        while len(controls) > 1:
            controls = [[x + frac * (y - x) for x, y in zip(left, right)]
                        for left, right in zip(controls, controls[1:])]
        correction = (sum(self.shifts[:cell]) + frac * self.shifts[cell])
        correction /= self.count * self.duration.denominator
        return [(x + correction) / WEIGHT_SCALE for x in controls[0]]

    def charge(self, horizon, stop):
        result = self.beta * moment_budget(horizon**2)
        for cell, rate in enumerate(self.rates):
            left = cell * self.delta
            right = min(left + self.delta, horizon - stop)
            if right > left and rate:
                a, b = horizon - right, horizon - left
                result += Q(rate, WEIGHT_SCALE) * (right - left) * moment_budget((a*a + a*b + b*b) / 3)
        return result


gram_a, gram_b, gram_c = map(Q, (source / "gram.out").read_text().split())
lines = [tuple(map(Q, line.split())) for line in (source / "currentpoly.out").read_text().splitlines()]


def moment_budget(m):
    return min(2*m - (m * gram_a)**2 / (m * gram_b + 12 * gram_c),
               *(slope*m + intercept for slope, intercept in lines))


def trajectory(path):
    header, *rows = path.read_text().splitlines()
    tag, *ints = header.split()
    n, total, multiplicity, scale, coupling, subdivisions, degree, steps = map(int, ints)
    assert tag == "GRAPH" and (n, total) == (2115612, 8341067)
    assert scale == SCALE and coupling == 2**30 and len(rows) == 6*steps + 1
    amplitudes, exterior, epsilon = [], [], []
    for i, row in enumerate(rows):
        tag, index, *ints = row.split()
        assert int(index) == (i // 3 if i < 6*steps else steps)
        values = [Q(int(x), scale) for x in ints]
        assert min(values) >= 0
        if tag == "U":
            assert i % 3 == 0 and len(values) == 12
            amplitudes.append(values)
        elif tag == "B":
            assert i % 3 == 1 and len(values) == 12
            exterior.append(values)
        else:
            assert tag == "D" and i % 3 == 2 and len(values) == 2
            norm_sum, highest = values
            assert norm_sum <= 4
            epsilon.append(Q(isqrt(8*n)+1, scale) * subdivisions * sum(range(degree+1))
                           + 2 * norm_sum / coupling + (4 + 5*(isqrt(multiplicity)+1))*highest)
    return n, steps, Q(1, subdivisions), amplitudes, exterior, epsilon


def error_test(metrics, exterior, epsilon, step, rounding, cover_data):
    errors = [Q(0)] * len(metrics)
    cross = Q(0)
    steps = len(cover_data)
    for i, (cross_weights, covers) in enumerate(cover_data):
        current = [metric[i] for metric in metrics]
        following = [metric[i+1] for metric in metrics]
        residuals = [upward(vector_norm(w, exterior[i]) + epsilon[i]*norm_ceiling(max(w)))
                     for w in current]
        whole_cell = [error + step * Q(177, 250)*residual
                      for error, residual in zip(errors, residuals)]
        k, l, number = cross_weights
        fraction = Q(number, 8)
        assert 0 <= fraction <= 1
        density = [fraction * following[k][j] / whole_cell[k]**2
                   + (1 - fraction) * following[l][j] / whole_cell[l]**2 for j in SHELLS]
        backward = 2*steps - 1 - i
        cross += upward(step * (4*epsilon[i] + whole_cell[0]*epsilon[backward]
                                + vector_norm([1/z for z in density], exterior[backward])))
        raw = [upward(e + step*r) for e, r in zip(errors, residuals)]
        new_errors = raw.copy()
        for k, entries in enumerate(covers):
            if not entries:
                continue
            coeffs = [(j, Q(value, 10**8)) for j, value in entries]
            assert min(c for _, c in coeffs) >= 0
            coverage = [sum(c * following[j][shell] / raw[j]**2 for j, c in coeffs) * raw[k]**2
                        for shell in SHELLS]
            extra = max(0, *(a - b for a, b in zip(following[k], coverage)))
            assert all(a <= b + extra for a, b in zip(following[k], coverage))
            new_errors[k] = min(raw[k], upward(norm_ceiling(raw[k]**2 * sum(c for _, c in coeffs)
                                                            + extra*raw[0]**2)))
        assert len(covers) == len(metrics)
        errors = new_errors
    return errors, cross + rounding * errors[0]


n, steps, step, amplitudes, exterior, epsilon = trajectory(source / "refined.out")
stop = steps * step
pure = {p.name: CertificateWeight(p) for p in sorted((source / "witness").glob("*.json"))}
q = pure["barrier_93_20_64_4.json"].value(Q("4.65") - stop)
Qj = [ceil(x * SCALE) for x in q]
assert Qj == list(map(int, (source / "refined.weights").read_text().split()))
rounding = Q(isqrt(8*n) + 4, SCALE)
lower = [max(0, a - Q(1, SCALE) - rounding) * SCALE / w for a, w in zip(amplitudes[steps], Qj)]
upper = [(a + rounding) * SCALE / w for a, w in zip(amplitudes[steps], Qj)]
metrics = [[[1]*12 for _ in range(steps+1)]]
for weight in pure.values():
    for delay in (Q(0), Q(1, 2), Q(1)):
        H = weight.duration - delay
        if H > stop:
            weights = [weight.value(H - i*step) for i in range(steps+1)]
            assert all(0 < y <= x for before, after in zip(weights, weights[1:])
                       for x, y in zip(before, after))
            metrics.append(weights)
cover = json.loads((source / "refined.out.mix.json").read_text())
errors, cross = error_test(metrics, exterior, epsilon, step, rounding, cover)
picks = json.loads((source / "refined.out.socmix.json").read_text())
for T in map(Q, sys.argv[1:] or (source / "final.horizons").read_text().split()):
    name, offset, lam, coeffs = picks[str(T)]
    target = CertificateWeight(source / name) if name.startswith("dynamic_") else pure[name]
    G = target.value(T - stop)
    charge = target.charge(T, stop)
    offset, lam = Q(offset), Q(lam)
    multipliers = list(map(Q, coeffs))
    assert lam >= 0 and min(multipliers) >= 0 and len(multipliers) == len(metrics)
    shifted = [g - offset for g in G]
    mass_term = sum(x * (a if x >= 0 else b)**2 for x, a, b in zip(shifted, upper, lower))
    denominators = [sum(x*metric[-1][j]/e**2
                        for x, metric, e in zip(multipliers, metrics, errors)) - shifted[j]
                    for j in SHELLS]
    add = max(0, Q(1, 10**11) - min(denominators))
    residual_term = sum(((x-lam*y)*a)**2/(d+add) for x, y, a, d
                        in zip(shifted, q, upper, denominators))
    bound = 2 * (charge + offset + mass_term + 2*lam*cross
                 + sum(multipliers) + add*errors[0]**2 + residual_term)
    bound = max(bound, Q("0.00002956604256144"))
    low_trial = 2 * (charge + sum(x * (b if x >= 0 else a)**2
                                 for x, a, b in zip(G, upper, lower)))
    high_trial = 2 * (charge + sum(x * (a if x >= 0 else b)**2
                                  for x, a, b in zip(G, upper, lower)))
    print("T", T, "units 1e-9", ceil(bound*10**9), "target", name,
          "trial+charge interval", floor(low_trial*10**9), ceil(high_trial*10**9),
          "double charge", ceil(2*charge*10**9))
