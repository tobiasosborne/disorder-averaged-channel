"""Range-restricted Jacobi diagonalisation and rooted rectangle NLCE."""
from __future__ import annotations

import argparse
import csv
from fractions import Fraction
from functools import lru_cache
import math
from pathlib import Path
import sys
import time

import numpy as np
from numba import njit
from scipy.linalg import eigh
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent.parent
sys.path.insert(0, str(BENCH / "common"))
import anderson

METHOD = HERE.name
TIMES = np.array([0.25, 0.5, 1, 2, 4, 8, 16, 32, 64])
CLUSTER_TIMES = np.array([1., 4., 16., 64.])
CONTROL_ORDER = 8
FIRST_PAIRED_ORDER = 19
RADII = (0, 3)
BLOCK_CAP = 16
RANGES = (1, 2, 4)
STAGES = ("blocks",) + tuple(f"d{d}_s{s}" for d in RANGES for s in (1, 3, 6)) + ("polish",)
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")


def save_csv(path, header, rows):
    with open(path, "w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def uniform_midpoints(rng, W, shape):
    """48-bit midpoint law, coupled to the continuous law in operator norm."""
    bits = rng.integers(1 << 48, size=shape, dtype=np.int64)
    return np.ldexp(bits.astype(float) + 0.5, -48) * W - W / 2


@lru_cache(maxsize=None)
def geometry(rows, cols):
    xy = np.indices((rows, cols)).reshape(2, -1).T
    shifts = np.abs(xy[:, None] - xy[None, :])
    l1 = shifts.sum(axis=2)
    lmax = shifts.max(axis=2)
    h0 = -(l1 == 1).astype(float)
    return h0, l1, lmax


def resonance_blocks(h, ii, jj, centre, overlap_labels=False):
    """Rotate bare resonant components exactly, subject to the size cap."""
    n = len(h)
    v = h.diagonal()
    selected = np.abs(v[ii] - v[jj]) <= 2
    roots, ends = ii[selected], jj[selected]
    edges = csr_matrix((np.ones(len(roots)), (roots, ends)), shape=h.shape)
    num, labels = connected_components(edges, directed=False)
    sizes = np.bincount(labels, minlength=num)
    ut = np.eye(n)
    for k in np.flatnonzero((sizes >= 2) & (sizes <= BLOCK_CAP)):
        sites = np.flatnonzero(labels == k)
        modes = eigh(h[np.ix_(sites, sites)], check_finite=False)[1]
        if overlap_labels:
            _, permutation = linear_sum_assignment(modes * modes, maximize=True)
            modes = modes[:, permutation]
        ut[np.ix_(sites, sites)] = modes.T
    transformed = ut @ h @ ut.T
    transformed = (transformed + transformed.T) * 0.5
    info = (sizes[labels[centre]], sizes.max(), np.mean(sizes[labels] > BLOCK_CAP),
            np.mean(selected))
    return transformed, ut, info


@njit(cache=True)
def jacobi_sweep(b, ut, ii, jj):
    """One magnitude-ordered sweep of exact two-label rotations."""
    couplings = np.empty(len(ii))
    for k in range(len(ii)):
        couplings[k] = -abs(b[ii[k], jj[k]])
    order = np.argsort(couplings)
    n = len(b)
    large_angle = 0
    applied = 0
    for k in order:
        i, j = ii[k], jj[k]
        hop = b[i, j]
        if abs(hop) <= 1e-13:
            continue
        di, dj = b[i, i], b[j, j]
        half_gap = (dj - di) * 0.5
        if abs(half_gap) <= abs(hop):
            large_angle += 1
        applied += 1
        denom = abs(half_gap) + math.hypot(half_gap, hop)
        tangent = np.copysign(1., half_gap) * hop / denom
        cosine = 1. / math.sqrt(1. + tangent * tangent)
        sine = tangent * cosine
        for p in range(n):
            if p != i and p != j:
                x, y = b[i, p], b[j, p]
                b[i, p] = cosine * x - sine * y
                b[j, p] = sine * x + cosine * y
                b[p, i] = b[i, p]
                b[p, j] = b[j, p]
            x, y = ut[i, p], ut[j, p]
            ut[i, p] = cosine * x - sine * y
            ut[j, p] = sine * x + cosine * y
        b[i, i] = di - tangent * hop
        b[j, j] = dj + tangent * hop
        b[i, j] = b[j, i] = 0.
    return large_angle, applied


def up_fraction(value):
    return np.nextafter(float(value), np.inf)


@lru_cache(maxsize=None)
def locality(L):
    """Projected square bias and rigorous escape cap, evaluated as rationals."""
    vol, cap = np.empty((2, len(TIMES))), np.empty((2, len(TIMES)))
    for i, R in enumerate(RADII):
        for j, t in enumerate(TIMES):
            tf = Fraction(float(t))
            m = 2 * L + 2 - R
            vol[i, j] = up_fraction(min(2, 4 * tf ** m / math.factorial(m)))
            d = R + 1
            cap[i, j] = min(1., up_fraction(4 * (tf ** d / math.factorial(d)) ** 2))
    return vol, cap


@lru_cache(maxsize=None)
def source_weights(L):
    """Time integral of the one-coordinate strip propagator bound."""
    data = np.empty((L + 2, len(TIMES)))
    for d, j in np.ndindex(data.shape):
        t = Fraction(float(TIMES[j]))
        data[d, j] = up_fraction(min(t, t ** (d + 1) / math.factorial(d + 1)))
    return data


def unitary_phases(d):
    """Taylor and squaring with an explicit uniform argument/roundoff allowance."""
    h = (d[:, None] * TIMES[None, :]) / 2048
    x = np.ones_like(h)
    y = np.zeros_like(h)
    for k in range(18, 0, -1):
        a = h / k
        x, y = 1 + a * y, -a * x
    for _ in range(11):
        x, y = x * x - y * y, 2 * x * y
    return x, y


def safe_norm(a):
    # For at most 289**2 entries, 2**-28 exceeds the sum-of-squares gamma bound.
    return np.linalg.norm(a) * (1 + 2.**-28) + 2.**-60


def check_rotation(L, W, v, d, ut, lmax, neighbour, allowed, b, sweep_counts):
    """Return sample estimates, certified finite-time endpoints and diagnostics."""
    n = len(v)
    centre = n // 2
    assert np.isfinite(ut).all() and np.max(np.abs(ut)) <= 2
    assert np.isfinite(d).all() and np.max(np.abs(d)) <= 16
    u = ut.T
    c = ut[:, centre]
    hu = v[:, None] * u
    for src, dst in neighbour:
        hu[dst] -= u[src]
    defect = hu - u * d
    residual = safe_norm(defect) + 2.**-38 * n
    gram = ut @ u
    gram.flat[::n + 1] -= 1
    # Max column norm <= 2 (this follows from each measured squared norm).
    assert np.max(np.abs(gram.diagonal())) < 0.5
    eta = safe_norm(gram) + 2.**-46 * n * n
    assert eta <= 0.5

    phase_r, phase_i = unitary_phases(d)
    evolved_r = u @ (c[:, None] * phase_r)
    evolved_i = u @ (c[:, None] * phase_i)
    p = evolved_r * evolved_r + evolved_i * evolved_i
    vol, cap = locality(L)
    weights = source_weights(L)
    profile_margin = 2.**-35 * n
    residual_profile = np.abs(defect) @ np.abs(c) + profile_margin
    localized_r = min(residual * (1 + eta), safe_norm(residual_profile))
    radius = lmax[centre]
    wave_profile = (np.abs(u) @ np.abs(c) + profile_margin).reshape(2 * L + 1, -1)
    boundary_source = sum(safe_norm(w) for w in
                          (wave_profile[0], wave_profile[-1], wave_profile[:, 0], wave_profile[:, -1]))
    # Initial-value defect, residual growth, midpoint law and phase/norm arithmetic.
    base_error = eta + TIMES * W * 2.**-49 + 2.**-25 + 2.**-42 * n * n
    delta = base_error + TIMES * localized_r
    # Another uniform dyadic margin covers the final interval arithmetic.
    rounding = 2.**-36
    estimate, lo, hi = np.empty((3, 2, len(TIMES) + 1))
    for k, R in enumerate(RADII):
        inside = radius <= R
        outside = ~inside
        a, z = np.sqrt(p[inside].sum(axis=0)), np.sqrt(p[outside].sum(axis=0))
        estimate[k, :-1] = p[outside].sum(axis=0)
        estimate[k, -1] = (u[outside] ** 2).sum(axis=0) @ (c * c)
        # An alternative Duhamel comparison on the infinite lattice uses
        # each inside residual shell and the explicit exterior boundary source.
        projected = safe_norm(residual_profile[inside]) * TIMES
        for distance in range(1, L + 1 - R):
            shell = radius == R + distance
            projected += 2 * safe_norm(residual_profile[shell]) * weights[distance]
        projected = np.minimum(projected, TIMES * localized_r)
        edge_error = boundary_source * weights[L + 1 - R]
        inside_error = np.minimum(delta + vol[k], base_error + projected + edge_error)
        lower = np.maximum(1 - (a + inside_error) ** 2,
                           np.maximum(0, z - delta) ** 2 - 2 * vol[k])
        upper = np.minimum(1 - np.maximum(0, a - inside_error) ** 2,
                           (z + delta) ** 2 + 2 * vol[k])
        lo[k, :-1] = np.maximum(0, lower - rounding)
        hi[k, :-1] = np.minimum(cap[k], upper + rounding)
        lo[k, -1], hi[k, -1] = np.nan, np.nan

    gap = np.min(np.diff(np.sort(d)))
    rho = residual + (2 * (4 + W / 2) + residual) * eta
    gap_width = 1.
    if gap > 2 * rho:
        gap_width = min(1., 6 * (eta + np.sqrt(2 * n) * rho / (gap - rho)))
    far = (~allowed) & (np.abs(b) > 1e-4)
    broad = np.abs(d[:, None] - d) <= 2 * np.abs(b)
    rootweight = c * c
    important = (rootweight[:, None] >= 0.01) | (rootweight >= 0.01)
    omitted_resonance = bool(np.any(far & broad & important))
    diagnostics = (residual, eta, gap, gap_width, omitted_resonance, *sweep_counts,
                   localized_r, boundary_source)
    return estimate, lo, hi, diagnostics


@lru_cache(maxsize=None)
def square_neighbours(side):
    grid = np.arange(side * side).reshape(side, side)
    return tuple((s.ravel(), d.ravel()) for s, d in (
        (grid[1:], grid[:-1]), (grid[:-1], grid[1:]),
        (grid[:, 1:], grid[:, :-1]), (grid[:, :-1], grid[:, 1:])))


def jacobi_study(W, L, samples, save=True):
    """Reuse each disorder draw across rotation ranges, orders and ED."""
    assert 4 <= L <= 8 and 2 <= samples <= 4096
    side = 2 * L + 1
    n = side * side
    centre = n // 2
    start, cpu = time.perf_counter(), time.process_time()
    stage_wall = np.zeros(len(STAGES) + 1)
    rng = np.random.default_rng(np.random.SeedSequence([25, 11, W, L]))
    h0, l1, lmax = geometry(side, side)
    neighbour = square_neighbours(side)
    pairs = {d: np.where(np.triu(l1 <= d, 1)) for d in RANGES}
    full = np.triu_indices(n, 1)
    masks = {d: l1 <= d for d in RANGES}
    all_pairs = np.ones_like(l1, dtype=bool)
    idx = np.diag_indices(n)
    est, lo, hi = np.empty((3, len(STAGES), samples, 2, len(TIMES) + 1))
    diag = np.empty((len(STAGES), samples, 9))
    blocks = np.empty((samples, 4))
    ed = np.empty(est.shape[1:])

    def record(k, s, d, ut, allowed, b, counts, started):
        est[k, s], lo[k, s], hi[k, s], diag[k, s] = check_rotation(
            L, W, v, d, ut, lmax, neighbour, allowed, b, counts)
        stage_wall[k] += time.perf_counter() - started

    for s in range(samples):
        v = uniform_midpoints(rng, W, n)
        h = h0.copy()
        h[idx] = v
        started = time.perf_counter()
        b0, u0, blocks[s] = resonance_blocks(h, *pairs[1], centre)
        record(0, s, b0.diagonal(), u0, masks[1], b0, (0, 0), started)
        for k, distance in enumerate(RANGES):
            b, ut = b0.copy(), u0.copy()
            counts = np.zeros(2, dtype=int)
            started = time.perf_counter()
            for order in range(1, 7):
                counts += jacobi_sweep(b, ut, *pairs[distance])
                if order in (1, 3, 6):
                    stage = 1 + k * 3 + (1, 3, 6).index(order)
                    record(stage, s, b.diagonal(), ut, masks[distance], b, counts, started)
                    started = time.perf_counter()
        started = time.perf_counter()
        counts[:] = 0
        for _ in range(16):
            counts += jacobi_sweep(b, ut, *full)
            if np.linalg.norm(b - np.diag(b.diagonal())) < 1e-9:
                break
        record(len(STAGES) - 1, s, b.diagonal(), ut, all_pairs, b, counts, started)
        started = time.perf_counter()
        # Independent LAPACK comparison on the same square and midpoint draws.
        ed[s] = centre_escape(h, lmax[centre], centre, TIMES)
        stage_wall[-1] += time.perf_counter() - started
    wall = time.perf_counter() - start
    cpu = time.process_time() - cpu
    print(f"Jacobi W={W} L={L} n={samples} wall={wall:.3f}s cpu={cpu:.3f}s", flush=True)
    pack = dict(estimate=est, lo=lo, hi=hi, diag=diag, blocks=blocks, ed=ed, wall=wall, cpu=cpu,
                stage_wall=stage_wall, stages=STAGES, times=np.r_[TIMES, np.inf], radii=RADII)
    if save:
        np.savez_compressed(HERE / f"jacobi_{W}_{L}.npz", **pack)
    return pack


def overlap_label_study(W, L, samples):
    """Matched check of assigning block eigenvectors by site overlap."""
    start, cpu = time.perf_counter(), time.process_time()
    side = 2 * L + 1
    n = side * side
    centre, idx = n // 2, np.diag_indices(n)
    h0, l1, lmax = geometry(side, side)
    neighbour = square_neighbours(side)
    allowed = l1 <= RANGES[-1]
    pairs = np.where(np.triu(allowed, 1))
    bonds = np.where(np.triu(l1 == 1, 1))
    rng = np.random.default_rng(np.random.SeedSequence([25, 11, W, L]))
    with np.load(HERE / f"jacobi_{W}_{L}.npz") as baseline:
        ed = baseline["ed"]
    assert len(ed) == samples
    est, lo, hi = np.empty((3, 1, samples, 2, len(TIMES) + 1))
    diag = np.empty((1, samples, 9))
    blocks = np.empty((samples, 4))
    for s in range(samples):
        v = uniform_midpoints(rng, W, n)
        h = h0.copy()
        h[idx] = v
        b, ut, blocks[s] = resonance_blocks(h, *bonds, centre, overlap_labels=True)
        counts = np.zeros(2, dtype=int)
        for _ in range(6):
            counts += jacobi_sweep(b, ut, *pairs)
        est[0, s], lo[0, s], hi[0, s], diag[0, s] = check_rotation(
            L, W, v, b.diagonal(), ut, lmax, neighbour, allowed, b, counts)
    wall, cpu = time.perf_counter() - start, time.process_time() - cpu
    print(f"Overlap labels W={W} L={L} n={samples} wall={wall:.3f}s cpu={cpu:.3f}s", flush=True)
    np.savez_compressed(HERE / f"overlap_{W}_{L}.npz", estimate=est, lo=lo, hi=hi, diag=diag,
                        blocks=blocks, ed=ed, wall=wall, cpu=cpu, stage_wall=np.array([wall]),
                        stages=("overlap_d4_s6",), times=np.r_[TIMES, np.inf], radii=RADII)


def centre_escape(h, distances, centre, times):
    d, u = eigh(h, check_finite=False)
    c = u[centre]
    z = u @ (c[:, None] * np.exp(-1j * d[:, None] * times))
    out = np.empty((2, len(times) + 1))
    for k, R in enumerate(RADII):
        q = distances > R
        out[k, :-1] = (np.abs(z[q]) ** 2).sum(axis=0)
        out[k, -1] = (u[q] ** 2).sum(axis=0) @ (c * c)
    return out


@lru_cache(maxsize=None)
def rectangle_geometry(m, n):
    h, _, radius = geometry(m, n)
    keep = tuple(np.nonzero(radius > R) for R in RADII)
    return h, keep


def rectangle_total(v):
    """Sum the rooted escapes over all roots of one induced rectangle."""
    m, n = v.shape
    h0, keep = rectangle_geometry(m, n)
    h = h0.copy()
    h.flat[::len(h) + 1] = v.ravel()
    e, u = eigh(h, check_finite=False)
    u = np.ascontiguousarray(u)
    out = np.empty((2, len(CLUSTER_TIMES) + 1))
    for j, t in enumerate(CLUSTER_TIMES):
        zr = u @ (np.cos(t * e)[:, None] * u.T)
        zi = u @ (np.sin(t * e)[:, None] * u.T)
        probability = zr * zr + zi * zi
        for k, ij in enumerate(keep):
            out[k, j] = probability[ij].sum()
    sq = u * u
    probability = sq @ sq.T
    for k, ij in enumerate(keep):
        out[k, -1] = probability[ij].sum()
    return out


def rectangle_order(v):
    # One common disorder tile for all four terms of the mixed difference.
    return (rectangle_total(v) - rectangle_total(v[:-1, :])
            - rectangle_total(v[:, :-1]) + rectangle_total(v[:-1, :-1]))


def cluster_study(W, order, samples, save=True):
    rng = np.random.default_rng(np.random.SeedSequence([25, 22, W, order]))
    obs = np.empty((samples, 2, len(CLUSTER_TIMES) + 1))
    control = np.empty_like(obs) if order >= FIRST_PAIRED_ORDER else None
    start, cpu = time.perf_counter(), time.process_time()
    for i in range(samples):
        v = uniform_midpoints(rng, W, (order, order))
        obs[i] = rectangle_order(v)
        if control is not None:
            control[i] = rectangle_order(v[-CONTROL_ORDER:, -CONTROL_ORDER:])
    wall, cpu = time.perf_counter() - start, time.process_time() - cpu
    print(f"NLCE W={W} m={order} n={samples} wall={wall:.3f}s cpu={cpu:.3f}s", flush=True)
    if save:
        data = dict(obs=obs, wall=wall, cpu=cpu)
        if control is not None:
            data["control"] = control
        np.savez_compressed(HERE / f"cluster_{W}_{order}.npz", **data)
    return obs, wall, cpu


def check_rectangle_order_two():
    """Compare the averaged face deletion with explicit site Möbius inversion."""
    v = np.array([[-3.4, 1.1], [4.23, -0.75]])
    hop, _, radii = geometry(2, 2)
    h = hop + np.diag(v.ravel())
    weight = np.zeros((16, 2, len(CLUSTER_TIMES) + 1))
    site_sum = np.zeros_like(weight[0])
    coords = np.indices(v.shape).reshape(2, 4)
    for mask in range(1, len(weight)):
        sites = [i for i in range(4) if (mask >> i) & 1]
        sub = h[np.ix_(sites, sites)]
        for root, i in enumerate(sites):
            weight[mask] += centre_escape(sub, radii[i, sites], root, CLUSTER_TIMES)
        submask = (mask - 1) & mask
        while submask:
            weight[mask] -= weight[submask]
            submask = (submask - 1) & mask
        rectangle = np.ptp(coords[:, sites], axis=1) + 1
        embeddings = np.prod(3 - rectangle)
        site_sum += weight[mask] / embeddings
    face_sum = np.mean([rectangle_order(v[::i, ::j]) for i in (1, -1) for j in (1, -1)], axis=0)
    return np.max(np.abs(site_sum - face_sum))


def validate():
    """Analytic dimer, shared exact-locality Chebyshev, and NLCE identities."""
    w, L = 16, 8
    side = 2 * L + 1
    n = side * side
    centre = n // 2
    data = jacobi_study(w, L, 3, save=False)
    rng = np.random.default_rng(np.random.SeedSequence([25, 11, w, L]))
    maximum = 0.
    excess = 0.
    for s in range(3):
        v = uniform_midpoints(rng, w, (side, side))
        a = anderson.spectral_radius_bound(w)
        times = TIMES[:4]
        order = anderson.cheb_order(a * times[-1], 1e-13)
        big_L = order + 3
        bigger = np.zeros((2 * big_L + 1, 2 * big_L + 1))
        bigger[big_L-L:big_L+L+1, big_L-L:big_L+L+1] = v
        for ri, R in enumerate(RADII):
            psi = anderson.initial_state(R, "A")
            moments = anderson.cheb_box_moments(bigger, psi, R, order, a)
            escape = 1 - anderson.pin_from_moments(moments, times, a)
            high_stage = data["estimate"][-1, s, ri, :len(times)]
            maximum = max(maximum, np.max(np.abs(escape - high_stage)))
            lowers = data["lo"][:, s, ri, :len(times)]
            uppers = data["hi"][:, s, ri, :len(times)]
            excess = max(excess, np.max(lowers - escape), np.max(escape - uppers))
    h = np.array([[-0.37, -1.], [-1., 1.41]])
    expected = 4 * np.sin(TIMES * np.sqrt((1.41 + 0.37)**2 + 4) / 2)**2 / ((1.41 + 0.37)**2 + 4)
    expected = np.r_[expected, 2 / ((1.41 + 0.37)**2 + 4)]
    dimer = np.max(np.abs(centre_escape(h, np.array([0, 1]), 0, TIMES)[0] - expected))

    # A two-site rectangle contributes two orientations and both choices of root.
    from scipy.integrate import quad
    n_check = 2048
    rng = np.random.default_rng(1285)
    obs = np.array([2 * rectangle_total(uniform_midpoints(rng, w, (1, 2)))
                    for _ in range(n_check)])
    density = lambda d: 2 * (w - d) / w ** 2
    dimer_t = np.r_[CLUSTER_TIMES, np.inf]
    exact_pair = np.array([
        4 * quad(lambda d: density(d) * (2 if np.isinf(t) else
                 4 * np.sin(t * np.sqrt(d * d + 4) / 2) ** 2) / (d * d + 4),
                 0, w, limit=2000, epsabs=1e-10)[0]
        for t in dimer_t])
    two_se = obs[:, 0].std(axis=0, ddof=1) / np.sqrt(n_check)
    cluster_z = np.max(np.abs(obs[:, 0].mean(axis=0) - exact_pair) / two_se)
    # A finite clean lattice and unit-time root escape provide another cross-check.
    h_clean, _, rho_clean = geometry(17, 17)
    from scipy.special import j0
    clean_error = abs(centre_escape(h_clean, rho_clean[centre], centre, np.array([1.]))[0, 0]
                      - (1 - j0(2)**4))
    # Verify the explicit phase evaluator on the longest time and all dyadic times.
    d = np.linspace(-16., 16., 4097)
    pr, pi = unitary_phases(d)
    phase_error = np.max(np.abs((pr + 1j * pi) - np.exp(-1j * d[:, None] * TIMES)))
    moebius_error = check_rectangle_order_two()
    numbers = dict(
        paired_cheb_max=maximum, certificate_violation=excess, dimer_error=dimer,
        bond_orientation_max_z=cluster_z, clean_error=clean_error,
        phase_error=phase_error, moebius_order2_error=moebius_error)
    print(numbers, flush=True)
    assert maximum < 2e-8 and excess < 1e-12
    assert max(dimer, clean_error, moebius_error) < 1e-11 and cluster_z < 5
    assert phase_error < 2.**-27
    save_csv(HERE / "validation.csv", ("check", "value"), numbers.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("jacobi", "cluster", "relabel"):
        sub = commands.add_parser(name)
        sub.add_argument("W", type=int)
        sub.add_argument("size", type=int)
        sub.add_argument("samples", type=int)
    commands.add_parser("validate")
    commands.add_parser("summarize")
    args = parser.parse_args()
    if args.command == "jacobi":
        jacobi_study(args.W, args.size, args.samples)
    elif args.command == "cluster":
        cluster_study(args.W, args.size, args.samples)
    elif args.command == "relabel":
        overlap_label_study(args.W, args.size, args.samples)
    elif args.command == "validate":
        validate()
    else:
        from summarize import summarize
        summarize()


if __name__ == "__main__":
    main()
