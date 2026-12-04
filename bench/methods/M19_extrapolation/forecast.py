"""Translation-covariant transfer tensors and scalar signal extrapolation."""
import argparse
import json
from time import perf_counter

from numba import njit
import numpy as np

from train import CORE, CROP, DIRECTIONS, RADII, ROOT, STEP, TIMES, symmetry

TRAIN_WINDOWS = (1, 2, 4, 8)
LAGS = np.array(TRAIN_WINDOWS) * round(1 / STEP)
CORE_STEPS = (CORE / STEP).astype(int)
END = CORE_STEPS[-1]
MESH = 256
COARSE = 128
POLE_LIMIT = 0.9995
SIGNALS = ("linear_prediction", "matrix_pencil")


def wavevectors(mesh):
    q = np.arange(mesh // 2 + 1) * (2 * np.pi / mesh)
    including_reflections = np.full(q.shape, 2 / mesh)
    including_reflections[[0, -1]] = 1 / mesh
    weights = []
    for r in RADII:
        window = 1 + 2 * np.cos(q[:, None] * np.arange(1, r + 1)).sum(axis=1)
        w = including_reflections * window
        weights.append(np.outer(w, w).ravel())
    return q, np.array(weights)


def transform(kernel, mesh, dimension):
    """Use edge midpoints and constant phases to express the blocks as real."""
    q, weights = wavevectors(mesh)
    side = q.size
    maps = np.empty((side**2, len(TIMES), dimension, dimension))
    indexes = np.arange(-CROP, CROP + 1) % mesh
    reality_error = 0.
    for b in range(dimension):
        for a in range(dimension):
            grid = np.zeros((len(TIMES), mesh, mesh))
            grid[:, indexes[:, None], indexes] = kernel[:, b, a]
            fourier = np.fft.rfft2(grid)[:, :side, :]
            shift = DIRECTIONS[b] - DIRECTIONS[a]
            phase = np.exp(-0.5j * (q[:, None]*shift[0] + q*shift[1]))
            phase *= 1j ** (int(a != 0) - int(b != 0))
            block = fourier * phase
            reality_error = max(reality_error, np.abs(block.imag).max())
            maps[:, :, b, a] = block.real.reshape(len(TIMES), -1).T
    # Sub-grid support is truncated below numerical relevance. Enforce trace and identity.
    mass_error = np.max(np.abs(maps[0, :, 0, 0] - 1))
    maps[0, :, 0, 0] = 1
    maps[0, :, 0, 1:] = 0
    maps[:, 0] = np.eye(dimension)
    return maps, weights, float(reality_error), float(mass_error)


@njit(cache=True)
def extract(maps):
    tensors = np.zeros_like(maps)
    for q in range(maps.shape[0]):
        for n in range(1, maps.shape[1]):
            for b in range(maps.shape[2]):
                for a in range(maps.shape[3]):
                    v = maps[q, n, b, a]
                    for j in range(1, n):
                        for c in range(maps.shape[2]):
                            v -= tensors[q, j, b, c] * maps[q, n-j, c, a]
                    tensors[q, n, b, a] = v
    return tensors


@njit(cache=True)
def evolve(maps, tensors, weights, lags, targets):
    results = np.zeros((len(lags), weights.shape[0], len(targets)))
    first_step_ceiling = np.zeros((len(lags), weights.shape[0]))
    max_amplification = np.zeros((len(lags), len(targets)))
    d = maps.shape[2]
    for q in range(maps.shape[0]):
        x = np.empty((targets[-1] + 1, d))
        for test, cutoff in enumerate(lags):
            x[:cutoff+1] = maps[q, :cutoff+1, :, 0]
            for n in range(cutoff+1, len(x)):
                for b in range(d):
                    v = 0.
                    for j in range(1, cutoff+1):
                        for a in range(d):
                            v += tensors[q, j, b, a] * x[n-j, a]
                    x[n, b] = v
            for i, n in enumerate(targets):
                norm = np.sqrt(np.sum(x[n]**2))
                max_amplification[test, i] = max(max_amplification[test, i], norm)
                for r in range(weights.shape[0]):
                    results[test, r, i] += weights[r, q] * x[n, 0]
            budget = np.sqrt(max(0., 1 - np.sum(tensors[q, 1:cutoff+1, :, 0]**2)))
            for r in range(weights.shape[0]):
                first_step_ceiling[test, r] += abs(weights[r, q]) * budget
    return 1 - results, max_amplification, first_step_ceiling


def coherent_clean_check(kernel):
    """Check all channel entries against the infinite clean propagator."""
    from scipy.special import jv

    coordinates = np.indices(kernel.shape[-2:]) - CROP
    t = TIMES[:, None, None]

    def u(offset):
        x, y = coordinates + offset[:, None, None]
        return 1j ** ((x+y) % 4) * jv(x, 2*t) * jv(y, 2*t)

    norm = np.sqrt(2.)
    expected = np.empty_like(kernel)
    for b, bd in enumerate(DIRECTIONS):
        for a, ad in enumerate(DIRECTIONS):
            if a == 0:
                value = u(bd) * u(bd*0).conj()
                expected[:, b, a] = norm*value.imag if b else value.real
            else:
                value = (1j/norm) * (u(bd-ad)*u(bd*0).conj() - u(bd)*u(-ad).conj())
                expected[:, b, a] = norm*value.imag if b else value.real
    # Reflections of the symmetric crop can shift an edge anchor by one.
    err = np.max(np.abs(kernel[..., 1:-1, 1:-1] - expected[..., 1:-1, 1:-1]))
    assert err < 2e-12, err
    return float(err)


def kernels_for(samples, dim, mesh=MESH):
    maps, weights, reality, mass = transform(samples, mesh, dim)
    tensors = extract(maps)
    return maps, weights, tensors, reality, mass


def lag_norms(tensors, weights):
    density = np.abs(weights[0])
    f2 = np.sum(tensors**2, axis=(2, 3))
    rms = np.sqrt(density @ f2)
    max_f = np.sqrt(f2.max(axis=0))
    return rms, max_f


def fit_linear(dy, order, horizon):
    design = np.lib.stride_tricks.sliding_window_view(dy, order + 1)
    x, y = design[:, :-1], design[:, -1]
    u, s, vt = np.linalg.svd(x, full_matrices=False)
    ridge = (max(1e-14, s[0]) * 1e-4)**2
    coef = vt.T @ ((s / (s*s + ridge)) * (u.T @ y))
    poles = np.roots(np.r_[1, -coef[::-1]])
    poles *= np.minimum(1, POLE_LIMIT / np.maximum(1e-16, np.abs(poles)))
    stable = np.poly(poles).real
    increments = np.empty(len(dy) + horizon)
    increments[:len(dy)] = dy
    for i in range(len(dy), len(increments)):
        increments[i] = -stable[1:] @ increments[i-order:i][::-1]
    return increments[-horizon:]


def fit_pencil(dy, rank, horizon):
    n = len(dy)
    windows = np.lib.stride_tricks.sliding_window_view(dy, n // 2 + 1)
    shifted = windows[:, 1:]
    u, s, vt = np.linalg.svd(windows[:, :-1], full_matrices=False)
    d = min(rank, max(1, np.count_nonzero(s > s[0]*1e-8)))
    if s[0] == 0:
        return np.zeros(horizon)
    operator = (u[:, :d].T @ shifted @ vt[:d].T) / s[:d][None, :]
    poles = np.linalg.eigvals(operator).astype(complex)
    poles *= np.minimum(1, POLE_LIMIT / np.maximum(1e-16, np.abs(poles)))
    design = poles[None, :] ** np.arange(n)[:, None]
    coeff = np.linalg.lstsq(design, dy, rcond=1e-8)[0]
    return ((poles[None, :] ** np.arange(n, n+horizon)[:, None]) @ coeff).real


def scalar_path(y, order, end, fit):
    increments = fit(np.diff(y), order, end + 1 - len(y))
    return np.r_[y, y[-1] + np.cumsum(increments)]


def choose_scalar(y, fit):
    """Use tail withholding inside the training window to rank candidate orders."""
    available = len(y) - 1
    holdout = max(1, available // 4)
    prefix = y[:-holdout]
    orders = range(1, min(10, (len(prefix) - 1)//2) + 1)
    scores = []
    for order in orders:
        prediction = scalar_path(prefix, order, len(y) - 1, fit)
        score = np.sqrt(np.mean((prediction[-holdout:] - y[-holdout:]) ** 2))
        scores.append((score, order))
    scores.sort()
    primary = scores[0][1]
    if len(scores) >= 2:
        secondary = scores[1][1]
    else:
        secondary = min(2, available // 2)
    return primary, secondary


def scalar_predictions(pins):
    rows = {}
    for variant, fit in zip(SIGNALS, (fit_linear, fit_pencil)):
        for t, k in zip(TRAIN_WINDOWS, LAGS):
            values, sensitivity, orders = [], [], []
            start = perf_counter()
            for y in pins:
                y = 1-y[:k+1]
                p, alt = choose_scalar(y, fit)
                x = scalar_path(y, p, END, fit)[CORE_STEPS]
                alternative = scalar_path(y, alt, END, fit)[CORE_STEPS]
                values.append(x)
                sensitivity.append(np.abs(x - alternative))
                orders.append([p, alt])
            r = dict(value=np.array(values).tolist(),
                     order_delta=np.array(sensitivity).tolist(), orders=orders,
                     fit_s=perf_counter() - start)
            rows[f"{variant}_T{t}"] = r
    return rows


def scalar_check():
    sequence = np.r_[0., np.cumsum(.2*.8 ** np.arange(20) - .1*.4 ** np.arange(20))]
    estimated = scalar_path(sequence[:11], 2, len(sequence)-1, fit_pencil)
    assert np.max(np.abs(estimated-sequence)) < 1e-12


def run(W):
    scalar_check()
    batches = [dict(np.load(ROOT / f"train_W{W}_b{i}.npz")) for i in range(2 if W else 1)]
    parts = [symmetry(batch["raw"]) for batch in batches]
    pooled = np.mean(parts, axis=0)
    pins = np.mean([b["sums"] for b in batches], axis=0)
    squares = np.mean([b["squares"] for b in batches], axis=0)
    count = sum(int(b["n"]) for b in batches)
    output = dict(training=dict(n=count, k=int(batches[0]["k"]), tail=float(batches[0]["tail"]),
                                wall_s=sum(float(b["wall"]) for b in batches),
                                escape=(1-pins).tolist(),
                                se=np.sqrt(np.maximum(0., squares-pins**2)/max(count-1, 1)).tolist()))
    if W == 0:
        output["validation"] = coherent_clean_check(pooled)
    output["rows"] = scalar_predictions(pins)
    if W:
        halves = [scalar_predictions(b["sums"]) for b in batches]
        for name, row in output["rows"].items():
            row["split_delta"] = np.abs(np.asarray(halves[0][name]["value"])
                                        - np.asarray(halves[1][name]["value"])).tolist()
    output["memory"] = {}
    max_reality, max_mass = 0., 0.
    for dimension, variant in ((1, "tt_population"), (3, "tt_coherence")):
        start = perf_counter()
        m, wt, t, reality, mass = kernels_for(pooled, dimension)
        max_reality, max_mass = max(max_reality, reality), max(max_mass, mass)
        value, amp, ceiling = evolve(m, t, wt, LAGS, CORE_STEPS)
        rms, mx = lag_norms(t, wt)
        point = (MESH // 8) * (MESH // 2 + 1)
        stationary_residual = np.linalg.svd(np.eye(dimension) - t[point].sum(axis=0),
                                            compute_uv=False)[-1]
        fit_s = perf_counter() - start
        del m, t
        m, wt, t, _, _ = kernels_for(pooled, dimension, COARSE)
        marginal = evolve(m, t, wt, LAGS, CORE_STEPS)[0]
        if W:
            first_m, first_wt, first_t, _, _ = kernels_for(parts[0], dimension, COARSE)
            first = evolve(first_m, first_t, first_wt, LAGS, CORE_STEPS)[0]
            second_m, second_wt, second_t, _, _ = kernels_for(parts[1], dimension, COARSE)
            second = evolve(second_m, second_t, second_wt, LAGS, CORE_STEPS)[0]
            split_rms = lag_norms(first_t - second_t, first_wt)[0] / 2
            del first_m, first_t, second_m, second_t
        else:
            first = second = marginal
            split_rms = np.zeros_like(rms)
        # Compare tensor forecasts to all directly sampled times, including the later part of
        # the training set that is unused by a short fit.
        held = evolve(m, t, wt, LAGS, np.arange(len(TIMES)))[0]
        for i, cutoff in enumerate(TRAIN_WINDOWS):
            np.testing.assert_allclose(held[i, :, :LAGS[i]+1], (1-pins)[:, :LAGS[i]+1], atol=5e-9)
            output["rows"][f"{variant}_T{cutoff}"] = dict(
                value=value[i].tolist(), split_delta=np.abs(first[i]-second[i]).tolist(),
                mesh_delta=np.abs(value[i]-marginal[i]).tolist(), max_amplification=amp[i].tolist(),
                fit_s=fit_s / len(LAGS), training_holdout_error=np.abs(held[i]-(1-pins)).tolist())
        output["memory"][variant] = dict(rms=rms.tolist(), max_frob=mx.tolist(),
                                         split_rms=split_rms.tolist(), first_ceiling=ceiling.tolist(),
                                         stationary_residual=float(stationary_residual))
        del m, t
    output["training"].update(reality=max_reality, mass=max_mass)
    (ROOT / f"forecast_W{W}.json").write_text(json.dumps(output, allow_nan=False) + "\n")
    print(f"W={W} forecasts saved", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("W", type=int)
    run(parser.parse_args().W)
