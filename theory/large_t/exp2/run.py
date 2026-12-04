"""Exact-spectrum Gaussian escape experiment with atomic, restartable blocks."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import ctypes
from functools import lru_cache
from itertools import zip_longest
from math import comb
import os
from pathlib import Path
import tempfile
import time

# Set these before importing the numerical libraries.
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
LOG_TIME = np.r_[np.arange(-6., 0., .1), np.arange(0., 15., .10),
                 np.arange(15., 29.01, .25)]
TIMES = np.exp(LOG_TIME)
NT = len(TIMES)
# The ordinary run needs full resolution around its crossings but not in the
# early-time and dephased tails. The common array layout retains node indices.
PLAIN_INDEX = np.r_[np.arange(0, 40, 4), np.arange(40, 161),
                    np.arange(164, 210, 4), np.arange(210, NT, 3), NT-1]
PLAIN_INDEX = np.unique(PLAIN_INDEX)

# Fraction grid plus inverse minimum gap, evaluated as a separate exact node.
NVALUES = NT + 5
MASTER = 103
SEED = 70251416
# sigma, primary side, paired side, max d, default primary and paired fields per stratum
CELLS = {
    "s2309": (2.309, 81, 65, 26, 40, 16),
    "s4": (4., 43, 53, 17, 256, 64),
    "s6": (6., 33, 41, 12, 512, 96),
    "s12": (12., 23, 29, 9, 640, 192),
    "s24": (24., 21, 27, 8, 896, 256),
}
STRONG_PLAIN = {"s12": 1536, "s24": 2048}


@lru_cache
def library():
    lib = ctypes.CDLL(str(RAW / "window.so"))
    ptr = ctypes.c_void_p
    lib.windows.argtypes = [ctypes.c_int, ctypes.c_int] + [ptr] * 5
    lib.windows.restype = ctypes.c_int
    lib.kernel_tile.argtypes = [ctypes.c_int, ctypes.c_int] + [ptr] * 3
    lib.kernel_tile.restype = None
    return lib


@lru_cache
def patch(side):
    indices = np.arange(side * side).reshape(side, side)
    template = np.zeros((side * side,) * 2, order="F")
    for first, last in ((indices[:, :-1], indices[:, 1:]), (indices[:-1, :], indices[1:, :])):
        template[first, last] = template[last, first] = -1
    return template


def diagonalize(field):
    matrix = patch(field.shape[0]).copy(order="F")
    matrix.flat[::matrix.shape[0] + 1] = field.ravel()
    e, u = eigh(matrix, check_finite=False, overwrite_a=True, driver="evd")
    if np.min(np.diff(e)) <= 0:
        raise ArithmeticError("Unresolved eigenspectrum")
    return e, u


def get_times(e):
    gap = np.min(np.diff(e))
    phase_limit = .02 / (8 * np.finfo(float).eps * max(1, np.max(np.abs(e))))
    return np.r_[TIMES, min(1 / gap, phase_limit)], gap, phase_limit


def site_windows(e, marks, roundoff_prune=True):
    marks = np.ascontiguousarray(marks)
    clock, gap, phase = get_times(e)
    lost, integral = 0., 0.
    if roundoff_prune:
        ordered = np.argsort(abs(marks))
        cumulative = np.cumsum(abs(marks[ordered]))
        # The omitted *signed* cross terms have an absolute sum at most
        # 2 ||omitted marks||_1 ||all marks||_1. Limit this to roundoff scale.
        mass = marks @ marks
        allowed = 4e-15 * mass / max(2 * cumulative[-1], 1e-300)
        n_skip = np.searchsorted(cumulative, allowed, side="right")
        if n_skip and n_skip < len(e) - 1:
            discard = ordered[:n_skip]
            keep = np.ones(len(e), dtype=bool)
            keep[discard] = False
            lost = 2 * cumulative[n_skip-1] * cumulative[-1]
            integral = marks[discard] @ marks[discard]
            e, marks = e[keep], marks[keep]
    output = np.empty(NVALUES)
    if library().windows(len(e), len(clock), e.ctypes.data, clock.ctypes.data,
                         None, marks.ctypes.data, output.ctypes.data):
        raise ArithmeticError("Nonpositive gap")
    output[:NT+2] += integral
    output[NT+2] += lost / gap
    output[NT+3] += integral
    output[NT+4] += lost
    return output, gap, phase


@lru_cache
def shells(side, dmax):
    axis = np.arange(side) - side // 2
    x, y = np.meshgrid(abs(axis), abs(axis))
    distances = [np.minimum(x, dmax), np.minimum(y, dmax),
                 np.minimum(np.maximum(x, y), dmax)]
    return [[np.flatnonzero(data.ravel() == d) for d in range(1, dmax + 1)]
            for data in distances]


def regions(e, u, side, dmax, use=None):
    """Use one unbinned time kernel per pair for both spatial observables."""
    n = len(e)
    clock, gap, phase = get_times(e)
    store = np.r_[use, NT] if use is not None else np.arange(NT+1)
    clock = clock[store]
    marks = u * u[n // 2]
    shell_marks = [[np.ascontiguousarray(marks[ids]) for ids in direction]
                   for direction in shells(side, dmax)]
    diagonal = np.sum(marks ** 2, axis=1)
    output = np.zeros((2, dmax, NVALUES))
    for j in range(dmax):
        output[0, j, NT + 1] = sum(diagonal[ids[j]].sum()
                                   for ids in shells(side, dmax)[:2]) / 4
        output[1, j, NT + 1] = diagonal[shells(side, dmax)[2][j]].sum()
    # Process a small consecutive block of lower-triangle columns.
    step = max(24, min(128, 600000 // n))
    for start in range(0, n - 1, step):
        stop = min(start + step, n - 1)
        ix, iy = np.nonzero(np.arange(start, n)[:, None] > np.arange(start, stop))
        gaps = e[ix + start] - e[iy + start]
        kernel = np.empty((len(clock) + 2, len(gaps)))
        contiguous = kernel[:len(clock)]
        library().kernel_tile(len(gaps), len(clock), gaps.ctypes.data, clock.ctypes.data,
                              contiguous.ctypes.data)
        kernel[len(clock)] = 1 / gaps
        kernel[len(clock) + 1] = 1
        weights = np.empty((len(gaps), 2 * dmax))
        for j in range(dmax):
            bx, by, bs = (direction[j] for direction in shell_marks)
            # Pairs enter Q with quarter absolute-axis multiplicity and P
            # with unit multiplicity. A further factor of two folds i>j.
            weights[:, j] = .5 * ((bx[:, start:].T @ bx[:, start:stop])
                                  + (by[:, start:].T @ by[:, start:stop]))[ix, iy]
            weights[:, dmax + j] = 2 * (bs[:, start:].T @ bs[:, start:stop])[ix, iy]
        weighted = kernel[:len(clock)] @ weights
        # The envelope sums shellwise absolute weights and so can be loose.
        abs_weights = abs(weights)
        envelope = kernel[len(clock):] @ abs_weights
        sum_rule = weights.sum(axis=0)
        output[:, :, store] += weighted.T.reshape(2, dmax, len(store))
        output[:, :, NT+2] += envelope[0].reshape(2, dmax)
        output[:, :, NT+3] += sum_rule.reshape(2, dmax)
        output[:, :, NT+4] += envelope[1].reshape(2, dmax)
    output[:, :, :NT+1] += output[:, :, NT+1, None]
    output[:, :, NT+3] += output[:, :, NT+1]
    if use is not None:
        output[:, :, np.setdiff1d(np.arange(NT), use)] = np.nan
    return output[:, ::-1].cumsum(axis=1)[:, ::-1], gap, phase


def normal_pdf(x, sigma):
    return np.exp(-.5 * (x / sigma) ** 2) / (np.sqrt(2 * np.pi) * sigma)


def cauchy_pdf(x, centers, scales):
    return scales / (np.pi * ((x - centers) ** 2 + scales ** 2))


def resonance(field, r, k, tuning):
    """Tune one endpoint around Schur-complement centers from its cavity."""
    side = len(field)
    n = side * side
    launch = n // 2
    land = launch + r + k * side
    active = np.arange(n) != land
    neighbors = patch(side)[land, active] != 0
    matrix = np.asfortranarray(patch(side)[np.ix_(active, active)])
    matrix.flat[::n] = field.ravel()[active]
    e, u = eigh(matrix, check_finite=False, overwrite_a=True, driver="evd")
    links = u[neighbors].sum(axis=0)
    score = u[launch - (land < launch)] ** 2 * np.abs(links)
    selected = np.argsort(score)[-8:]
    scale = np.maximum(abs(links[selected]), 2e-13)
    gaps = e[None, :] - e[selected, None]
    gaps[np.arange(len(selected)), selected] = np.inf
    centers = e[selected] + (links ** 2 / gaps).sum(axis=1)
    pmf = score[selected] / score[selected].sum()
    widths = np.array([1.2, 8., 48.])
    width_mass = np.array([.65, .25, .10])
    sigma, uniform, component, breadth, normal, cauchy = tuning
    if uniform < .08:
        value = normal * sigma
    else:
        j = np.searchsorted(np.cumsum(pmf), component)
        b = np.searchsorted(np.cumsum(width_mass), breadth)
        value = centers[j] + widths[b] * scale[j] * cauchy
    pdf = normal_pdf(value, sigma)
    tilt_pdf = np.sum((pmf[:, None] * width_mass) *
                      cauchy_pdf(value, centers[:, None], scale[:, None] * widths))
    return value, pdf / (.08 * pdf + .92 * tilt_pdf)


def crop(field, side):
    offset = (MASTER - side) // 2
    return field[offset:offset+side, offset:offset+side]


def orbit_probabilities(r):
    probs = np.exp(-.85 * np.arange(r + 1))
    return probs / probs.sum()



def geodesic_weight(field, r, k, sigma):
    """Marginalize the interior tilt over all monotone paths to the orbit."""
    center = len(field) // 2
    rect = field[center:center+k+1, center:center+r+1]
    launch = rect[0, 0]
    log_p = -.5 * (rect / sigma) ** 2 - np.log(np.sqrt(2*np.pi)*sigma)
    components = [np.log(.18)]
    for scale in (2., 6.):
        log_cauchy = np.log(scale / np.pi) - np.log((rect - launch)**2 + scale**2)
        tilt = np.logaddexp(np.log(.25), np.log(.75) + log_cauchy - log_p)
        tilt[0, 0] = tilt[-1, -1] = 0.
        paths = np.full(rect.shape, -np.inf)
        paths[0, 0] = 0.
        paths[0, 1:] = np.cumsum(tilt[0, 1:])
        paths[1:, 0] = np.cumsum(tilt[1:, 0])
        for y in range(1, k+1):
            for x in range(1, r+1):
                paths[y,x] = tilt[y,x] + np.logaddexp(paths[y-1,x], paths[y,x-1])
        components.append(np.log(.41) + paths[-1,-1] - np.log(comb(r+k,k)))
    return np.exp(-logsumexp(components))


def rng_for(label, method, stratum, sample):
    group = {"plain": 0, "tilt": 1, "endpoint": 2}[method]
    return np.random.default_rng(np.random.SeedSequence(
        [SEED, list(CELLS).index(label), group, stratum, sample]))

def targeted_fields(rng, sigma, dmax, stratum, radius, proposal):
    """Draw a shared pair of fields with an independently randomized geodesic."""
    if stratum == dmax + 1:
        distribution = orbit_probabilities(radius - stratum)
        r = stratum + rng.choice(len(distribution), p=distribution)
        prob_r = distribution[r - stratum]
    else:
        r, prob_r = stratum, 1.
    probs = orbit_probabilities(r)
    k = rng.choice(r + 1, p=probs)
    field = rng.normal(0, sigma, (MASTER, MASTER))
    steps = rng.permutation(np.r_[np.zeros(r, dtype=int), np.ones(k, dtype=int)])
    px, py = np.cumsum(steps == 0)[:-1], np.cumsum(steps == 1)[:-1]
    center = MASTER // 2
    idx = (center + py, center + px)
    launch = field[center, center]
    cauchy_1 = rng.standard_cauchy(len(px))
    decisions = rng.random(len(px))
    variant = rng.choice(3, p=[.18, .41, .41])
    if proposal == "endpoint":
        variant = 0
    if variant:
        replace = decisions < .75
        field[idx[0][replace], idx[1][replace]] = launch + [0., 2., 6.][variant] * cauchy_1[replace]
    weight = 1. if proposal == "endpoint" else geodesic_weight(field, r, k, sigma)
    tuning = [sigma, *rng.random(3), rng.normal(), rng.standard_cauchy()]
    return r, k, prob_r * probs[k], field, tuning, weight


def target_values(field, r, k, tuning):
    if r > len(field) // 2:
        return np.zeros(NVALUES), np.inf, np.inf, 1.
    diagonal, weight = resonance(field, r, k, tuning)
    field = field.copy()
    land = len(field) ** 2 // 2 + r + k * len(field)
    field.flat[land] = diagonal
    e, u = diagonalize(field)
    marks = u[len(e) // 2] * u[land]
    output, gap, phase = site_windows(e, marks)
    return output, gap, phase, weight



def cached_primary(label, stratum, start, count, paired):
    if not paired:
        return None
    path = RAW / f"{label}_plain_{stratum:02}_{start:06}_{count:04}_0.npz"
    if not path.exists():
        return None
    with np.load(path) as cached:
        if not np.array_equal(cached["log_time"], LOG_TIME):
            raise ValueError(f"Time grid mismatch in {path.name}")
        field = cached["fields"][:, 0]
        if "half_plane_directions" not in cached:
            field[:, 0] *= .5
        return field, cached["controls"][:, 0]

def simulate(spec):
    label, method, stratum, start, count, paired = spec
    sigma, side, cross_side, dmax, _, _ = CELLS[label]
    stem = RAW / f"{label}_{method}_{stratum:02}_{start:06}_{count:04}_{int(paired)}.npz"
    if stem.exists():
        return
    began = time.monotonic()
    fields, controls, metadata = [], [], []
    cached = cached_primary(label, stratum, start, count, paired) if method == "plain" else None
    for sample in range(start, start + count):
        rng = rng_for(label, method, stratum, sample)
        if method == "plain":
            field = rng.normal(0, sigma, (MASTER, MASTER))
            values = []
            paired_controls = []
            lengths = (side, cross_side) if paired else (side,)
            if cached is not None:
                values.append(cached[0][sample-start])
                paired_controls.append(cached[1][sample-start])
                lengths = (cross_side,)
            for length in lengths:
                e, u = diagonalize(crop(field, length))
                result, gap, phase = regions(e, u, length, dmax, PLAIN_INDEX)
                values.append(result)
                paired_controls.append((gap, phase, 1.))
            meta = (0, 0, 1., 1.)
        else:
            r, k, prob, field, tuning, path_weight = targeted_fields(
                rng, sigma, dmax, stratum, max(side, cross_side) // 2, method)
            values = []
            paired_controls = []
            for length in (side, cross_side) if paired else (side,):
                out, gap, phase, tune_weight = target_values(crop(field, length), r, k, tuning)
                values.append(out * (path_weight * tune_weight / prob))
                paired_controls.append((gap, phase, tune_weight))
            meta = (r, k, prob, path_weight)
        fields.append(values)
        controls.append(paired_controls)
        metadata.append(meta)
    with tempfile.NamedTemporaryFile(dir=RAW, prefix=stem.stem + "_", suffix=".part",
                                     delete=False) as handle:
        temp = Path(handle.name)
        np.savez(handle, fields=fields, controls=controls, meta=metadata, log_time=LOG_TIME,
                 evaluated=PLAIN_INDEX if method == "plain" else np.arange(NT),
                 half_plane_directions=4, path_denominator="marginal")
    temp.replace(stem)
    return f"{stem.name}  {time.monotonic()-began:.1f} s"


def jobs_for(label, method, count, paired, block):
    sigma, _, _, dmax, default, pair_default = CELLS[label]
    if count is None:
        count = default if method == "tilt" or sigma < 12 else STRONG_PLAIN[label]
        paired = pair_default if method != "plain" or sigma < 12 else 0
    # Pair status is part of the filename. Extend with the same pair cutoff.
    strata = range(1, dmax + 2) if method != "plain" else (0,)
    return [(label, method, s, i, min(block, end - i), has_pair)
            for i0, end, has_pair in [(0, paired, True), (paired, count, False)]
            for i in range(i0, end, block) for s in strata]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4, choices=range(1, 9))
    parser.add_argument("--block", type=int, default=8)
    parser.add_argument("--start", type=int, default=0, help="skip blocks with lower start indices")
    parser.add_argument("--strata", type=int, nargs="+", help="select only these stratum indices")
    parser.add_argument("cells", nargs="+", help="LABEL:METHOD or LABEL:METHOD:TOTAL:PAIRED")
    args = parser.parse_args()
    if os.nice(0) < 10:
        os.nice(10 - os.nice(0))
    queues = []
    for spec in args.cells:
        label, method, *counts = spec.split(":")
        if counts:
            count, paired = map(int, counts)
            if not 0 <= paired <= count:
                parser.error("paired must be between zero and total")
        else:
            count, paired = None, None
        queues.append(jobs_for(label, method, count, paired, args.block))
    jobs = (job for row in zip_longest(*queues) for job in row
            if job is not None and job[3] >= args.start
            and (args.strata is None or job[2] in args.strata))
    with ProcessPoolExecutor(args.workers) as pool:
        for result in pool.map(simulate, jobs):
            if result:
                print(result, flush=True)


if __name__ == "__main__":
    main()
