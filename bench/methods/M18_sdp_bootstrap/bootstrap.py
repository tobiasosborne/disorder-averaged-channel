"""Two conic time relaxations of the augmented-space dynamics."""

from math import ceil, comb, factorial

import clarabel
import numpy as np
from flint import arb, arb_mat

from basis import as_ball, tail, upper
from cones import Cones


def degree_tail(disorder, h, panel, j, degree, degree_cap):
    """Mean of the degree-tail bound under the normalized Bernstein weight."""
    m = degree_cap + 1
    beta_moment = arb(1)
    averaged_power = arb(panel**m)
    for k in range(1, m + 1):
        beta_moment *= arb(j + k) / (degree + 1 + k)
        averaged_power += comb(m, k) * panel**(m - k) * beta_moment
    weight = arb(disorder) * h / (2 * arb(3).sqrt())
    return min(1., upper(weight**m * averaged_power / factorial(m)))


def occupation(beta, radius, residual, time, panels, degree, factors,
               forcing=None, degree_cap=None, disorder=None, depth=None):
    size = len(beta) + 1
    model = Cones()
    endpoint = model.variables((panels + 1) * size, radius).reshape(-1, size)
    initial = [1.] + [0.] * (size - 1)
    model.equal([{index: 1.} for index in endpoint[0]], initial)
    for node in endpoint[1:]:
        model.norm(node, radius)
    # Use an outward enclosure on h = time / panels, including in the ODE coefficients.
    h = as_ball(time) / panels
    h_midpoint = float(h.mid())
    for panel in range(panels):
        moments = model.variables((degree + 1) * size, radius).reshape(-1, size)
        sources = None
        if forcing is not None:
            sources = model.variables((degree + 1) * (size - 1), 1.).reshape(degree + 1, -1)
        for j, moment in enumerate(moments):
            model.norm(moment, radius)
            if sources is not None:
                # In the actual state the retained and omitted-degree coordinates
                # are orthogonal. Their maps, after the scale change, are contractions.
                shrink = float((1 / as_ball(radius)).lower())
                while not as_ball(shrink) * as_ball(radius) <= 1:
                    shrink = np.nextafter(shrink, 0)
                terms = [(i + 1, index, -shrink) for i, index in enumerate(moment)]
                terms += [(size + i + 1, index, -1.) for i, index in enumerate(sources[j])]
                model.add(clarabel.SecondOrderConeT, [1.] + [0.] * len(terms), terms)
                cap = degree_tail(disorder, h, panel, j, degree, degree_cap)
                if depth < size - 1:
                    z_max = as_ball(4 + disorder / 2) * h * (panel + 1)
                    if z_max < 2 * (depth + 2):
                        cap = min(1., upper(as_ball(cap) + tail(z_max, depth)))
                    else:
                        cap = 1.
                if cap < 1:
                    model.norm(sources[j], cap)
        rows = []
        errors = []
        for j in range(degree + 1):
            for i in range(size - 1):
                row = {moments[j, i]: float(2 * j - degree)}
                if j == degree:
                    row[endpoint[panel + 1, i]] = degree + 1.
                if j == 0:
                    row[endpoint[panel, i]] = -(degree + 1.)
                if j:
                    row[moments[j - 1, i]] = float(degree - j + 1)
                if j < degree:
                    row[moments[j + 1, i]] = -float(j + 1)
                error = h * as_ball(residual)
                row[moments[j, i + 1]] = h_midpoint * beta[i]
                error += abs(as_ball(row[moments[j, i + 1]]) - h * as_ball(beta[i])) * as_ball(radius)
                if i:
                    row[moments[j, i - 1]] = -h_midpoint * beta[i - 1]
                    error += abs(as_ball(row[moments[j, i - 1]]) + h * as_ball(beta[i - 1])) * as_ball(radius)
                if sources is not None:
                    for col, value in zip(sources[j], forcing[i], strict=True):
                        row[col] = h_midpoint * value
                        error += abs(as_ball(row[col]) - h * as_ball(value))
                rows.append(row)
                errors.append(upper(error))
        model.box(rows, [0.] * len(rows), errors)
    p = model.measurement(endpoint[-1], factors)
    return model, p


def pade_coefficient(m, k):
    return arb(factorial(2 * m - k) * factorial(m)) / (
        factorial(2 * m) * factorial(m - k) * factorial(k))


def pade_tests(beta, radius, residual, time, panels, degree, a):
    size = len(beta) + 1
    h = as_ball(time) / panels
    coefficients = [as_ball(value) for value in beta]
    k_matrix = arb_mat(size, size)
    for i, value in enumerate(coefficients):
        k_matrix[i, i + 1] = -value
        k_matrix[i + 1, i] = value
    powers = [arb_mat(np.eye(size, dtype=int).tolist())]
    for _ in range(degree):
        powers.append(powers[-1] * k_matrix)
    # ||K|| <= 2 max(beta), and ||H|| <= a. The bound also works for a single row.
    derivative_scale = as_ball(max(a, 2 * max(beta)))
    tests = []
    for i in range(size - 1):
        order = min(degree, size - 1 - i)
        # Scalar Padé remainder via the beta integral and unitarity, projected on q_i.
        error = as_ball(radius) * (h * as_ball(a))**(2 * order + 1) * factorial(order)**2 / (
            factorial(2 * order) * factorial(2 * order + 1))
        plus = [arb(int(i == col)) for col in range(size)]
        minus = plus[:]
        for k in range(1, order + 1):
            weight = h**k * pade_coefficient(order, k)
            # k recurrences feed at most sqrt(n) times the one-test residual.
            error += 2 * weight * k * derivative_scale**(k - 1) * arb(size).sqrt() * as_ball(residual)
            for col in range(max(0, i - k), min(size, i + k + 1)):
                term = weight * powers[k][i, col]
                plus[col] += term
                minus[col] += (-1)**k * term
        left = [float(value.mid()) for value in plus]
        right = [float(value.mid()) for value in minus]
        for exact, rounded in zip(plus + minus, left + right, strict=True):
            error += abs(exact - as_ball(rounded)) * as_ball(radius)
        tests.append((left, right, upper(error)))
    return tests


def stepping(beta, radius, residual, time, panels, degree, factors, a):
    size = len(beta) + 1
    model = Cones()
    endpoint = model.variables((panels + 1) * size, radius).reshape(-1, size)
    model.equal([{index: 1.} for index in endpoint[0]], [1.] + [0.] * (size - 1))
    for node in endpoint[1:]:
        model.norm(node, radius)
    tests = pade_tests(beta, radius, residual, time, panels, degree, a)
    for panel in range(panels):
        rows = []
        errors = []
        for left, right, error in tests:
            row = {index: -value for index, value in zip(endpoint[panel], left, strict=True)}
            row.update(dict(zip(endpoint[panel + 1], right, strict=True)))
            rows.append(row)
            errors.append(error)
        model.box(rows, [0.] * len(rows), errors)
        # At every step the exact difference in full-space states is bounded by h||H e_0||.
        h = as_ball(time) / panels
        cap = upper(h * (4 + as_ball(2 * (a - 4))**2 / 12).sqrt() * as_ball(radius))
        if cap < 2 * radius:
            terms = []
            for i, (left, right) in enumerate(zip(endpoint[panel], endpoint[panel + 1], strict=True)):
                terms.extend([(i + 1, left, 1.), (i + 1, right, -1.)])
            model.add(clarabel.SecondOrderConeT, [cap] + [0.] * size, terms)
    p = model.measurement(endpoint[-1], factors)
    return model, p


def time_settings(method, time, a, refine=False):
    if method == "occupation":
        if refine:
            return min(20, max(1, ceil(a * time / 3))), 8
        return min(16, max(1, ceil(a * time / 5))), 5
    if refine:
        return min(40, max(1, ceil(a * time / 1.5))), 6
    return min(32, max(1, ceil(a * time / 2))), 5
