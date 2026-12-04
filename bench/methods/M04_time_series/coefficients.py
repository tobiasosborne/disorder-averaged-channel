"""Exact rational coefficients of t^h times powers of (Wt/2)^2."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import comb, factorial, lcm
from time import perf_counter

from flint import fmpq, fmpz_poly


@lru_cache(maxsize=None)
def free_walk(steps):
    if steps == 0:
        return {(0, 0): 1}
    counts = defaultdict(int)
    for (x, y), count in free_walk(steps - 1).items():
        for endpoint in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            counts[endpoint] += count
    return dict(counts)


def selected(box, x, y):
    return x == y == 0 if box == 0 else max(abs(x), abs(y)) > box


@lru_cache(maxsize=None)
def split_walks(left, right, box):
    right_walks = free_walk(right)
    return sum(count * right_walks.get((x, y), 0)
               for (x, y), count in free_walk(left).items() if selected(box, x, y))


@lru_cache(maxsize=None)
def absolute_hop_coefficient(hops, box):
    """Sum of positive path weights, with all phase factors bounded by one."""
    numerator = sum(comb(hops, left) * split_walks(left, hops - left, box)
                    for left in range(hops + 1))
    return fmpq(numerator, factorial(hops))


def clean_coefficient(hops, box):
    numerator = sum((-1) ** (hops // 2 + left + (box == 0))
                    * comb(hops, left) * split_walks(left, hops - left, box)
                    for left in range(hops + 1))
    return fmpq(numerator, factorial(hops))


@lru_cache(maxsize=None)
def bridge(first, last):
    last_walks = free_walk(last)
    return [(x, y, count * last_walks[x, y])
            for (x, y), count in free_walk(first).items() if (x, y) in last_walks]


def two_stay_coefficient(hops, box):
    """Contract the closed subwalk between the two diagonal insertions."""
    total = 0
    q = hops + 2
    for j in range(hops // 2 + 1):
        n = hops - j
        if not split_walks(j, n, box):
            continue
        left_pair = sum((j - length + 1) * free_walk(length)[0, 0]
                        * split_walks(j - length, n, box) for length in range(0, j + 1, 2))
        right_pair = sum((n - length + 1) * free_walk(length)[0, 0]
                         * split_walks(j, n - length, box) for length in range(0, n + 1, 2))
        cross = 0
        for u, v in product(range(j + 1), range(n + 1)):
            for x, y, count in bridge(u, n - v):
                for dx, dy, loop_count in bridge(j - u, v):
                    if selected(box, x + dx, y + dy):
                        cross += count * loop_count
        contribution = (comb(q, j + 2) * left_pair + comb(q, j) * right_pair
                        - comb(q, j + 1) * cross)
        total += ((1 if j == n else 2) * (-1) ** (hops // 2 + j + 1 + (box == 0))
                  * contribution)
    return fmpq(total, 3 * factorial(q))


def read_signatures():
    signatures = defaultdict(list)
    split_counts = Counter()
    with open("walks.csv", newline="") as handle:
        for row in csv.reader(handle):
            hops, box, left, count, *visits = map(int, row)
            signature = tuple(zip(visits[::2], visits[1::2]))
            assert sum(a for a, _ in signature) == left + 1
            assert sum(b for _, b in signature) == hops - left + 1
            signatures[hops, box].append((left, count, signature))
            split_counts[hops, box, left] += count
    for hops, box in signatures:
        for left in range(hops // 2 + 1):
            symmetry = 1 if 2 * left == hops else 2
            assert split_counts[hops, box, left] == symmetry * split_walks(left, hops - left, box)
    return signatures


def gap_choices(segments, degree):
    if segments == 0:
        return int(degree == 0)
    return comb(degree + segments - 1, segments - 1)


def integrated_coefficients(rows, hops, box, degree, separate_bond=False):
    """FLINT bivariate arithmetic via a univariate embedding, entirely in Z.

    Each local mean contributes a divisor (a+b+1). Clear them with a common
    denominator before multiplying, then undo the scaling exactly once.
    """
    scale = lcm(*range(1, degree + 2, 2))
    stride = 2 * degree + 1
    max_sites = max(len(signature) for _, _, signature in rows)
    divisors = [scale ** power for power in range(max_sites + 1)]
    # Encode (total degree/2, left degree). Truncation now removes all terms
    # above the total degree cap in one FLINT operation.
    locations = [(q // 2 * stride + a, a, q) for q in range(0, degree + 1, 2)
                 for a in range(q + 1)]
    length = degree // 2 * stride + degree + 1

    @lru_cache(maxsize=None)
    def local(c, d):
        coefficients = [0] * length
        for index, a, q in locations:
            coefficients[index] = gap_choices(c, a) * gap_choices(d, q - a) * (scale // (q + 1))
        return fmpz_poly(coefficients)

    @lru_cache(maxsize=48 if degree > 48 else 256)
    def multiply(signature):
        if len(signature) == 1:
            return local(*signature[0])
        return (multiply(signature[:-1]) * local(*signature[-1])).truncate(length)

    whole_by_j = defaultdict(fmpz_poly)
    bond_by_j = defaultdict(fmpz_poly)
    for j, count, signature in sorted(rows, key=lambda row: row[2]):
        weighted = multiply(signature) * (count * divisors[max_sites - len(signature)])
        whole_by_j[j] += weighted
        if separate_bond and len(signature) == 2:
            bond_by_j[j] += weighted

    def regroup(polynomials, phase_signed):
        numerator = [0] * (degree // 2 + 1)
        for j, polynomial in polynomials.items():
            for index, a, q in locations:
                phase = (hops // 2 + j + q // 2 + (box == 0)) if phase_signed else 0
                weight = (-1) ** (phase + a) * comb(hops + q, j + a)
                numerator[q // 2] += polynomial[index] * weight
        return numerator

    denominator = [divisors[max_sites] * factorial(hops + q) for q in range(0, degree + 1, 2)]
    multiply.cache_clear()
    local.cache_clear()
    return tuple([fmpq(num, den) for num, den in zip(regroup(polynomials, phase_signed), denominator)]
                 for polynomials, phase_signed in ((whole_by_j, True), (bond_by_j, True), (whole_by_j, False)))


def leading_hop_coefficients(degree):
    return [fmpq((-1) ** k * 8 * 2 ** (2 * k + 1),
                 (2 * k + 1) * (2 * k + 2) * factorial(2 * k + 2))
            for k in range(degree // 2 + 1)]


def write_coefficients(mode, signatures, only_box=None):
    records = []
    max_small_taylor = max(h for h, r in signatures if r == 0) + 4
    max_large_taylor = max(h for h, r in signatures if r == 10) + 4
    settings = {
        "taylor": {0: (2, max_small_taylor), 3: (8, max_small_taylor), 10: (22, max_large_taylor)},
        "hopping_low": {0: (2, 8), 3: (8, 8)},
        "hopping_high": {0: (10, 16), 3: (10, 16), 10: (22, 28)},
    }
    for box, (first, last) in settings[mode].items():
        if only_box is not None and box != only_box:
            continue
        for hops in range(first, last + 1, 2):
            start = perf_counter()
            rows = signatures.get((hops, box), [])
            if mode == "taylor":
                degree = last - hops
            elif mode == "hopping_low":
                degree = 120 if box == 0 else 28
            else:
                degree = max(22, 38 - hops) if box != 10 else 24
            computed_degree = degree if mode == "taylor" else degree + 2
            unsigned = []
            if box == 0 and hops == 2:
                coefficients = leading_hop_coefficients(computed_degree)
                bond = coefficients if mode != "taylor" else []
                unsigned = [abs(coefficient) for coefficient in coefficients]
                if mode == "taylor":
                    check, _, _ = integrated_coefficients(rows, hops, box, degree)
                    assert check == coefficients
            elif degree == 0:
                coefficients = [clean_coefficient(hops, box)]
                bond = []
            elif degree == 2:
                coefficients = [clean_coefficient(hops, box), two_stay_coefficient(hops, box)]
                bond = []
            else:
                assert rows
                coefficients, bond, unsigned = integrated_coefficients(rows, hops, box, computed_degree,
                                                                        separate_bond=mode == "hopping_low")
            assert coefficients[0] == clean_coefficient(hops, box)
            if degree >= 2:
                assert coefficients[1] == two_stay_coefficient(hops, box)
            if unsigned:
                path_weight = absolute_hop_coefficient(hops, box)
                assert unsigned[0] == path_weight
                assert all(0 <= abs(point) <= bound for point, bound in zip(coefficients, unsigned))
                assert all(bound <= path_weight * fmpq(2 ** (2 * k), factorial(2 * k + 1))
                           for k, bound in enumerate(unsigned))
            wall = perf_counter() - start
            print(f"{mode} R={box} h={hops} D={degree} pairs={len(rows)} wall={wall:.3f}s", flush=True)
            size = degree // 2 + 1
            records.append({"R": box, "h": hops, "D": degree, "wall_s": wall, "signatures": len(rows),
                            "coefficients": list(map(str, coefficients[:size])),
                            "bond": list(map(str, bond[:size])), "unsigned": list(map(str, unsigned))})
    filename = mode if only_box is None else f"{mode}_R{only_box}"
    with open(f"{filename}.json", "w") as handle:
        json.dump(records, handle, indent=2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("taylor", "hopping_low", "hopping_high"))
    parser.add_argument("--box", type=int, choices=(0, 3, 10))
    args = parser.parse_args()
    write_coefficients(args.mode, read_signatures(), args.box)
