"""Rooted connected supports and compressed coefficients of their time contractions."""

from collections import Counter
from itertools import permutations, product
from math import comb

ORIGIN = (0, 0)
DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))
MAX_SIZE = 10


def neighbors(site):
    x, y = site
    return ((x + dx, y + dy) for dx, dy in DIRECTIONS)


def images(sites):
    return {
        tuple(sorted((sx * x, sy * y) if not swap else (sx * y, sy * x)
                     for x, y in sites))
        for sx, sy, swap in product((-1, 1), (-1, 1), (False, True))
    }


def boundary(sites):
    return {neighbor for site in sites for neighbor in neighbors(site)} - set(sites)


def marked_graph(sites):
    """Canonical adjacency rows with the root first and R=3 marks preserved."""
    index = {site: i for i, site in enumerate(sites)}
    adj = [tuple(index[y] for y in neighbors(site) if y in index) for site in sites]
    marks = [0 if site == ORIGIN else 1 + (max(map(abs, site)) > 3) for site in sites]
    colors = marks
    while True:
        tuples = [(colors[i], tuple(sorted(colors[j] for j in row)))
                  for i, row in enumerate(adj)]
        identifiers = {value: i for i, value in enumerate(sorted(set(tuples)))}
        refined = [identifiers[value] for value in tuples]
        if refined == colors:
            break
        colors = refined
    bins = [[i for i, color in enumerate(colors) if color == key]
            for key in range(len(identifiers))]

    def encode(groups):
        order = tuple(i for group in groups for i in group)
        relabel = {old: new for new, old in enumerate(order)}
        masks = tuple(sum(1 << relabel[j] for j in adj[i]) for i in order)
        return masks, sum(1 << new for new, old in enumerate(order) if marks[old] == 2)

    return min(map(encode, product(*(permutations(group) for group in bins))))


def build_catalog(limit=MAX_SIZE):
    """For every support cutoff, combine identical marked graph contractions."""
    coefficients = {k: Counter() for k in range(1, limit + 1)}
    counts = {}
    supports = {(ORIGIN,): 1}
    for size in range(1, limit + 1):
        next_supports = {}
        counts[size] = (sum(supports.values()), len(supports))
        for sites, multiplicity in supports.items():
            external = boundary(sites)
            graph = marked_graph(sites)
            for k in range(size, min(limit, size + len(external) - 1) + 1):
                order = k - size
                coefficients[k][graph] += (
                    multiplicity * (-1)**order * comb(len(external) - 1, order)
                )
            if size < limit:
                for site in external:
                    orbit = images((*sites, site))
                    next_supports.setdefault(min(orbit), len(orbit))
        supports = next_supports
    return counts, {k: {g: c for g, c in table.items() if c}
                    for k, table in coefficients.items()}
