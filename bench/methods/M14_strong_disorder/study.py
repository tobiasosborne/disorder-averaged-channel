"""Rooted clusters and coupled square Dirichlet restrictions for Anderson escape."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import atan, comb, factorial, fsum, isqrt, log1p, nextafter, pi, sqrt
import os
from pathlib import Path
import signal
import sys
from tempfile import TemporaryDirectory
from time import perf_counter, process_time

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eig_banded, eigh
from scipy.special import jv

METHOD = "M14_strong_disorder"
WIDTHS = (8, 16, 32, 64)
RADII = (0, 3)
TIMES = np.array([0.25, 0.5, 1, 2, 4, 8, 16, 32, 64], dtype=float)
TIMES_INF = (*TIMES, np.inf)
ORIGIN = (0, 0)
STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))
CUTOFF = 112


class Square:
    def __init__(self, radius, banded=False):
        side = 2 * radius + 1
        sites = side * side
        idx = np.arange(sites).reshape(side, side)
        self.banded = banded
        self.origin = sites // 2
        if banded:
            self.matrix = np.zeros((side + 1, sites), order="F")
            self.matrix[0, side:] = -1.
            self.matrix[side - 1, idx[:, 1:].ravel()] = -1.
            self.diagonal = (side, slice(None))
        else:
            self.diagonal = np.diag_indices(sites)
            self.matrix = np.zeros((sites, sites), order="F")
            for a, b in ((idx[1:, :], idx[:-1, :]), (idx[:, 1:], idx[:, :-1])):
                self.matrix[a, b] = self.matrix[b, a] = -1.0
        self.hopping = self.matrix.copy(order="F")
        loc = np.arange(-radius, radius + 1)
        distance = np.maximum(abs(loc[:, None]), abs(loc)).ravel()
        self.outside = [distance > r for r in RADII]

    def evaluate(self, potential):
        self.matrix[:] = self.hopping
        self.matrix[self.diagonal] = potential.ravel()
        if self.banded:
            energies, states = eig_banded(
                self.matrix, overwrite_a_band=True, check_finite=False
            )
        else:
            energies, states = eigh(
                self.matrix, overwrite_a=True, check_finite=False, driver="evd"
            )
        overlap = states[self.origin]
        phase = np.exp(-1j * energies[:, None] * TIMES)
        weighted = np.empty((len(energies), 2 * len(TIMES)), order="F")
        weighted[:, :len(TIMES)] = overlap[:, None] * phase.real
        weighted[:, len(TIMES):] = overlap[:, None] * phase.imag
        evolved = states @ weighted
        square = evolved[:, :len(TIMES)] ** 2 + evolved[:, len(TIMES):] ** 2
        out = np.empty((len(RADII), len(TIMES_INF)))
        for i, outside in enumerate(self.outside):
            out[i, :-1] = square[outside].sum(axis=0)
            out[i, -1] = (states[outside] ** 2).sum(axis=0) @ overlap ** 2
        return out


def statistics(samples):
    return samples.mean(axis=0), samples.std(axis=0, ddof=1) / sqrt(len(samples))


def sample_square(width, levels, count, label):
    start, cpu_start = perf_counter(), process_time()
    rng = np.random.default_rng([14472, width, max(levels), int(label == "base")])
    largest = max(levels)
    squares = [Square(radius) for radius in levels]
    slices = [slice(largest - radius, largest + radius + 1) for radius in levels]
    values = np.empty((count, len(levels), len(RADII), len(TIMES_INF)))
    for sample in values:
        potential = rng.uniform(-width / 2, width / 2, (2 * largest + 1,) * 2)
        for out, square, sl in zip(sample, squares, slices):
            out[:] = square.evaluate(potential[sl, sl])
    changes = np.diff(values, axis=1)
    mean, se = statistics(values)
    dmean, dse = statistics(changes)
    absmean, absse = statistics(abs(changes))
    squaresum = (values[:, -1] ** 2).sum(axis=0)
    effective = np.divide(
        values[:, -1].sum(axis=0) ** 2, squaresum,
        out=np.zeros_like(squaresum), where=squaresum > 0,
    )
    wall = perf_counter() - start
    path = Path(f"{label}_{width}_{largest}.npz")
    np.savez(
        path, levels=levels, mean=mean, se=se, diff=dmean, diff_se=dse,
        absdiff=absmean, absdiff_se=absse, N=count, wall=wall, effective=effective,
        cpu=process_time() - cpu_start,
    )
    if label == "shell":
        late = ", ".join(
            f"R={R}: {dmean[-1, i, -1]:+.3g} ±{dse[-1, i, -1]:.2g}"
            for i, R in enumerate(RADII)
        )
        print(f"{path}: {count} samples, {wall:.3f}s, dephased changes {late}", flush=True)
    else:
        print(f"{path}: {count} samples, {wall:.3f}s", flush=True)


def dimer(width, t):
    if np.isinf(t):
        return 8 / width * atan(width / 2) - 8 / width**2 * log1p(width**2 / 4), 0.0
    def integrand(detuning):
        gap2 = detuning**2 + 4
        return 32 * (width - detuning) / (width**2 * gap2) * np.sin(sqrt(gap2) * t / 2)**2

    # Integrate over panels of bounded phase variation at any detuning.
    panels = max(1, int(np.ceil(width * t / (4 * pi))))
    edges = np.linspace(0, width, panels + 1)
    estimates = [
        quad(integrand, a, b, epsabs=1e-12 / panels, epsrel=1e-11)
        for a, b in zip(edges[:-1], edges[1:])
    ]
    values, errors = zip(*estimates)
    return fsum(values), fsum(errors)


def leading_dimer(width, t):
    if np.isinf(t):
        return 4 * pi / width
    integral = quad(
        lambda s: jv(0, 2 * s), 0, t, epsabs=1e-12, epsrel=1e-11, limit=50+int(t)
    )[0]
    return (8 * pi / width) * integral


def connected_graph_key(sites):
    others = sorted(sites - {ORIGIN})
    edges = tuple(combinations(range(len(sites)), 2))
    encodings = []
    for order in permutations(others):
        sites_ordered = (ORIGIN, *order)
        encodings.append(tuple(
            abs(sites_ordered[a][0] - sites_ordered[b][0])
            + abs(sites_ordered[a][1] - sites_ordered[b][1]) == 1
            for a, b in edges
        ))
    return min(encodings)


def rooted_graphs():
    """Enumerate embeddings once, then merge by rooted graph isomorphism."""
    previous = {frozenset({ORIGIN})}
    for size in range(2, 5):
        current = set()
        for sites in previous:
            for x, y in sites:
                for dx, dy in STEPS:
                    neighbor = (x + dx, y + dy)
                    if neighbor not in sites:
                        current.add(sites | {neighbor})
        if size >= 3:
            multiplicities = Counter(connected_graph_key(sites) for sites in current)
            for key, count in sorted(multiplicities.items()):
                hopping = np.zeros((size, size))
                for edge, present in zip(combinations(range(size), 2), key):
                    if present:
                        a, b = edge
                        hopping[a, b] = hopping[b, a] = -1.
                yield hopping, count
        previous = current


def root_component(hopping, subset):
    connected = {0}
    while True:
        grown = connected | {
            x for x in subset if any(hopping[x, y] for y in connected)
        }
        if grown == connected:
            return tuple(sorted(connected))
        connected = grown


def cluster_terms(hopping):
    size = len(hopping)
    coefficients = Counter()
    for n in range(size):
        for subset in combinations(range(1, size), n):
            component = root_component(hopping, subset)
            coefficients[component] += (-1)**(size - n - 1)
    for indices, coefficient in sorted(coefficients.items()):
        if len(indices) > 1 and coefficient:
            yield np.array(indices), coefficient, hopping[np.ix_(indices, indices)]


def cluster_escape(potential, hopping):
    """Batch each small cluster, using the escape mass directly."""
    ns, size = potential.shape
    matrices = np.broadcast_to(hopping, (ns, size, size)).copy()
    i = np.arange(size)
    matrices[:, i, i] = potential
    energies, states = np.linalg.eigh(matrices)
    overlaps = states[:, 0, :]
    outside = states[:, 1:, :]
    coeff = outside * overlaps[:, None, :]
    phases = np.exp(-1j * energies[:, :, None] * TIMES)
    out = np.empty((ns, len(TIMES_INF)))
    out[:, :-1] = (abs(coeff @ phases)**2).sum(axis=1)
    out[:, -1] = (coeff**2).sum(axis=(1, 2))
    return out


def sample_clusters(width, count):
    start, cpu_start = perf_counter(), process_time()
    rng = np.random.default_rng([51923, width])
    total = np.zeros((2, len(TIMES_INF)))
    variance = np.zeros_like(total)
    detail = []
    for hopping, multiplicity in rooted_graphs():
        size = len(hopping)
        terms = list(cluster_terms(hopping))
        weights = np.empty((count, len(TIMES_INF)))
        for offset in range(0, count, 2048):
            chunk = weights[offset:offset+2048]
            potentials = rng.uniform(-width/2, width/2, (len(chunk), size))
            chunk.fill(0)
            for indices, coefficient, restricted in terms:
                chunk += coefficient * cluster_escape(potentials[:, indices], restricted)
        mean, se = statistics(weights)
        total[size - 3] += multiplicity * mean
        variance[size - 3] += (multiplicity * se)**2
        detail.append((size, multiplicity, mean[-1], se[-1]))
    wall = perf_counter() - start
    np.savez(
        f"clusters_{width}.npz", mean=total, se=np.sqrt(variance), N=count, wall=wall,
        detail=detail, cpu=process_time() - cpu_start,
    )
    print(f"clusters_{width}: {count} samples per graph, {wall:.3f}s")


def walk_count(k, x, y):
    a, b = k + x + y, k + x - y
    if a % 2 or not (0 <= a <= 2 * k and 0 <= b <= 2 * k):
        return 0
    return comb(k, a // 2) * comb(k, b // 2)


def tail(z, first):
    """Rational upper bound for the exponential series from order first."""
    ratio = z / (first + 1)
    if ratio >= 1:
        return None
    return z**first / factorial(first) / (1 - ratio)


@lru_cache(maxsize=None)
def crossing_walks(radius, R):
    side = 2 * radius + 1
    finite = np.zeros((side, side), dtype=object)
    finite[radius, radius] = 1
    targets = [
        (x, y) for x in range(-R, R + 1) for y in range(-R, R + 1)
    ]
    rows = []
    for k in range(CUTOFF + 1):
        escaped = [
            walk_count(k, x, y) - finite[radius+x, radius+y] for x, y in targets
        ]
        rows.append(sum(escaped))
        update = np.zeros_like(finite)
        update[:-1, :] += finite[1:, :]
        update[1:, :] += finite[:-1, :]
        update[:, :-1] += finite[:, 1:]
        update[:, 1:] += finite[:, :-1]
        finite = update
    return rows


@lru_cache(maxsize=None)
def crossing_bound(radius, R, time):
    """Pointwise probability error between exact square and infinite dynamics."""
    t = Fraction(time)
    first = 2 * radius + 2 - R
    if time >= 16:
        # At |t| >= 16 this bound is already trivial for all computed radii.
        return 1.
    counts = crossing_walks(radius, R)
    total = Fraction(0)
    for k in range(first, CUTOFF + 1):
        if counts[k]:
            total += counts[k] * t**k / factorial(k)
        if total >= Fraction(1, 2):
            return 1.
    upper = 2 * (total + tail(4 * t, CUTOFF + 1))
    return min(1., nextafter(float(upper), np.inf))


def direct_bounds(width, R, time):
    """Rational probability bounds from walk counts and shortest-path phases."""
    t = Fraction(time)
    order = 32
    first = R + 1
    tail_upper = tail(4 * t, order + 1)
    if tail_upper is None or tail_upper >= 1:
        return 0., 1.
    denominator = t.denominator**order * factorial(order)
    coefficients = [
        t.numerator**k * t.denominator**(order-k) * (factorial(order)//factorial(k))
        for k in range(order + 1)
    ]
    norm2 = 0
    # All sites reachable by <= order hops, excluding the observation box.
    for x in range(-order, order + 1):
        yrange = order - abs(x)
        for y in range(-yrange, yrange + 1):
            if max(abs(x), abs(y)) > R:
                numerator = sum(
                    walk_count(k, x, y) * coefficients[k]
                    for k in range(abs(x) + abs(y), order + 1, 2)
                )
                norm2 += numerator**2
    norm_upper = Fraction(isqrt(norm2) + 1, denominator)
    upper = (norm_upper + tail_upper)**2
    # Four axial sites each have one shortest path. The real part after
    # removing i**first is bounded below using cos(z) >= 1 - z*z/2.
    phase_floor = 1 - (width * t / 2)**2 / 2
    lowest_amplitude = t**first / factorial(first) * phase_floor
    remainder = sum(
        walk_count(k, first, 0) * t**k / factorial(k)
        for k in range(first + 2, order + 1, 2)
    ) + tail_upper
    lower = 4 * max(0, lowest_amplitude - remainder)**2
    return max(0., nextafter(float(lower), -np.inf)), min(1., nextafter(float(upper), np.inf))


def geom_tail(deltas):
    """Extrapolate the last three absolute paired discrepancies if decreasing."""
    if len(deltas) < 3:
        return None
    recent = [item["absdiff"] + 2 * item["absdiff_se"] for item in deltas[-3:]]
    if min(recent) <= 0:
        return None
    q = max(b / a for a, b in zip(recent, recent[1:]))
    if q > 0.8:
        return None
    return recent[-1] * q / (1 - q)


def time_key(t):
    return "inf" if np.isinf(t) else f"{t:g}"


def write_csv(path, keys, rows):
    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, keys)
        writer.writeheader()
        writer.writerows(rows)


def assemble():
    rows = []
    shells = []
    ball_keys = (
        "W", "R", "t", "L", "P_esc", "mc_se", "raw_P", "raw_se", "delta",
        "delta_se", "absdiff", "absdiff_se", "geom_tail", "bias_bound", "N",
        "base_effective", "stage_wall_s", "wall_s",
    )

    def result(W, R, t, variant, P_esc, bound_type, wall_s, notes="", lo="", hi=""):
        rows.append(dict(
            method=METHOD, variant=variant, dist="uniform", W=W, R=R, init="A",
            t=time_key(t), P_esc=P_esc, lo=lo, hi=hi, bound_type=bound_type,
            wall_s=f"{wall_s:.6g}", notes=notes,
        ))

    for width in WIDTHS:
        files = sorted(Path().glob(f"shell_{width}_*.npz"), key=lambda p: int(p.stem.split("_")[-1]))
        with np.load(f"base_{width}_4.npz") as file:
            base = dict(file)
        stages = [(base, i) for i in range(len(base["levels"]))]
        for path in files:
            with np.load(path) as file:
                shell = dict(file)
            earlier, index = stages[-1]
            if shell["levels"][0] != earlier["levels"][index]:
                raise ValueError(f"{path}: missing the preceding square radius")
            stages.append((shell, 1))
        with np.load(f"clusters_{width}.npz") as file:
            clusters = dict(file)
        for j, t in enumerate(TIMES_INF):
            start = perf_counter()
            estimate, qerr = dimer(width, t)
            pair_wall = perf_counter() - start
            result(width, 0, t, "dimer", estimate, "heuristic", pair_wall,
                   f"four times isolated-pair average; quadrature indicator={qerr:.3g}")
            start = perf_counter()
            leading = leading_dimer(width, t)
            result(width, 0, t, "dimer_leading", leading, "heuristic", perf_counter() - start,
                   "leading term of isolated-pair formula")
            for order in (3, 4):
                stop = order - 2
                correction = clusters["mean"][:stop, j].sum()
                se = np.linalg.norm(clusters["se"][:stop, j])
                kind = "finite-cluster Cesaro;" if np.isinf(t) else ""
                result(width, 0, t, f"rooted_order_{order}", estimate + correction,
                       "a-posteriori-estimate", clusters["wall"] + pair_wall,
                       f"{kind}MC_SE={se:.6g};N_per_graph={clusters['N']};cluster-order bias uncontrolled")
            for ri, R in enumerate(RADII):
                order_log = []
                cumul = variance = cumulative_wall = 0.
                for stage, index in stages:
                    level = int(stage["levels"][index])
                    if stage is base:
                        cumul = stage["mean"][index, ri, j]
                        variance = stage["se"][index, ri, j]**2
                        cumulative_wall = float(stage["wall"])
                    else:
                        cumul += stage["diff"][index-1, ri, j]
                        variance += stage["diff_se"][index-1, ri, j]**2
                        cumulative_wall += stage["wall"]
                    row = dict(
                        W=width, R=R, t=time_key(t), L=level, P_esc=cumul,
                        mc_se=sqrt(variance), raw_P=stage["mean"][index, ri, j],
                        raw_se=stage["se"][index, ri, j],
                        delta=stage["diff"][index-1, ri, j] if index else "",
                        delta_se=stage["diff_se"][index-1, ri, j] if index else "",
                        absdiff=stage["absdiff"][index-1, ri, j] if index else "",
                        absdiff_se=stage["absdiff_se"][index-1, ri, j] if index else "",
                        bias_bound="" if np.isinf(t) or level < R else crossing_bound(level, R, t),
                        N=int(stage["N"]), base_effective=base["effective"][ri, j],
                        stage_wall_s=float(stage["wall"]), wall_s=cumulative_wall,
                    )
                    order_log.append(row)
                    row["geom_tail"] = geom_tail(order_log[1:])
                    shells.append(row)
                final = order_log[-1]
                kind = "finite-square Cesaro;" if np.isinf(t) else ""
                notes = (
                    f"{kind}L={final['L']};N_base={base['N']};N_last={final['N']};"
                    f"MC_SE={final['mc_se']:.6g};"
                    f"last_delta={final['delta']:.6g};last_delta_SE={final['delta_se']:.6g};"
                    f"last_mean_abs_delta={final['absdiff']:.6g};"
                    f"geometric_tail={final['geom_tail']};"
                    f"rigorous_volume_bias={final['bias_bound']}"
                )
                result(width, R, t, "multilevel_ball", cumul, "a-posteriori-estimate",
                       cumulative_wall, notes)
                if not np.isinf(t):
                    start_bound = perf_counter()
                    lo, hi = direct_bounds(width, R, t)
                    if hi < 1 or lo > 0:
                        result(width, R, t, "walk_probability_bound", "", "rigorous",
                               perf_counter() - start_bound, "Dyson path majorant; rational sums",
                               lo, hi)
    columns = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
    write_csv("results.csv", columns, rows)
    write_csv("shells.csv", ball_keys, shells)
    print(f"Wrote {len(rows)} results and {len(shells)} shell rows.")


def validate():
    sys.path.insert(0, str(Path("../../common").resolve()))
    from anderson import cheb_box_moments, cheb_order, initial_state, pin_from_moments

    start = perf_counter()
    R_check = 3
    L = 14
    square = Square(L)
    zero = square.evaluate(np.zeros((2 * L + 1, 2 * L + 1)))
    short = TIMES <= 2
    free = np.array([
        1 - (jv(np.arange(-R, R + 1)[:, None], 2 * TIMES[short])**2).sum(axis=0)**2
        for R in RADII
    ])
    free_error = abs(zero[:, :-1][:, short] - free).max()
    assert free_error < 2e-13

    rng = np.random.default_rng(413423)
    differences = []
    ref = []
    for width in WIDTHS:
        check_times = TIMES[:4] if width <= 16 else TIMES[:3]
        a = 4 + width / 2
        K = cheb_order(a * check_times[-1], 1e-11)
        Ldom = max(L, (K + R_check) // 2 + 1, (K - 1) // 2 + R_check + 1)
        sl = slice(Ldom-L, Ldom+L+1)
        checks = []
        for _ in range(48):
            v = rng.uniform(-width/2, width/2, (2 * Ldom + 1,) * 2)
            observed = square.evaluate(v[sl, sl])
            M = cheb_box_moments(v, initial_state(R_check, "A"), R_check, K, a)
            escape = []
            for R in RADII:
                inside = slice(R_check-R, R_check+R+1)
                escape.append(1 - pin_from_moments(M[:, inside, inside], check_times, a))
            escape = np.array(escape)
            differences.append(abs(observed[:, :len(check_times)] - escape).max())
            checks.append(escape)
        mean, se = statistics(np.array(checks))
        for i, R in enumerate(RADII):
            for j, t in enumerate(check_times):
                ref.append(dict(W=width, R=R, t=time_key(t), P_esc=mean[i, j], mc_se=se[i, j], N=48))
    assert max(differences) < 2e-12

    aggregate = Counter()
    for hopping, multiplicity in rooted_graphs():
        aggregate[len(hopping)] += multiplicity
    assert aggregate == {3: 18, 4: 76}

    mini = np.array([[0., -1.], [-1., 0.]])
    test_pots = np.array([[0., 0.], [1., 4.], [-30., 10.]])
    detuning = np.diff(test_pots, axis=1)
    gap2 = 4 + detuning**2
    expected = 4/gap2 * np.sin(np.sqrt(gap2) * TIMES/2)**2
    computed = cluster_escape(test_pots, mini)
    dimer_error = max(abs(computed[:, :-1]-expected).max(), abs(computed[:, -1:]-2/gap2).max())
    assert dimer_error < 3e-14
    validate_dimer()

    write_csv("cheb_check.csv", ("W", "R", "t", "P_esc", "mc_se", "N"), ref)
    print(
        f"Free Bessel (through t=2): {free_error:.3g}; shared Chebyshev (192 cases): "
        f"{max(differences):.3g}; dimer closed form: {dimer_error:.3g}; "
        f"rooted embeddings {dict(aggregate)}; {perf_counter() - start:.2f}s"
    )


def validate_dimer():
    worst = 0.
    for width in WIDTHS:
        # Independent integral over the original signed detuning density.
        integrand = lambda d: 8 * (width - abs(d)) / (width**2 * (d*d + 4))
        value = quad(integrand, -width, width, points=[0], epsabs=1e-13)[0]
        worst = max(worst, abs(dimer(width, np.inf)[0] - value))
    assert worst < 2e-13
    print(f"Dimer dephased detuning quadrature: {worst:.3g}")


def shared_reference(width, count, last_time):
    """Independent, infinite-volume Chebyshev propagation for the same disorder law."""
    sys.path.insert(0, str(Path("../../common").resolve()))
    from anderson import cheb_box_moments, cheb_order, initial_state, pin_from_moments

    start = perf_counter()
    rng = np.random.default_rng([318331, width])
    times = TIMES[TIMES <= last_time]
    a = 4 + width / 2
    K = cheb_order(a * times[-1], 1e-11)
    L = K // 2 + 4
    initial = initial_state(3, "A")
    values = np.empty((count, 2, len(times)))
    for row in values:
        potential = rng.uniform(-width/2, width/2, (2 * L + 1,) * 2)
        moments = cheb_box_moments(potential, initial, 3, K, a)
        row[0] = 1 - pin_from_moments(moments[:, 3:4, 3:4], times, a)
        row[1] = 1 - pin_from_moments(moments, times, a)
    mean, se = statistics(values)
    wall = perf_counter() - start
    rows = [
        dict(W=width, R=R, t=time_key(t), P_esc=mean[i, j], mc_se=se[i, j],
             N=count, K=K, L=L, wall_s=wall)
        for i, R in enumerate(RADII) for j, t in enumerate(times)
    ]
    name = f"reference_{width}.csv"
    write_csv(name, ("W", "R", "t", "P_esc", "mc_se", "N", "K", "L", "wall_s"), rows)
    print(f"{name}: {count} samples through t={times[-1]:g}; {wall:.3f}s")


def pilot():
    rng = np.random.default_rng(1)
    for L, N in ((4, 48), (6, 32), (8, 16), (10, 8), (12, 4), (14, 3)):
        potentials = rng.uniform(-4, 4, (N, 2*L+1, 2*L+1))
        computed = []
        for banded in (False, True):
            square = Square(L, banded)
            start, cpu_start = perf_counter(), process_time()
            computed.append(np.array([square.evaluate(p) for p in potentials]))
            print(
                f"L={L}; N={N}; banded={banded}; wall/sample={(perf_counter()-start)/N:.6g} "
                f"cpu/sample={(process_time()-cpu_start)/N:.6g}"
            )
        assert abs(computed[0] - computed[1]).max() < 1e-12


def plot():
    with TemporaryDirectory(dir=".") as cache:
        os.environ["MPLCONFIGDIR"] = str(Path(cache).resolve())
        import matplotlib
        matplotlib.use("Agg")
        from matplotlib import pyplot as plt

        with open("results.csv", newline="") as file:
            results = {
                (int(row["W"]), int(row["R"]), row["variant"], row["t"]): float(row["P_esc"])
                for row in csv.DictReader(file) if row["P_esc"]
            }
        with open("shells.csv", newline="") as file:
            shell_rows = list(csv.DictReader(file))
        fig, axes = plt.subplots(2, 2, figsize=(10, 7), layout="constrained")
        times = tuple(map(time_key, TIMES_INF))
        ticks = np.arange(len(times))
        colors = ("#0072b2", "#d55e00", "#009e73", "#882255")
        for ax, width in zip(axes[0], (8, 64)):
            for name, label, color in zip(
                ("dimer", "rooted_order_4", "multilevel_ball"),
                ("Dimer", "Four sites", "Nested squares"), colors,
            ):
                values = [results[(width, 0, name, t)] for t in times]
                ax.plot(ticks[:-1], values[:-1], ".-", color=color, label=label)
                ax.plot(ticks[-1], values[-1], "o", color=color, fillstyle="none")
            ax.set_title(f"R = 0, W = {width}")
            ax.set_ylabel("Escape probability")
        axes[0, 0].legend(frameon=False)
        dynamic, shells = axes[1]
        for width, color in zip(WIDTHS, colors):
            values = [results[(width, 3, "multilevel_ball", t)] for t in times]
            dynamic.semilogy(ticks[:-1], values[:-1], ".-", color=color)
            dynamic.semilogy(ticks[-1], values[-1], "o", color=color, fillstyle="none")
            late = [
                row for row in shell_rows
                if int(row["W"]) == width and row["R"] == "3" and row["t"] == "inf"
                and int(row["L"]) >= 5 and float(row["absdiff"]) > 0
            ]
            shells.semilogy(
                [int(row["L"]) for row in late], [float(row["absdiff"]) for row in late],
                ".-", color=color, label=f"W = {width}",
            )
        dynamic.set_title("R = 3, nested squares")
        dynamic.set_ylabel("Escape probability")
        shells.set_title("R = 3, dephased shell changes")
        shells.set_xlabel("Square radius L")
        shells.set_ylabel("Mean absolute paired change")
        shells.legend(frameon=False)
        for ax in (*axes[0], dynamic):
            ax.set_xticks(ticks, (*times[:-1], "∞"))
            ax.set_xlabel("Time")
        for ax in axes.flat:
            ax.grid(axis="y", alpha=0.25)
        fig.savefig("convergence.png", dpi=180)
        plt.close(fig)


def main():
    # A per-invocation hard wall clock stop. No workers or subprocesses.
    signal.signal(signal.SIGALRM, signal.SIG_DFL)
    signal.alarm(570)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command",
        choices=(
            "pilot", "base", "shell", "clusters", "validate", "validate-dimer",
            "reference", "assemble", "plot",
        ),
    )
    parser.add_argument("args", type=int, nargs="*")
    options = parser.parse_args()
    args = options.args
    if options.command == "base":
        width, count = args
        sample_square(width, [1, 2, 3, 4], count, "base")
    elif options.command == "shell":
        width, L, count = args
        sample_square(width, [L-1, L], count, "shell")
    elif options.command == "clusters":
        sample_clusters(*args)
    elif options.command == "reference":
        shared_reference(*args)
    else:
        commands = {
            "validate": validate, "validate-dimer": validate_dimer,
            "assemble": assemble, "pilot": pilot, "plot": plot,
        }
        commands[options.command]()


if __name__ == "__main__":
    main()
