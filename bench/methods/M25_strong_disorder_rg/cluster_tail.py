"""A deterministic rectangle-truncation bias bound for finite-time means."""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
import math

import numpy as np


@lru_cache(maxsize=None)
def traces(m, max_h):
    """Traces of successive powers of a one-dimensional path adjacency."""
    paths = [[int(a == b) for b in range(m)] for a in range(m)]
    result = []
    for _ in range(max_h + 1):
        result.append(sum(row[i] for i, row in enumerate(paths)))
        paths = [[y + z for y, z in zip([0] + row[:-1], row[1:] + [0])] for row in paths]
    return tuple(result)


@lru_cache(maxsize=None)
def excluded_counts(m, max_h):
    tm, ts = traces(m, max_h), traces(m - 1, max_h)
    a = [u - v for u, v in zip(tm, ts)]
    return tuple(
        math.comb(h, h // 2)**2
        - sum(math.comb(h, j) * a[j] * a[h - j] for j in range(0, h + 1, 2))
        for h in range(0, max_h + 1, 2)
    )


def bias_bound(m, time):
    """Bound |E S_m - P_esc| before sampling and floating-point errors.

    A pair of hopping paths with the same endpoint is a rooted closed
    walk. Its combined absolute time-ordering weight at total hop count h
    is at most (2t)**h / h!, ignoring the restriction on the split endpoint.
    Only closed walks whose horizontal or vertical span is >= m are lost.
    """
    t = Fraction(time)
    max_h = 160
    counts = excluded_counts(m, max_h)
    assert min(counts) >= 0
    assert not any(counts[:m]) and counts[m] > 0
    first = counts[m] * (2 * t)**(2 * m) / math.factorial(2 * m)
    if first >= 1:
        # The absolute-walk certificate is uninformative. Return infinity
        # rather than recording its partial sum as an upper bound.
        return math.inf
    val = sum(c * (2 * t)**h / math.factorial(h)
              for h, c in zip(range(0, max_h + 1, 2), counts) if c)
    tail_ratio = (8 * t)**2 / ((max_h + 3) * (max_h + 4))
    if tail_ratio >= 1:
        return math.inf
    val += ((8 * t)**(max_h + 2) / math.factorial(max_h + 2)) / (1 - tail_ratio)
    return np.nextafter(float(val), np.inf)
