"""Paired finite-volume ED, validated finite-time intervals, and tiny tensor rules."""
import argparse
import csv
import itertools
from math import comb, factorial
from pathlib import Path
import resource
import sys
from time import perf_counter, process_time

from flint import acb, arb, ctx
import numpy as np
from scipy.linalg import eig_banded, eigh
from scipy.special import jv
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh

BENCH = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BENCH / "common"))
import anderson

ctx.prec = 100
W_GRID = (1, 2, 4, 8, 16)
R_GRID = (0, 3, 10)
L_GRID = (8, 12, 16, 24)
BOUNDARIES = ("dirichlet", "periodic")
TIMES = np.array([0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096])
GAPS = np.array([1 / 32, 1 / 256, 1 / 2048])
DELTA = arb("0.05")
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
UNIT = 2.0**-53


def upper(value):
    return float(np.nextafter(float(value.upper()), np.inf))


def lower(value):
    return float(np.nextafter(float(value.lower()), -np.inf))


def lattice(L, boundary):
    side = 2 * L + 1
    idx = np.arange(side**2).reshape(side, side)
    starts = [idx[:-1, :].ravel(), idx[:, :-1].ravel()]
    ends = [idx[1:, :].ravel(), idx[:, 1:].ravel()]
    if boundary == "periodic":
        starts.extend([idx[-1, :], idx[:, -1]])
        ends.extend([idx[0, :], idx[:, 0]])
    starts = np.concatenate(starts)
    ends = np.concatenate(ends)
    rows = np.concatenate([starts, ends])
    cols = np.concatenate([ends, starts])
    N = idx.size
    hops = csr_matrix((-np.ones(rows.size), (rows, cols)), shape=(N, N))
    H = np.array(hops.toarray(), order="F")
    distances = np.maximum(abs(np.arange(side) - L)[:, None], abs(np.arange(side) - L))
    boxes = [distances.ravel() <= R for R in R_GRID]
    return H, hops, boxes


def band_matrix(hops, L, boundary):
    side = 2 * L + 1
    coordinate = np.arange(side)
    if boundary == "periodic":
        # Fold the cyclic ordering so neighbouring indices differ by at most two.
        coordinate = np.r_[coordinate[::2], coordinate[1::2][::-1]]
    ranking = (coordinate[:, None] * side + coordinate).ravel()
    graph = hops.tocoo()
    a, b = ranking[graph.row], ranking[graph.col]
    below = a > b
    band = np.zeros((int(np.max(a - b)) + 1, len(ranking)), order="F")
    band[a[below] - b[below], b[below]] = graph.data[below]
    return band, ranking


def diagonalize(H, potential, band_setup):
    N = len(potential)
    if band_setup is None:
        H.flat[::N + 1] = potential
        return eigh(H, driver="evd", overwrite_a=False, check_finite=False)
    band, ranks = band_setup
    band[0, ranks] = potential
    E, eigenvectors = eig_banded(band, lower=True, check_finite=False)
    return E, eigenvectors[ranks, :]


def phases(eigenvalues, times):
    """Fixed dyadic reduction, Taylor degree 18, then 17 complex squarings."""
    scaled = -1j * np.multiply.outer(eigenvalues, times) * 2.0**-17
    if np.max(np.abs(scaled.imag)) > 0.5:
        raise ValueError("Phase argument outside certified domain")
    phase = np.ones_like(scaled)
    for k in range(18, 0, -1):
        phase = 1.0 + (scaled / k) * phase
    for _ in range(17):
        phase *= phase
    return phase


def finite_values(H, hops, boxes, potential, W, band_setup=None):
    N = len(potential)
    E, U = diagonalize(H, potential, band_setup)
    initial = U[N // 2, :].copy()
    norm_initial = np.linalg.norm(initial)
    norm_U = np.linalg.norm(U)
    if norm_U > 1.5 * np.sqrt(N) or norm_initial > 1.5:
        raise ArithmeticError("Unexpected spectral reconstruction norm")
    defect = hops @ U
    defect += potential[:, None] * U
    defect -= U * E
    # Frob-norm operation error for at most 4 neighbours, diagonal and eigenvalue term.
    residual = np.linalg.norm(defect) * (1 + 4 * N * N * UNIT)
    residual += 64 * UNIT * (4 + W / 2 + np.max(abs(E))) * (2 * np.sqrt(N))
    initial_error = U @ initial
    initial_error[N // 2] -= 1
    initial_error = np.linalg.norm(initial_error) * (1 + 4 * N * UNIT)
    initial_error += 64 * N * UNIT * (2 * np.sqrt(N)) * 2

    time_coeff = initial[:, None] * phases(E, TIMES)
    amplitudes = U @ time_coeff.real.copy() + 1j * (U @ time_coeff.imag.copy())
    propagated_norm_sq = np.sum(abs(amplitudes)**2, axis=0)
    if np.max(propagated_norm_sq) > 2:
        raise ArithmeticError("Unexpected propagated norm")
    # Phase error of 2.5e-9 in complex modulus, plus two real BLAS products.
    matrix_error = (2.5e-9 + 64 * N * UNIT) * (2 * np.sqrt(N)) * 2
    amp_error = initial_error + TIMES * (2 * residual + 1e-13) + matrix_error
    # Accounting for probability accumulation and mean below, all in binary64.
    numeric = (2 + amp_error) * amp_error + 256 * N * UNIT

    weights = initial**2
    values = np.empty((len(R_GRID), len(TIMES) + 1))
    values.fill(np.nan)
    for i, mask in enumerate(boxes):
        if not np.all(mask):
            values[i, :-1] = np.clip(np.sum(abs(amplitudes[~mask])**2, axis=0), 0, 1)
            values[i, -1] = np.clip(weights @ np.sum(U[~mask, :]**2, axis=0), 0, 1)
    cumulative = np.r_[0.0, np.cumsum(weights)]
    indices = np.arange(N)
    gap_masses = [2 * (weights @ (cumulative[np.searchsorted(E, E + gap, side="right")]
                                  - cumulative[indices + 1])) for gap in GAPS]
    return values, numeric, gap_masses


def run_group(W, L, boundary, n_samples, solver, resume):
    path = Path(f"samples_W{W}_L{L}_{boundary}.npz")
    values, errors, gaps = [], [], []
    previous_wall = previous_cpu = 0.0
    rss = 0
    if resume and path.exists():
        with np.load(path) as saved:
            values, errors, gaps = [list(saved[key]) for key in ("values", "errors", "gaps")]
            previous_wall = float(saved["wall"])
            previous_cpu = float(saved["cpu"]) if "cpu" in saved else previous_wall
            rss = int(saved["rss_kib"]) if "rss_kib" in saved else 0
            saved_solver = str(saved["solver"]) if "solver" in saved else "dense"
        if len(values) == n_samples and saved_solver == solver:
            return True
        if len(values) > n_samples or saved_solver != solver:
            raise ValueError(f"{path} has incompatible draws or solver. Run without --resume.")

    H, hops, boxes = lattice(L, boundary)
    band_setup = band_matrix(hops, L, boundary) if solver == "banded" else None
    largest = L_GRID[-1]
    crop = slice(largest - L, largest + L + 1)
    rng = np.random.default_rng(20261204 + W)
    for _ in values:
        rng.random((2 * largest + 1, 2 * largest + 1))
    started = perf_counter()
    cpu_start = process_time()
    for sample_index in range(len(values), n_samples):
        full = W * (rng.random((2 * largest + 1, 2 * largest + 1)) - 0.5)
        v = full[crop, crop].ravel()
        value, error, gap = finite_values(H, hops, boxes, v, W, band_setup)
        values.append(value)
        errors.append(error)
        gaps.append(gap)
        elapsed = perf_counter() - started
        cpu = previous_cpu + process_time() - cpu_start
        rss = max(rss, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        complete = sample_index + 1 == n_samples
        time_limit = elapsed >= 510
        if sample_index == 0 or complete or time_limit or (sample_index + 1) % 8 == 0:
            with path.with_suffix(".npz.tmp").open("wb") as checkpoint:
                np.savez_compressed(checkpoint, values=values, errors=errors,
                                    gaps=gaps, wall=previous_wall + elapsed,
                                    cpu=cpu, rss_kib=rss, solver=solver)
            path.with_suffix(".npz.tmp").replace(path)
        if L == max(L_GRID) and (sample_index + 1) % 8 == 0:
            print(f"W={W} L={L} {boundary}: {sample_index + 1}/{n_samples} draws", flush=True)
        if time_limit or complete:
            break
    n = len(values)
    print(f"W={W:2} L={L:2} {boundary:9} n={n:4} {previous_wall+elapsed:8.3f}s wall, "
          f"{cpu:8.3f}s CPU, {rss/1024:.1f} MiB ({solver})", flush=True)
    return n == n_samples


def spatial_bound(L, R, t, boundary):
    """Upper bound on the norm of the difference restricted to the box."""
    distance = 2 * L + 1 - R
    if boundary == "periodic":
        distance -= 1
    if distance <= 2 * t:
        return arb(2)
    mu = arb(float(np.arccosh(distance / (2 * t))))
    t = arb(float(t))
    common = 4 * t * (2 * t * mu.sinh() - distance * mu).exp()
    if boundary == "periodic":
        common *= 1 + (-mu).exp()
    return common


def spectral_bound(W, L, R, t, boundary):
    """Chebyshev tail by the exponential Fourier coefficient bound."""
    k = 2 * L + 2 - R
    if boundary == "periodic":
        k -= 1
    z = (4 + W / 2) * t
    if k <= z:
        return arb(2)
    mu = arb(float(np.arccosh(k / z)))
    return 4 * (arb(float(z)) * mu.sinh() - k * mu).exp() / (1 - (-mu).exp())


def locality(W, L, R, t, boundary):
    return min(2, upper(spatial_bound(L, R, t, boundary)),
               upper(spectral_bound(W, L, R, t, boundary)))


def escape_cap(R, t):
    """Short-time range from exponential coordinate weights."""
    d = R + 1
    if d <= 2 * t:
        return 1
    mu = arb(float(np.arccosh(d / (2 * t))))
    return min(1, upper(4 * (4 * arb(float(t)) * mu.sinh() - 2 * d * mu).exp()))


def chernoff_endpoint(sample, threshold, upper_side):
    """Invert the bounded-variable Chernoff tail on the requested side."""
    if upper_side:
        edge, center = 1.0, sample
    else:
        edge, center = 0.0, sample
    p = arb(sample)
    for _ in range(48):
        midpoint = (edge + center) / 2
        if midpoint in (edge, center):
            break
        q = arb(midpoint)
        divergence = arb(0)
        if sample > 0:
            divergence += p * (p / q).log()
        if sample < 1:
            divergence += (1 - p) * ((1 - p) / (1 - q)).log()
        # Move the exterior endpoint only after proving divergence > threshold.
        if divergence > threshold:
            edge = midpoint
        else:
            center = midpoint
    return arb(edge)


def confidence(p, n, numeric, b, cap):
    # The mean of rounded samples receives a separate 1e-12 guard (n <= 1500).
    guard = arb(float(numeric)) + arb("1e-12")
    cap = arb(float(cap))
    center = arb(float(p))
    p_lo = max(0.0, lower((center - guard) / cap))
    p_hi = min(1.0, upper((center + guard) / cap))
    threshold = (2 / DELTA).log() / n
    esc_lo = cap * chernoff_endpoint(p_lo, threshold, upper_side=False)
    esc_hi = cap * chernoff_endpoint(p_hi, threshold, upper_side=True)
    pin_lo = max(0, lower(1 - esc_hi))
    pin_hi = min(1, upper(1 - esc_lo))
    lo_amp = arb(pin_lo).sqrt() - arb(float(b))
    hi_amp = arb(pin_hi).sqrt() + arb(float(b))
    lo = 0 if upper(hi_amp) >= 1 else max(0, lower(1 - hi_amp**2))
    hi = 1 if lower(lo_amp) <= 0 else min(1, upper(1 - lo_amp**2))
    return lo, hi


def validation():
    started = perf_counter()
    L = 16
    times = np.array([0.25, 0.5, 1, 2, 4])
    H, hops, boxes = lattice(L, "dirichlet")
    p, e, _ = finite_values(H, hops, boxes, np.zeros(len(H)), 0)
    errs = []
    for i, R in enumerate(R_GRID):
        exact = 1 - np.sum(jv(np.arange(-R, R + 1)[:, None], 2 * times)**2, axis=0)**2
        errs.append(np.max(abs(exact - p[i, :len(times)])))
    W = 4
    rng = np.random.default_rng(815)
    L = 12
    H, hops, boxes = lattice(L, "dirichlet")
    K = 72
    cheb_L = 40
    errors = []
    for _ in range(8):
        v = anderson.sample_potential((2 * cheb_L + 1, 2 * cheb_L + 1), W, rng)
        crop = slice(cheb_L - L, cheb_L + L + 1)
        p, _, _ = finite_values(H, hops, boxes, v[crop, crop].ravel(), W)
        for i, R in enumerate((0, 3)):
            M = anderson.cheb_box_moments(v, anderson.initial_state(R, "A"), R, K, 6)
            cheb = 1 - anderson.pin_from_moments(M, times[:-1], 6)
            errors.append(np.max(abs(cheb - p[i, :len(cheb)])))
    checks = []
    rng = np.random.default_rng(815)
    L = 8
    H, hops, boxes = lattice(L, "dirichlet")
    for _ in range(4):
        v = anderson.sample_potential((2 * L + 1, 2 * L + 1), W, rng)
        p, _, _ = finite_values(H, hops, boxes, v.ravel(), W)
        checks.append(p[:2, -1])
    plateaux = np.column_stack([
        anderson.pinf_ed_samples(W, R, "A", L, 4, seed=815) for R in (0, 3)
    ])
    diagonal_error = np.max(abs(np.asarray(checks) - plateaux))
    assert diagonal_error < 1e-9, diagonal_error
    print(f"W=4 shared Dirichlet diagonal-ensemble check max error {diagonal_error:.3g}")
    assert max(errs) < 1e-7 and max(errors) < 1e-7
    print(f"W=0 Bessel per R max abs errors {errs}; W=4 paired Chebyshev max {max(errors):.3g}")
    print(f"Numerical allowance maximum at t<=4 in free check {max(e[:len(times)]):.3g}")
    print(f"Validation wall {perf_counter() - started:.3f}s")


def legendre(order):
    z = arb(0)
    if order == 2:
        x = (1 / arb(3)).sqrt()
        return [(-x, arb("0.5")), (x, arb("0.5"))]
    if order == 3:
        x = (arb(3) / 5).sqrt()
        return [(-x, arb(5) / 18), (z, arb(4) / 9), (x, arb(5) / 18)]
    if order == 4:
        r = (arb(6) / 5).sqrt()
        x_inner = ((3 - 2 * r) / 7).sqrt()
        x_outer = ((3 + 2 * r) / 7).sqrt()
        w_inner = (18 + arb(30).sqrt()) / 72
        w_outer = (18 - arb(30).sqrt()) / 72
        return [(-x_outer, w_outer), (-x_inner, w_inner),
                (x_inner, w_inner), (x_outer, w_outer)]
    raise ValueError("Order must be 2, 3 or 4")


def diamond(radius):
    sites = [(0, 0)] + [(x, y) for x in range(-radius, radius + 1)
                       for y in range(-radius, radius + 1) if 0 < abs(x) + abs(y) <= radius]
    neighbors = tuple(tuple(j for j, (u, v) in enumerate(sites) if abs(x-u) + abs(y-v) == 1)
                      for x, y in sites)
    adjacency = np.zeros((len(sites), len(sites)))
    for i, nbs in enumerate(neighbors):
        adjacency[i, list(nbs)] = -1
    return adjacency, neighbors, sites


def tiny_configurations(radius, sites, order):
    """Enumerate all tuples and reuse identical radius-two return probabilities."""
    tuples = itertools.product(range(order), repeat=len(sites))
    if radius == 1:
        for config in tuples:
            yield config, 1
        return

    if order != 2:
        raise ValueError("Radius two uses a symmetric two-node rule")
    site_index = {site: j for j, site in enumerate(sites)}
    permutations = []
    for transpose, x_sign, y_sign in itertools.product((False, True), (1, -1), (1, -1)):
        transformed = [(x_sign * (y if transpose else x), y_sign * (x if transpose else y))
                       for x, y in sites]
        permutations.append(tuple(site_index[site] for site in transformed))
    seen = set()
    for config in tuples:
        if config in seen:
            continue
        orbit = {tuple(config[j] ^ flip for j in permutation)
                 for permutation in permutations for flip in (0, 1)}
        seen.update(orbit)
        yield config, len(orbit)


def tiny_node(site_potentials, t, adjacency, neighbors, norm_cap):
    matrix = adjacency + np.diag([float(v) for v in site_potentials])
    E, U = eigh(matrix, check_finite=False)
    estimate = 1 - abs((U[0, :]**2) @ np.exp(-1j * float(t) * E))**2

    degree = 48
    term = [acb(1)] + [acb(0)] * (len(neighbors) - 1)
    center = term[0]
    for k in range(1, degree + 1):
        coefficient = acb(0, -t / k)
        term = [
            coefficient * (v * a - sum(term[j] for j in nbs))
            for v, a, nbs in zip(site_potentials, term, neighbors)
        ]
        center += term[0]
    z = t * norm_cap
    tail = z**(degree + 1) / factorial(degree + 1)
    enclosed = center + acb(arb(0, tail.upper()), arb(0, tail.upper()))
    real, imag = enclosed.real, enclosed.imag
    probability = 1 - real * real - imag * imag
    if not probability.is_finite():
        raise ArithmeticError(f"Nonfinite Arb probability for {site_potentials} at t={t}")
    return estimate, probability


def tiny_boundary(t, neighbors):
    """Difference of the infinite and finite closed-walk series."""
    M = 14
    error = arb(0)
    counts = [1] + [0] * (len(neighbors) - 1)
    for k in range(1, 2 * M + 1):
        counts = [sum(counts[j] for j in nbs) for nbs in neighbors]
        if k % 2 == 0:
            omitted = comb(k, k // 2)**2 - counts[0]
            error += omitted * t**k / factorial(k)
    k = 2 * M + 2
    error += (4 * t)**k / factorial(k) / (1 - (4 * t)**2 / ((k + 1) * (k + 2)))
    return 2 * error


def tiny_row(radius, dist, W, order, time):
    started = perf_counter()
    adjacency, neighbors, sites = diamond(radius)
    n_sites = len(neighbors)
    t = arb(time)
    estimate = 0.0
    enclosure = arb(0)
    if dist == "uniform":
        rule = legendre(order)
        diagonal = arb(W) / 2
        monic = (arb(2**order) / comb(2 * order, order))**2 / (2 * order + 1)
        quadrature = n_sites * monic * (diagonal * t)**(2 * order) / factorial(2 * order)
    else:
        rule = [(arb(-1), arb("0.5")), (arb(1), arb("0.5"))]
        diagonal = W / (2 * arb(3).sqrt())
        quadrature = arb(0)
    norm_cap = arb(4) + arb(W) / 2
    n_evaluations = 0
    n_enumerated = 0
    for indices, multiplicity in tiny_configurations(radius, sites, order):
        configuration = [rule[j] for j in indices]
        potential = [node * diagonal for node, _ in configuration]
        weight = arb(multiplicity)
        for _, w in configuration:
            weight *= w
        n_evaluations += 1
        n_enumerated += multiplicity
        numerical, validated = tiny_node(potential, t, adjacency, neighbors, norm_cap)
        estimate += float(weight) * numerical
        enclosure += weight * validated
    if n_enumerated != order**n_sites:
        raise ArithmeticError("Incomplete tensor rule")
    boundary = tiny_boundary(t, neighbors)
    error = upper(boundary + quadrature)
    lo = max(0, lower(enclosure - error))
    hi = min(1, upper(enclosure + error))
    domain = "star" if radius == 1 else "diamond2"
    rule_name = f"GL{order}" if dist == "uniform" else "exhaustive"
    return ["M02_ed", f"{domain}_{rule_name}", dist, W, 0, "A", f"{time:g}", estimate,
            lo, hi, "rigorous", perf_counter() - started,
            f"nodes={n_enumerated};evaluated={n_evaluations};boundary={upper(boundary):.8g};"
            f"quadrature={upper(quadrature):.8g};"
            f"ED_minus_Arb={estimate - float(enclosure):.3g}"]


def tiny(radius):
    if radius == 1:
        configs = []
        for dist, W, orders in (("uniform", 1, (2, 3, 4)), ("uniform", 8, (2, 3, 4)),
                                ("uniform", 16, (2, 3, 4)), ("bernoulli", 8, (2,)),
                                ("bernoulli", 16, (2,))):
            configs.extend((dist, W, order, t) for order, t in
                           itertools.product(orders, (0.25, 0.5, 1.0)))
    else:
        configs = [("uniform", 1, 2, 0.5), ("uniform", 2, 2, 0.5),
                   ("bernoulli", 8, 2, 0.5)]
    with open(f"tiny_radius{radius}.csv", "w", newline="") as output:
        writer = csv.writer(output)
        for args in configs:
            row = tiny_row(radius, *args)
            writer.writerow(row)
            output.flush()
            print(f"{row[1]} {row[2]} W={row[3]} t={row[6]} in {row[11]:.2f}s")


def partial():
    fields = ["W", "variant", "k", "captured", "missing_norm", "max_error_t_le_256_R0", "wall_s"]
    with open("partial.csv", "w", newline="") as output:
        writer = csv.DictWriter(output, fields)
        writer.writeheader()
        for W in W_GRID:
            L = 24
            H, hops, _ = lattice(L, "dirichlet")
            rng = np.random.default_rng(815 + W)
            v = anderson.sample_potential(len(H), W, rng)
            H.flat[::len(H) + 1] = v
            center = len(H) // 2
            start = perf_counter()
            E, U = eigh(H, driver="evd", check_finite=False)
            wall = perf_counter() - start
            times = TIMES[TIMES <= 256]
            center_weights = U[center, :]**2
            full = 1 - abs(center_weights @ phases(E, times))**2
            for variant, k in (("full", len(H)), ("bottom", 32), ("center_shift", 32),
                               ("top", 32), ("best_overlap", 32), ("best_overlap", 128)):
                if variant == "full":
                    vals, weights = E, center_weights
                elif variant == "best_overlap":
                    indices = np.argpartition(center_weights, -k)[-k:]
                    vals, weights = E[indices], center_weights[indices]
                else:
                    sparse = hops.copy()
                    sparse.setdiag(v)
                    start = perf_counter()
                    v0 = rng.standard_normal(len(H))
                    if variant == "center_shift":
                        vals, vecs = eigsh(sparse, k=k, sigma=0, v0=v0, tol=1e-10)
                    else:
                        which = "SA" if variant == "bottom" else "LA"
                        vals, vecs = eigsh(sparse, k=k, which=which, v0=v0, tol=1e-10)
                    wall = perf_counter() - start
                    weights = vecs[center, :]**2
                captured = weights.sum()
                error = np.max(abs((1 - abs(weights @ phases(vals, times))**2) - full))
                writer.writerow(dict(zip(fields, (W, variant, k, captured,
                                                   np.sqrt(max(0, 1 - captured)), error,
                                                   wall if variant != "best_overlap" else ""))))


def summarize():
    rows = []
    stats = {}
    files = sorted(Path(".").glob("samples_W*_L*_*.npz"))
    for path in files:
        _, w, l, boundary = path.stem.split("_")
        W, L = int(w[1:]), int(l[1:])
        with np.load(path) as run:
            data, error, gaps, wall = [run[key] for key in ("values", "errors", "gaps", "wall")]
        stats[(W, L, boundary)] = (data, error, gaps, float(wall))
        n = len(data)
        for i, R in enumerate(R_GRID):
            if R >= L:
                continue
            for j, t in enumerate([*TIMES, np.inf]):
                if t > 256 and t != np.inf:
                    continue
                sample = data[:, i, j]
                if np.isfinite(t):
                    cap = escape_cap(R, t)
                    sample = np.minimum(sample, cap)
                    p = min(cap, sample.mean())
                    stderr = sample.std(ddof=1) / np.sqrt(n)
                    b = locality(W, L, R, t, boundary)
                    lo, hi = confidence(p, n, np.max(error[:, j]), b, cap)
                    hi = min(hi, cap)
                    kind = "rigorous-probabilistic"
                    notes = (f"n={n};delta=0.05_pointwise;Chernoff_KL;se={stderr:.6g};"
                             f"locality_p<={min(1, 2*b):.17g};num<={max(error[:,j]):.17g};range<={cap:.17g}")
                else:
                    p = sample.mean()
                    stderr = sample.std(ddof=1) / np.sqrt(n)
                    lo = hi = ""
                    kind = "none"
                    notes = f"n={n};se={stderr:.6g};finite_domain_diagonal_ensemble"
                rows.append(["M02_ed", f"ED_L{L}_{boundary}", "uniform", W, R, "A",
                             f"{t:g}", p, lo, hi, kind, float(wall), notes])
    for tiny_path in sorted(Path(".").glob("tiny_radius*.csv")):
        with open(tiny_path, newline="") as tiny_results:
            rows.extend(csv.reader(tiny_results))
    with open("results.csv", "w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(HEADER)
        writer.writerows(rows)

    with open("diagnostics.csv", "w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["test", "W", "L", "boundary", "R", "x", "n", "value", "se"])
        for (W, L, boundary), (data, _, gaps, wall) in sorted(stats.items()):
            n = len(data)
            writer.writerow(["seconds_per_ED", W, L, boundary, "", "", n, wall/n, ""])
            for i, gap in enumerate(GAPS):
                stat_row(writer, ["gap_mass", W, L, boundary, 0, gap], gaps[:, i])
            for i, R in enumerate(R_GRID):
                if R >= L:
                    continue
                for j, t in enumerate(TIMES):
                    stat_row(writer, ["time_minus_plateau", W, L, boundary, R, t],
                             data[:, i, j] - data[:, i, -1])
                for other_L, other_boundary in ((L, "dirichlet"), (L_GRID[-1], boundary)):
                    if (L, boundary) == (other_L, other_boundary):
                        continue
                    key = (W, other_L, other_boundary)
                    if key not in stats:
                        continue
                    other = stats[key][0]
                    paired_n = min(n, len(other))
                    for j, t in enumerate([*TIMES, np.inf]):
                        stat_row(writer, [f"minus_L{other_L}_{other_boundary}", W, L,
                                          boundary, R, t], data[:paired_n, i, j]
                                 - other[:paired_n, i, j])


def stat_row(writer, prefix, sample):
    n = len(sample)
    writer.writerow([*prefix, n, np.mean(sample), np.std(sample, ddof=1) / np.sqrt(n)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("group", "validate", "tiny", "partial", "summarize", "pilot"))
    parser.add_argument("--W", type=int, nargs="+", default=W_GRID)
    parser.add_argument("--L", type=int, nargs="+", default=L_GRID)
    parser.add_argument("--boundary", nargs="+", choices=BOUNDARIES, default=BOUNDARIES)
    parser.add_argument("--samples", type=int, default=64)
    parser.add_argument("--solver", choices=("dense", "banded"), default="dense")
    parser.add_argument("--radius", type=int, choices=(1, 2), default=1)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    if args.mode == "group":
        if not 2 <= args.samples <= 1500 or not set(args.W) <= set(W_GRID) or not set(args.L) <= set(L_GRID):
            parser.error("Use 2 to 1500 draws and the fixed W and L grids")
        for L, W, boundary in itertools.product(args.L, args.W, args.boundary):
            if not run_group(W, L, boundary, args.samples, args.solver, args.resume):
                raise SystemExit(75)
    elif args.mode == "pilot":
        for L, boundary in itertools.product(args.L, args.boundary):
            H, hops, boxes = lattice(L, boundary)
            potential = np.random.default_rng(815).uniform(-4, 4, len(H))
            computed = []
            for solver in ("dense", "banded"):
                band_setup = band_matrix(hops, L, boundary) if solver == "banded" else None
                start = perf_counter()
                cpu_start = process_time()
                values, errors, _ = finite_values(H, hops, boxes, potential, 8, band_setup)
                computed.append(values)
                print(f"L={L} {boundary} {solver} N={len(H)} single ED with certification "
                      f"{perf_counter()-start:.4f}s wall, {process_time()-cpu_start:.4f}s CPU")
            difference = np.nanmax(abs(computed[0] - computed[1]))
            assert difference < 2e-8, difference
            print(f"Maximum cross-solver difference {difference:.3g}")
    elif args.mode == "tiny":
        tiny(args.radius)
    elif args.mode == "validate":
        validation()
    elif args.mode == "partial":
        partial()
    else:
        summarize()


if __name__ == "__main__":
    main()
