"""Continuous-time two-branch Monte Carlo for init A on the infinite square lattice."""

from dataclasses import dataclass
from math import comb, exp, factorial, log, pi, sqrt
from time import perf_counter, process_time

import numpy as np
from flint import arb, ctx
from numba import njit

ctx.prec = 192


def branch_cutoff(t, tol=1e-14):
    """Cap each branch, using a geometric majorant for its unnormalized tail."""
    z = 4 * t
    k = max(1, int(z))
    while True:
        tail = 2 * exp(z) * (z ** (k + 1) / factorial(k + 1)) / (1 - z / (k + 2))
        if tail < tol:
            return k, tail
        k += 1


@dataclass
class Proposal:
    cutoff: int
    mass: float
    residual_mass: float
    tail: float
    region: str
    endpoint_cdf: np.ndarray
    coordinates: np.ndarray
    hop_cdfs: np.ndarray


def bridge_proposal(t, radius, region="auto"):
    k, tail = branch_cutoff(t)
    endpoints = [(u, v) for u in range(-k, k + 1) for v in range(-k, k + 1)
                 if (u - v) % 2 == 0]
    coordinates = np.array(endpoints, dtype=np.int64)
    one_dim = np.zeros((2 * k + 1, k + 1))
    for n in range(k + 1):
        for u in range(-n, n + 1, 2):
            one_dim[u + k, n] = comb(n, (n + u) // 2)
    amplitude = np.array([t**n / factorial(n) for n in range(k + 1)])
    weights = one_dim[coordinates[:, 0] + k] * one_dim[coordinates[:, 1] + k] * amplitude
    hop_cdfs = np.cumsum(weights, axis=1)
    unsigned = hop_cdfs[:, -1] ** 2
    inside = (np.abs(coordinates[:, 0]) + np.abs(coordinates[:, 1])) <= 2 * radius
    if region == "auto":
        region = "in" if unsigned[inside].sum() < unsigned[~inside].sum() else "out"
    select = inside if region == "in" else ~inside
    selected_mass = unsigned[select]
    mass = float(selected_mass.sum())

    # Each edge contributes exactly one alternating walk of each hop count.
    odd = amplitude[1::2].sum()
    even = amplitude[2::2].sum()
    origin = 1 + 4 * even * (2 + even)
    neighbors = 4 * odd**2
    if region == "out":
        small_mass = neighbors if radius == 0 else 0
    else:
        small_mass = origin + (neighbors if radius >= 1 else 0)
    hop_cdfs = hop_cdfs[select] / hop_cdfs[select, -1, None]
    endpoint_cdf = np.cumsum(selected_mass) / mass
    endpoint_cdf[-1] = 1
    return Proposal(k, mass, mass - small_mass, tail, region,
                    endpoint_cdf, coordinates[select], hop_cdfs)


def dimer_escape(t, w):
    """Ball average of the two-site escape, using triangular detuning moments."""
    z = (2 * arb(t)) ** 2
    a = arb(w)**2 / 4
    zmax = z * (1 + a)
    p = arb(0)
    power = z / 4
    for n in range(1, 301):
        m = sum(comb(n - 1, j) * a**j * arb(2) / ((2*j + 1) * (2*j + 2))
                for j in range(n))
        p += (-1)**(n + 1) * power * m
        ratio = zmax / ((2*n + 1)*(2*n + 2))
        if ratio < arb("0.5"):
            tail = zmax**n / (2 * factorial(2*n)) * ratio / (1 - ratio)
            if tail < arb("1e-28"):
                return p + arb(0, tail.upper())
        power *= z / ((2*n + 1)*(2*n + 2))
    raise RuntimeError("dimer series did not converge")


def free_escape(t, radius):
    mass = sum((2 * arb(t)).bessel_j(n)**2 for n in range(-radius, radius + 1))
    return 1 - mass**2


@njit
def rotated_step(up, vp, side):
    if up == vp:
        return side if up else -side
    return 1 if up else -1


@njit
def walk_bridge(n, u, v, side, positions, origin):
    nu = (n + u) // 2
    nv = (n + v) // 2
    positions[0] = origin
    for j in range(n):
        up = np.random.random() * (n - j) < nu
        vp = np.random.random() * (n - j) < nv
        nu -= up
        nv -= vp
        positions[j + 1] = positions[j] + rotated_step(up, vp, side)


@njit
def walk_free(n, side, positions, origin):
    positions[0] = origin
    for j in range(n):
        direction = np.random.randint(4)
        step = rotated_step((direction & 1) != 0, (direction & 2) != 0, side)
        positions[j + 1] = positions[j] + step


@njit
def small_support(a, n, b, m):
    """Union of both path supports has at most two sites."""
    if n == 0 and m == 0:
        return True
    neighbor = a[1] if n > 0 else b[1]
    origin = a[0]
    for j in range(1, n + 1):
        if a[j] != origin and a[j] != neighbor:
            return False
    for j in range(1, m + 1):
        if b[j] != origin and b[j] != neighbor:
            return False
    return True


@njit
def add_local_times(positions, n, a_tau, b_tau, touched, size):
    total = 0.0
    for j in range(n + 1):
        site = positions[j]
        if a_tau[site] == 0.0 and b_tau[site] == 0.0:
            touched[size] = site
            size += 1
        dwell = max(-np.log1p(-np.random.random()), 1e-300)
        a_tau[site] += dwell
        total += dwell
    return size, total


@njit
def influence(a, n, b, m, scale, a_tau, b_tau, touched):
    if scale == 0.0:
        return 1.0, 0.0, 0
    size, ta = add_local_times(a, n, a_tau, b_tau, touched, 0)
    size, tb = add_local_times(b, m, b_tau, a_tau, touched, size)
    weight = 1.0
    overlap = 1.0
    for j in range(size):
        s = touched[j]
        gap = a_tau[s] / ta - b_tau[s] / tb
        angle = scale * gap
        if angle != 0:
            weight *= np.sin(angle) / angle
        overlap -= 0.5 * abs(gap)
        a_tau[s] = 0.0
        b_tau[s] = 0.0
    return weight, overlap, size


@njit
def draw(t, w, radius, k, endpoint_cdf, coordinates, hop_cdfs, cap,
         seed, plain, inside, blocked, target, abs_importance=False):
    """Raw signed influence draws. Optionally rejection-sample |influence|."""
    if seed >= 0:
        np.random.seed(seed)
    side = 2*k + 1
    origin = k * (side + 1)
    a = np.empty(k + 1, np.int64)
    b = np.empty_like(a)
    a_tau = np.zeros(side*side)
    b_tau = np.zeros_like(a_tau)
    touched = np.empty(2*k + 2, np.int64)
    signed = np.zeros(target) if not abs_importance else np.empty(0)
    phases = np.zeros(target, np.int8) if not abs_importance else np.empty(0, np.int8)
    used = 0
    valid = 0
    proposals = 0
    positive = 0
    decay = np.zeros(3)
    counts = np.zeros(3, np.int64)
    for it in range(cap):
        proposals += 1
        if plain:
            n = np.random.poisson(4*t)
            m = np.random.poisson(4*t)
            if n > k or m > k or (n + m) % 2 != 0:
                used += 1
                continue
            walk_free(n, side, a, origin)
            walk_free(m, side, b, origin)
            if a[n] != b[m]:
                used += 1
                continue
            x = a[n] // side - k
            y = a[n] - origin - x*side
            if (max(abs(x), abs(y)) <= radius) != inside:
                used += 1
                continue
        else:
            e = np.searchsorted(endpoint_cdf, np.random.random(), side="right")
            endpoints = hop_cdfs[e]
            n = np.searchsorted(endpoints, np.random.random(), side="right")
            m = np.searchsorted(endpoints, np.random.random(), side="right")
            u, v = coordinates[e]
            walk_bridge(n, u, v, side, a, origin)
            walk_bridge(m, u, v, side, b, origin)
            if blocked and small_support(a, n, b, m):
                continue
        valid += 1
        val, overlap, size = influence(a, n, b, m, 0.5*w*t, a_tau, b_tau, touched)
        phase = 1 if ((n - m) % 4) == 0 else -1
        if abs_importance:
            if np.random.random() < abs(val):
                positive += phase * val >= 0
                used += 1
        else:
            signed[used] = phase * val
            phases[used] = phase
            used += 1
            if size > 0:
                band = min(2, int(3*max(0.0, overlap)))
                decay[band] += abs(val)
                counts[band] += 1
        if used == target:
            break
    return signed[:used], phases[:used], used, valid, proposals, positive, decay, counts


def rounding_allowance(t, mass, k):
    # Conservative numerical allowance used by the benchmark; see REPORT.md.
    return max(1.0, mass) * (k + 1) ** 2 * 1e-14


def halfwidth(n, sd, bound, delta=0.01):
    """Fixed-N Hoeffding, a-priori Bernstein and empirical Bernstein halfwidths."""
    h = bound * sqrt(2 * log(2/delta) / n)
    q = log(2/delta) / n
    b = bound * (2*q/3 + sqrt(2*q + (2*q/3)**2))
    eb = sqrt(2 * sd**2 * log(4/delta) / n) + 14 * bound * log(4/delta) / (3*(n - 1))
    return h, b, eb


def evaluate(t, w, radius, n, seed, variant, region="auto", fitted_beta=None):
    start = perf_counter()
    cpu_start = process_time()
    prop = bridge_proposal(t, radius, region)
    blocked = variant in ("blocked", "blocked_center", "blocked_fitted")
    plain = variant == "poisson"
    mass = exp(8*t) if plain else (prop.residual_mass if blocked else prop.mass)
    block_ball = 4*dimer_escape(t, w) if blocked and radius == 0 else arb(0)
    if not block_ball.rad() < arb("1e-14"):
        raise RuntimeError("insufficient dimer accuracy")
    block = float(block_ball)
    sign = 1 if prop.region == "out" else -1
    if variant in ("blocked_center", "blocked_fitted"):
        # 1 - prod sinc <= sum (1-sinc), and each sinc >= -1/pi.
        span = min(1 + 1/pi, w*w*t*t/12)
        beta = 1 - span/2 if fitted_beta is None else fitted_beta
        free = free_escape(t, radius)
        if radius == 0:
            free -= 4*dimer_escape(t, 0)
        base = block + beta * float(free)
        envelope = mass * max(1-beta, beta-1+span)
        tail = (1 + beta) * prop.tail
    else:
        # With inside sampling, subtract the exact >=1-site block from unity.
        base = block if blocked or prop.region == "out" else 1.0
        beta = 0.0
        envelope = mass
        tail = prop.tail

    seen = proposals = valid = 0
    decay = np.zeros(3)
    counts = np.zeros(3, dtype=int)
    mean = np.zeros(2)
    sums_of_squares = np.zeros(2)
    sum_abs = 0.0
    while seen < n:
        batch_n = min(n - seen, 500_000)
        sample_cap = 64*batch_n if blocked else batch_n
        batch = draw(t, w, radius, prop.cutoff, prop.endpoint_cdf, prop.coordinates,
                     prop.hop_cdfs, sample_cap, seed if seen == 0 else -1, plain,
                     prop.region == "in", blocked, batch_n)
        raw, phases, used, accepted, tried, _, batch_decay, batch_counts = batch
        if used != batch_n:
            raise RuntimeError("rejection pool exhausted")
        samples = np.stack((raw, raw - beta*phases))
        batch_mean = samples.mean(axis=1)
        diff = batch_mean - mean
        sums_of_squares += batch_n * samples.var(axis=1) + diff**2 * (seen*batch_n/(seen+batch_n))
        mean += diff * batch_n/(seen+batch_n)
        sum_abs += np.abs(raw).sum()
        proposals += tried
        valid += accepted
        decay += batch_decay
        counts += batch_counts
        seen += batch_n

    estimate = base + sign*mass*mean[1]
    raw_sd, sd = mass * np.sqrt(sums_of_squares / (n - 1))
    allowance = tail + rounding_allowance(t, mass, prop.cutoff)
    h, b, eb = halfwidth(n, sd, envelope)
    raw_abs = sum_abs/n
    return dict(estimate=estimate, sd=sd, envelope=envelope, h=h+allowance, b=b+allowance,
                eb=eb+allowance, allowance=allowance, mass=mass, wall=perf_counter()-start,
                cpu=process_time()-cpu_start,
                absmean=raw_abs, sign=mean[0]/raw_abs if raw_abs else float("nan"),
                rawsd=raw_sd, rawmean=mass*mean[0],
                proposals=proposals, valid=valid, n=n, region=prop.region, k=prop.cutoff,
                decay=decay.tolist(), counts=counts.tolist())
