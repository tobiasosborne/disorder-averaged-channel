"""Generate matched-volume, transfer-matrix and time-dependent samples."""
import argparse
import csv
import ctypes
import functools
import json
from pathlib import Path
import sys
from time import perf_counter, process_time

import numpy as np
from scipy.linalg import eig_banded
from scipy.special import jv

from spectrum import bands, kernels, local_spectrum, I

HERE = Path(__file__).resolve().parent
BENCH = HERE.parents[1]
sys.path.insert(0, str(BENCH / "common"))
sys.path.insert(0, str(HERE.parent / "M12_sct_scaling"))
from anderson import pinf_ed_samples, sample_potential  # noqa: E402

RADII = np.array([0, 3, 10])
CALIBRATION = (16, 12, 10)
FIT_TIMES = np.array([16, 32, 64])
TIMES = np.array([8, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512,
                  768, 1024, 1536, 2048, 3072, 4096])
STAGES = {
    # (smaller half-width, larger half-width, number of independent pairs, pairs per invocation)
    16: [(0, 12, 320, 320), (12, 18, 96, 96), (18, 24, 32, 32)],
    12: [(0, 12, 160, 160), (12, 18, 40, 40), (18, 24, 12, 12), (24, 30, 4, 4)],
    10: [(0, 12, 160, 160), (12, 20, 36, 36), (20, 28, 12, 12), (28, 36, 4, 4)],
    8: [(0, 12, 192, 192), (12, 20, 40, 40), (20, 28, 16, 8), (28, 36, 8, 4),
        (36, 44, 3, 1), (44, 52, 3, 1), (52, 56, 3, 1)],
    4: [(0, 12, 80, 80), (12, 24, 16, 16), (24, 36, 5, 1)],
}
DYNAMICS = {
    # (small half-width, large half-width, number of draws, number per invocation, last t)
    4: (72, 112, 80, 20, 1024),
    8: (48, 80, 160, 40, 2048),
    16: (24, 40, 320, 80, 2048),
}
MAX_RADIUS = 10
CHAIN_ROOT = {8: 36}
CHAIN_FIELD_HALF = {8: 56}
SEED = 220826
DT = 8
TM_WIDTHS = (12, 20, 32)
TM_REPEATS = 4
TM_LENGTH = 10000
TM_BURN = 2000
TM_INTERVAL = 5
DOS_DRAWS = 32
DOS_HALF = 10

DOUBLE = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
kernels.cheb_step.argtypes = [DOUBLE, DOUBLE, DOUBLE, I, ctypes.c_double, DOUBLE, I, DOUBLE]
kernels.cheb_step.restype = None


def read_rows(path):
    with open(path, newline="") as stream:
        return list(csv.DictReader(stream))


def write_json(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n")
    temporary.replace(path)


def save(path, **arrays):
    temporary = path.with_suffix(".tmp")
    with temporary.open("wb") as stream:
        np.savez_compressed(stream, **arrays)
    temporary.replace(path)


def rng_for(*parts):
    return np.random.default_rng(np.random.SeedSequence([SEED, *parts]))


def data_path(*parts):
    folder = HERE / "data"
    folder.mkdir(exist_ok=True)
    return folder / ("_".join(str(p) for p in parts) + ".npz")


def crop(v, half):
    h = len(v)//2
    return np.ascontiguousarray(v[h-half:h+half+1, h-half:h+half+1])


@functools.lru_cache(maxsize=None)
def square_radii(half):
    positions = np.arange(-half, half+1)
    return np.maximum.outer(np.abs(positions), np.abs(positions)).ravel()


def observables(potential, radius=MAX_RADIUS, times=TIMES, driver="auto"):
    energies, u, timing = local_spectrum(potential, radius, driver)
    origin = u[len(u)//2, :]
    origin_weight = origin**2
    center = potential[len(potential)//2, len(potential)//2]
    if max(abs(origin_weight.sum()-1), abs(energies @ origin_weight-center),
           abs((energies-center)**2 @ origin_weight-4)) > 1e-8:
        raise ArithmeticError("Local spectrum failed its origin sum rules")
    site_weight = u**2 @ origin_weight
    rho = square_radii(radius)
    shell_weight = np.bincount(rho, weights=site_weight)
    plateau = 1 - np.cumsum(shell_weight)
    phases = np.exp(-1j*np.outer(energies, times))
    amplitudes = u @ (origin[:, None] * phases)
    probabilities = abs(amplitudes)**2
    time_escape = np.asarray([1-probabilities[rho <= r].sum(axis=0) for r in RADII if r <= radius])
    return plateau, time_escape, timing


def ed_job(w, hi, start, endpoint=0):
    if endpoint == 3:
        return chain_job(w, hi, start)

    lo, _, count, chunk = next(stage for stage in STAGES[w] if stage[1] == hi)
    stop = min(start+chunk, count)
    path = data_path("ed", w, lo, hi, start)
    if path.exists():
        return
    results = []
    t0, c0 = perf_counter(), process_time()
    for index in range(start, stop):
        v = sample_potential((2*hi+1, 2*hi+1), w, rng_for(1, w, hi, index))
        top = observables(v)
        bottom = observables(crop(v, lo)) if lo else (
            np.zeros_like(top[0]), np.zeros_like(top[1]), np.zeros(3)
        )
        results.append((*top, *bottom))
        print(f"ED W={w} L={lo}->{hi} draw {index+1}/{count} {sum(top[2]):.2f}s", flush=True)
    p_hi, time_hi, cpu_hi, p_lo, time_lo, cpu_lo = (np.array(value) for value in zip(*results))
    save(path, p_hi=p_hi, p_lo=p_lo, time_hi=time_hi, time_lo=time_lo,
         timing_hi=cpu_hi, timing_lo=cpu_lo, wall=perf_counter()-t0, cpu=process_time()-c0)


def chain_job(w, half, index):
    """Reuse each eigensolve across the adjacent differences of the largest chain."""
    path = data_path("chain", w, half, index)
    if path.exists():
        return
    t0, c0 = perf_counter(), process_time()
    _, _, n, _ = STAGES[w][-1]
    largest = CHAIN_FIELD_HALF[w]
    potential = sample_potential((2*largest+1, 2*largest+1), w, rng_for(6, w, index))
    plateau, curve, timing = observables(crop(potential, half))
    save(path, p=plateau[None, :], curve=curve[None, :], timing=np.asarray(timing)[None, :],
         wall=perf_counter()-t0, cpu=process_time()-c0)
    print(f"ED chain W={w} L={half} draw {index+1}/{n} {sum(timing):.2f}s", flush=True)


def load_ed(w, hi):
    lo, _, n, chunk = next(stage for stage in STAGES[w] if stage[1] == hi)
    root = CHAIN_ROOT.get(w, hi)
    if lo >= root:
        high, low = [read_chunks([data_path("chain", w, half, start) for start in range(n)])
                     for half in (hi, lo)]
        wall, cpu = high["wall"].copy(), high["cpu"].copy()
        if lo == root:
            wall += low["wall"]
            cpu += low["cpu"]
        return dict(p_hi=high["p"], p_lo=low["p"], time_hi=high["curve"], time_lo=low["curve"],
                    timing_hi=high["timing"], timing_lo=low["timing"], wall=wall, cpu=cpu)
    return read_chunks([data_path("ed", w, lo, hi, start) for start in range(0, n, chunk)])


def read_chunks(paths):
    data = {}
    for path in paths:
        with np.load(path) as piece:
            for key in piece.files:
                data.setdefault(key, []).append(np.atleast_1d(piece[key]))
    return {key: np.concatenate(parts) for key, parts in data.items()}


def transfer(w):
    from transfer import lyapunov_sample, crossover_fit

    t0, c0 = perf_counter(), process_time()
    rng = rng_for(2, w)
    # Densify on the short-length side near the band edge.
    maximum = 4 + w/2
    energies = np.r_[np.arange(0., maximum, 1.), maximum-0.5]
    lengths, length_errors = [], []
    for energy in energies:
        averages, errors = [], []
        for width in TM_WIDTHS:
            repeats = []
            for _ in range(TM_REPEATS):
                v = sample_potential((TM_LENGTH + TM_BURN, width), w, rng)
                basis = np.linalg.qr(rng.normal(size=(2*width, width)))[0]
                repeats.append(lyapunov_sample(v, energy, TM_BURN, TM_INTERVAL, basis)[-1])
            averages.append(np.mean(repeats))
            errors.append(np.std(repeats, ddof=1)/np.sqrt(TM_REPEATS))
        gamma, se = np.array(averages), np.array(errors)
        widths = np.array(TM_WIDTHS)
        fits = [crossover_fit(widths, gamma, se, form, min_width)[0]
                for form in ("asinh", "log1p") for min_width in TM_WIDTHS[:2]]
        lengths.append([*(1/gamma), *fits])
        length_errors.append(se/gamma**2)
        print(f"TM W={w} E={energy:g} lambda_32={1/gamma[-1]:.3g}", flush=True)

    # Independent trace DOS. The expected infinite-volume local spectral measure equals
    # the DOS by translation invariance. The finite-square DOS has an edge bias.
    dos = []
    rng = rng_for(3, w)
    for _ in range(DOS_DRAWS):
        v = sample_potential((2*DOS_HALF+1, 2*DOS_HALF+1), w, rng)
        dos.append(eig_banded(bands(v), lower=True, eigvals_only=True, check_finite=False))
    save(data_path("transfer", w), energies=energies, lengths=lengths, length_se=length_errors,
         dos=np.asarray(dos), wall=perf_counter()-t0, cpu=process_time()-c0)


def se(values):
    return np.std(values, axis=0, ddof=1)/np.sqrt(len(values))


@functools.lru_cache(maxsize=None)
def coefficients(w):
    a = 4 + w/2
    z = a*DT
    # Cauchy bound for the Bessel tail, optimized at the first discarded order.
    order = int(z)+1
    while True:
        mu = np.arccosh((order+1)/z)
        tail = 2*np.exp(z*np.sinh(mu)-(order+1)*mu)/(-np.expm1(-mu))
        if tail <= 2e-15:
            break
        order += 1
    k = np.arange(order+1)
    coeff = 2*jv(k, z) * (-1.)**(k//2)
    coeff[0] /= 2
    return coeff, tail


def propagate(potential, w, times):
    half = len(potential)//2
    side = len(potential)+2
    n = side*side
    v = np.pad(potential, 1).ravel()
    real, imag = np.zeros(n), np.zeros(n)
    real[n//2] = 1
    work = np.zeros(6*n)
    coeff, _ = coefficients(w)
    out = []
    rho = square_radii(half)
    for t in range(DT, int(times[-1])+1, DT):
        kernels.cheb_step(real, imag, v, side, 1/(4+w/2), coeff, len(coeff)-1, work)
        if t in times:
            power = (real.reshape(side, side)[1:-1, 1:-1].ravel()**2
                     + imag.reshape(side, side)[1:-1, 1:-1].ravel()**2)
            inside = np.cumsum(np.bincount(rho, weights=power))
            out.append(1-inside[RADII])
    return np.asarray(out).T, np.linalg.norm(real)**2+np.linalg.norm(imag)**2-1


def dynamics_job(w, start):
    small, large, n, chunk, last = DYNAMICS[w]
    stop = min(n, start+chunk)
    path = data_path("dynamic", w, start)
    if path.exists():
        return
    t0, c0 = perf_counter(), process_time()
    times = TIMES[TIMES <= last]
    low, high, norm_error = [], [], []
    for index in range(start, stop):
        v = sample_potential((2*large+1, 2*large+1), w, rng_for(4, w, index))
        a, ea = propagate(crop(v, small), w, times)
        b, eb = propagate(v, w, times)
        low.append(a)
        high.append(b)
        norm_error.append(max(abs(ea), abs(eb)))
        if (index+1) % 10 == 0:
            print(f"dynamics W={w} draw {index+1}/{n} t={last}", flush=True)
    save(path, low=low, high=high, norm_error=norm_error,
         wall=perf_counter()-t0, cpu=process_time()-c0)


def load_dynamics(w):
    _, _, n, chunk, _ = DYNAMICS[w]
    return read_chunks([data_path("dynamic", w, start) for start in range(0, n, chunk)])


def validate():
    data_path("validate")
    t0 = perf_counter()
    discrepancies = []
    for r in (0, 3, 10):
        target = pinf_ed_samples(8, r, "A", 10, 4, seed=SEED)
        rng = np.random.default_rng(SEED)
        actual = np.asarray([observables(sample_potential((21, 21), 8, rng))[0][r]
                             for _ in target])
        discrepancies.extend(abs(actual-target))
    v = sample_potential((29, 29), 8, rng_for(0))
    times = np.array([8, 16, 32, 64, 256, 1024])
    _, spectral, _ = observables(v, times=times)
    _, mrrr, _ = observables(v, times=times, driver="mrrr")
    propagated, norm_error = propagate(v, 8, times)
    # W=0, t=8: the chosen box places the finite-volume effect below roundoff.
    free, _ = propagate(np.zeros((101, 101)), 0, np.array([8]))
    free_exact = [1-np.sum(jv(np.arange(-r, r+1), 16)**2)**2 for r in RADII]
    checks = {
        "shared_plateau_max_error": float(max(discrepancies)),
        "dstevd_vs_dstemr_max_error": float(np.max(abs(spectral-mrrr))),
        "chebyshev_vs_ed_max_error": float(np.max(abs(spectral-propagated))),
        "chebyshev_norm_error": float(abs(norm_error)),
        "free_max_error": float(np.max(abs(free[:, 0]-free_exact))),
        "wall": perf_counter()-t0,
    }
    assert max(value for name, value in checks.items() if name != "wall") < 1e-8, checks
    write_json(HERE / "data" / "validation.json", checks)
    print(checks, flush=True)


def job_list(w):
    root = CHAIN_ROOT.get(w, float("inf"))
    for low, high, n, chunk in STAGES[w]:
        if low < root:
            for start in range(0, n, chunk):
                print(high, start)
        else:
            if low == root:
                for index in range(n):
                    print(root, index, 3)
            for index in range(n):
                print(high, index, 3)


def dynamic_jobs(w):
    _, _, n, chunk, _ = DYNAMICS[w]
    for start in range(0, n, chunk):
        print(start)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=("validate", "transfer", "ed", "jobs", "dynamic-jobs", "propagate", "predict"))
    parser.add_argument("args", nargs="*", type=int)
    args = parser.parse_args()
    actions = {"validate": validate, "transfer": transfer, "ed": ed_job,
               "jobs": job_list, "dynamic-jobs": dynamic_jobs, "propagate": dynamics_job}
    if args.task == "predict":
        from inference import lock_predictions
        lock_predictions()
    else:
        actions[args.task](*args.args)


if __name__ == "__main__":
    main()
