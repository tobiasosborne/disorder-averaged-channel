"""Evaluate exact coefficients and write deterministic certificates and Padé estimates."""

import csv
import json
from functools import lru_cache
from math import factorial
from time import perf_counter

from flint import arb, ctx, fmpq, fmpq_mat, fmpq_poly

from coefficients import absolute_hop_coefficient


METHOD = "M04_time_series"
DISORDERS = (1, 2, 4, 8, 16)
BOXES = (0, 3, 10)
CORE_TIMES = ("0.25", "0.5", "1", "2", "4", "8", "16", "32", "64", "128", "256")
DECIMAL_PLACES = 65
TAIL_LAST = 52
ctx.prec = 768
ctx.threads = 1


def load(name):
    with open(f"{name}.json") as handle:
        records = json.load(handle)
    result = {}
    for row in records:
        for field in ("coefficients", "bond", "unsigned"):
            row[field] = tuple(map(fmpq, row.get(field, ())))
        result[row["R"], row["h"]] = row
    return result


def polynomial(coefficients, variable):
    total = arb(0)
    for coefficient in reversed(coefficients):
        total = total * variable + arb(coefficient)
    return total


def taylor_coefficients(rows, W, box, order):
    coefficients = [fmpq(0)] * (order // 2 + 1)
    for (r, hops), row in rows.items():
        if r == box and hops <= order:
            for k, coefficient in enumerate(row["coefficients"][:(order - hops) // 2 + 1]):
                coefficients[hops // 2 + k] += coefficient * fmpq(W, 2) ** (2 * k)
    return coefficients


def symmetric_tail(first, z):
    """Sum z^k/k! over k=first,first+2,... via a geometric majorant."""
    ratio = z ** 2 / ((first + 1) * (first + 2))
    if not ratio < 1:
        return None
    return z ** first / factorial(first) / (1 - ratio)


def liouville_error(order, scale):
    return scale ** (order + 2) / (2 * factorial(order + 2))


def lesser(*bounds):
    """Return the least certified upper endpoint among applicable bounds."""
    return min(bound.upper() for bound in bounds if bound is not None)


def hop_tail(box, order, t):
    norm_bound = liouville_error(order, 8 * t)
    generic_tail = symmetric_tail(TAIL_LAST + 2, 8 * t)
    if generic_tail is None:
        return norm_bound
    term_sum = sum(arb(absolute_hop_coefficient(hops, box)) * t ** hops
                   for hops in range(order + 2, TAIL_LAST + 1, 2))
    return lesser(norm_bound, term_sum + generic_tail)


def diagonal_error(hops, degree, W, t, box):
    first = degree + 2
    return (arb(absolute_hop_coefficient(hops, box)) * t ** hops * (W * t) ** first
            / (factorial(first) * (first + 1)))


def integrated_diagonal_error(row, degree, W, t):
    unsigned = row["unsigned"][degree // 2]
    return arb(unsigned) * t ** row["h"] * (W * t / 2) ** degree


def path_error(box, t, W, order, phase_bounds):
    first = 2 if box == 0 else 2 * box + 2
    tail = hop_tail(box, order, t)
    for hops in range(first, order + 1, 2):
        degree = order - hops + 2
        row = phase_bounds.get((box, hops))
        if row is not None and degree // 2 < len(row["unsigned"]):
            tail += integrated_diagonal_error(row, degree, W, t)
        else:
            tail += diagonal_error(hops, degree - 2, W, t, box)
    return tail


def taylor_error(coefficients, W, box, order, t, phase_bounds):
    range_width = 8 + W
    raw = lesser(liouville_error(order, range_width * t), path_error(box, t, W, order, phase_bounds))
    if box != 0:
        return raw, raw
    assert (-1) ** (order // 2 + 1) * coefficients[-1] >= 0
    moment_error = (arb(abs(coefficients[-1])) * range_width ** 2 * t ** (order + 2)
                    / ((order + 1) * (order + 2)))
    remainder = lesser(raw, moment_error)
    return (remainder, arb(0)) if order % 4 == 2 else (arb(0), remainder)


def hop_error(rows, W, box, order, t):
    first = 2 if box == 0 else 2 * box + 2
    error = hop_tail(box, order, t)
    for hops in range(first, order + 1, 2):
        row = rows[box, hops]
        error += integrated_diagonal_error(row, row["D"] + 2, W, t)
    return error


def hop_value(rows, W, box, order, t):
    first = 2 if box == 0 else 2 * box + 2
    z2 = (W * t / 2) ** 2
    return sum(t ** hops * polynomial(rows[box, hops]["coefficients"], z2)
               for hops in range(first, order + 1, 2))


def locality_error(box, t):
    return hop_tail(box, 2 * box, t)


@lru_cache(maxsize=None)
def chebyshev_polynomial(order):
    if order == 0:
        return fmpq_poly([1])
    if order == 1:
        return fmpq_poly([0, 1])
    return (fmpq_poly([0, 2]) * chebyshev_polynomial(order - 1)
            - chebyshev_polynomial(order - 2))


def chebyshev_moments(coefficients, W):
    """Return moments of T_2j((E-E')/(8+W)) against the positive return measure."""
    normalized = [fmpq(1)] + [coefficient * (-1) ** (j + 1) * factorial(2 * j) / ((8 + W) ** (2 * j))
                             for j, coefficient in enumerate(coefficients[1:], 1)]
    return [sum(chebyshev_polynomial(2 * j)[2 * k] * normalized[k] for k in range(j + 1))
            for j in range(len(normalized))]


def chebyshev_return(t, W, moments):
    z = (8 + W) * t
    return (1 - z.bessel_j(0) - 2 * sum((-1) ** j * z.bessel_j(2 * j) * arb(moment)
                                      for j, moment in enumerate(moments[1:], 1)))


def chebyshev_error(order, t, W):
    tail = symmetric_tail(order + 2, (8 + W) * t / 2)
    return None if tail is None else 2 * tail


def pade(coefficients, first, left, right):
    values = coefficients[first:]
    matrix = fmpq_mat([[values[k - j] if k >= j else fmpq(0) for j in range(1, right + 1)]
                       for k in range(left + 1, left + right + 1)])
    rhs = fmpq_mat([[-values[k]] for k in range(left + 1, left + right + 1)])
    solution = matrix.solve(rhs)
    denominator = [fmpq(1)] + [solution[j, 0] for j in range(right)]
    numerator = [sum(denominator[j] * values[k - j] for j in range(min(k, right) + 1))
                 for k in range(left + 1)]
    return numerator, denominator


def fixed_decimal(integer, places):
    sign = "-" if integer < 0 else ""
    digits = str(abs(integer)).zfill(places + 1)
    return sign + (digits[:-places] + "." + digits[-places:]).rstrip("0").rstrip(".")


def endpoints(center, down, up, local=None):
    if down is None or up is None:
        lo, hi = arb(0), arb(1)
    else:
        lo = max(arb(0), (center - down).lower())
        hi = min(arb(1), (center + up).upper())
    if local is not None:
        hi = min(hi, local.upper())
    assert lo <= hi
    return lo, hi


def outward(bound, upper):
    scaled = bound * 10 ** DECIMAL_PLACES
    integer = scaled.upper().ceil() if upper else scaled.lower().floor()
    return fixed_decimal(int(integer.unique_fmpz()), DECIMAL_PLACES)


def search_window(width, epsilon):
    """Bracket the first crossing of a monotone analytic width budget."""
    # Account for the decimal output rounding and the much smaller Arb roundoff
    # on the bounded t windows. Keep six decimal places in the reported bracket.
    tolerance = arb(fmpq(epsilon)) - arb("1e-55")
    denominator = 10 ** 6
    low, high = 0, denominator
    while True:
        bound = width(arb(fmpq(high, denominator)))
        if bound is None or not bound <= tolerance:
            break
        high *= 2
    while high - low > 1:
        mid = (low + high) // 2
        bound = width(arb(fmpq(mid, denominator)))
        if bound is not None and bound <= tolerance:
            low = mid
        else:
            high = mid
    return fixed_decimal(low, 6), fixed_decimal(high, 6)


def validate_clean(rows, hopping, phase_bounds):
    checks = []
    for box in BOXES:
        order = max(h + row["D"] for (r, h), row in rows.items() if r == box)
        degree = order // 2
        # J_j(2t)^2 = s^j [sum (-s)^k/(k!(j+k)!)]^2, s=t^2.
        marginal = fmpq_poly([])
        for j in range(min(box, degree) + 1):
            series = fmpq_poly([fmpq((-1) ** k, factorial(k) * factorial(j + k))
                                for k in range(degree - j + 1)])
            marginal += fmpq_poly([0] * j + [1 if j == 0 else 2]) * series ** 2
        exact = fmpq_poly([1]) - marginal ** 2
        coefficients = taylor_coefficients(rows, 0, box, order)
        assert all(coefficient == exact[k] for k, coefficient in enumerate(coefficients))
        hop_order = max(h for (r, h) in hopping if r == box)
        moments = chebyshev_moments(coefficients, 0) if box == 0 else None
        for time in ("0.25", "0.5", "0.75", "1", "1.25"):
            t = arb(time)
            exact_value = 1 - (sum((1 if j == 0 else 2) * (2 * t).bessel_j(j) ** 2
                                   for j in range(box + 1))) ** 2
            for label, estimate, error in (
                ("Taylor", polynomial(coefficients, t ** 2),
                 taylor_error(coefficients, 0, box, order, t, phase_bounds)),
                ("hopping", hop_value(hopping, 0, box, hop_order, t), (hop_tail(box, hop_order, t),) * 2),
            ):
                lo, hi = endpoints(estimate, *error)
                assert lo <= exact_value.lower() <= exact_value.upper() <= hi
                checks.append((label, box, time, outward(abs(estimate - exact_value).upper(), True)))
            if box == 0:
                estimate = chebyshev_return(t, 0, moments)
                error = chebyshev_error(order, t, 0)
                lo, hi = endpoints(estimate, error, error)
                assert lo <= exact_value.lower() <= exact_value.upper() <= hi
                checks.append(("moment-Chebyshev", box, time, outward(abs(estimate - exact_value).upper(), True)))
    c4 = taylor_coefficients(rows, 4, 0, 4)[2]
    assert c4 == -7 - fmpq(4 ** 2, 18)
    with open("validation.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("method", "R", "t", "abs_error_upper"))
        writer.writerows(checks)


def estimate_text(value):
    if not value.is_finite():
        return ""
    midpoint = value.mid()
    if abs(midpoint) <= 1:
        return outward(midpoint, True)
    return format(float(midpoint), ".17g")


def row_for(variant, W, box, time, estimate, wall, notes, interval=None):
    lo, hi = ("", "") if interval is None else (outward(interval[0], False), outward(interval[1], True))
    point = "" if estimate is None else estimate_text(estimate)
    return (METHOD, variant, "uniform", W, box, "A", time, point, lo, hi,
            "heuristic" if interval is None else "rigorous", f"{wall:.6g}", notes)


def run(taylor, hopping):
    phase_bounds = taylor | hopping
    validate_clean(taylor, hopping, phase_bounds)
    results = []
    windows = []
    for box in BOXES:
        first = box + 1
        maximum = max(h + row["D"] for (r, h), row in taylor.items() if r == box)
        hop_maximum = max(h for r, h in hopping if r == box)
        orders = range(2, maximum + 1, 2)
        hop_orders = range(2 * first, hop_maximum + 1, 2)
        for W in DISORDERS:
            taylor_by_order = {order: taylor_coefficients(taylor, W, box, order) for order in orders}
            coefficients = taylor_by_order[maximum]
            free_terms = maximum // 2 - first
            low, high = free_terms // 2, (free_terms + 1) // 2
            degrees = {(low, high), (high, low), (low, high - 1), (high - 1, low)}
            rational = {key: pade(coefficients, first, *key) for key in sorted(degrees)}
            moments = chebyshev_moments(coefficients, W) if box == 0 else None
            variants = []
            for order, series in taylor_by_order.items():
                def width(t, n=order, c=series):
                    return sum(taylor_error(c, W, box, n, t, phase_bounds))
                variants.append((f"taylor_N{order}", width,
                                 lambda t, c=series: polynomial(c, t ** 2)))
            for order in hop_orders:
                variants.append((f"hopping_H{order}",
                                 lambda t, h=order: 2 * hop_error(hopping, W, box, h, t),
                                 lambda t, h=order: hop_value(hopping, W, box, h, t)))
            if box == 0:
                def cheb_width(t):
                    error = chebyshev_error(maximum, t, W)
                    return None if error is None else 2 * error
                variants.append((f"moment_chebyshev_N{maximum}", cheb_width,
                                 lambda t: chebyshev_return(t, W, moments)))
            else:
                variants.append(("locality_only", lambda t: locality_error(box, t), lambda t: arb(0)))
            for variant, width, center in variants:
                for epsilon in ("1/1000", "1/1000000"):
                    lower, upper = search_window(width, epsilon)
                    t = arb(lower)
                    numeric_width = width(t) + 2 * center(t).rad() + 2 * arb(10) ** -DECIMAL_PLACES
                    assert numeric_width <= arb(fmpq(epsilon))
                    windows.append((variant, W, box, epsilon, lower, upper,
                                    outward(numeric_width.upper(), True)))
            for time in CORE_TIMES:
                t = arb(time)
                local = None
                if box:
                    start = perf_counter()
                    local = locality_error(box, t)
                    results.append(row_for("locality_only", W, box, time, None, perf_counter() - start,
                                           "outside projection of hop expansion starts at 2(R+1)",
                                           (arb(0), min(arb(1), local.upper()))))
                for order, series in taylor_by_order.items():
                    start = perf_counter()
                    value = polynomial(series, t ** 2)
                    interval = endpoints(value, *taylor_error(series, W, box, order, t, phase_bounds), local=local)
                    results.append(row_for(f"taylor_N{order}", W, box, time, value, perf_counter() - start,
                                           "raw Taylor point; exact rational coefficients; Arb + remainder", interval))
                for order in hop_orders:
                    start = perf_counter()
                    value = hop_value(hopping, W, box, order, t)
                    error = hop_error(hopping, W, box, order, t)
                    interval = endpoints(value, error, error, local=local)
                    degrees_used = "/".join(str(hopping[box, h]["D"]) for h in range(2 * first, order + 1, 2))
                    results.append(row_for(f"hopping_H{order}", W, box, time, value, perf_counter() - start,
                                           f"raw hopping point; diagonal degrees {degrees_used}; Arb + two tails", interval))
                if moments is not None:
                    start = perf_counter()
                    error = chebyshev_error(maximum, t, W)
                    value = chebyshev_return(t, W, moments)
                    interval = endpoints(value, error, error)
                    results.append(row_for(f"moment_chebyshev_N{maximum}", W, box, time, value,
                                           perf_counter() - start, "positive gap measure; Arb Bessel tail", interval))
                for (left, right), (numerator, denominator) in rational.items():
                    start = perf_counter()
                    s = t ** 2
                    value = (s ** first * polynomial(numerator, s)) / polynomial(denominator, s)
                    results.append(row_for(f"pade_{left}_{right}_of_t2_factored", W, box, time, value,
                                           perf_counter() - start, f"leading t^{2 * first} factored; raw rational value"))
    with open("results.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow("method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(","))
        writer.writerows(results)
    with open("windows.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("variant", "W", "R", "width_target", "t_star_lower", "t_star_upper",
                         "width_upper_at_t_star_lower"))
        writer.writerows(windows)


def strong_disorder(hopping):
    records = []
    for time in ("0.25", "0.5", "1", "2"):
        t = arb(time)
        for W in (0, 1, 2, 4, 8, 16, 32, 64, 128):
            if not W * t <= arb("32.00000000001"):
                continue
            for hops in range(2, 9, 2):
                row = hopping[0, hops]
                x = (W * t / 2) ** 2
                value = t ** hops * polynomial(row["coefficients"], x)
                bond_value = t ** hops * polynomial(row["bond"], x)
                error = integrated_diagonal_error(row, row["D"] + 2, W, t)
                records.append((W, time, hops, estimate_text(value), estimate_text(bond_value),
                                outward(error.upper(), True), estimate_text(W * value), estimate_text(W * bond_value)))
    with open("strong_disorder.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("W", "t", "hop_order", "term", "single_bond_term", "abs_tail_bound_for_either",
                         "W_times_term", "W_times_single_bond_term"))
        writer.writerows(records)


if __name__ == "__main__":
    all_hops = load("hopping_low")
    for box in BOXES:
        all_hops.update(load(f"hopping_high_R{box}"))
    run(load("taylor"), all_hops)
    strong_disorder(all_hops)
