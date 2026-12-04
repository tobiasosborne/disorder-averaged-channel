"""Prespecified scaling and time fits. Scaling is locked before plateau holdout."""

from time import perf_counter

import numpy as np
from scipy.optimize import least_squares

from experiment import (HERE, BENCH, CALIBRATION, CHAIN_ROOT, STAGES, write_json,
                        read_rows, data_path, rng_for, load_ed, se)

LENGTH_VARIANTS = {"strip32": 2, "asinh12": 3, "asinh20": 4, "log1p12": 5, "log1p20": 6}
SCALING_RADII = np.arange(11)
PREDICTION_RADII = np.array([3, 10])
SHAPES = ("1/t", "log2/t", "log/t", "log-normal")
GAMMAS = np.array([0.02, 0.04, 0.08, 0.16, 0.32, 0.64])
BOOTSTRAPS = 200
SIGMA_FLOOR = 1e-4
LATE_FIT = np.array([64, 96, 128, 192, 256])


def volume_summary(w):
    levels = []
    center, variance, direct_wall = 0, 0, 0
    chain_root = CHAIN_ROOT.get(w, float("inf"))
    start_variance, chain_change = 0, 0
    group_cpu = 0
    for low, high, n, _ in STAGES[w]:
        data = load_ed(w, high)
        change = data["p_hi"] - data["p_lo"]
        dynamics_change = data["time_hi"] - data["time_lo"]
        assert len(change) == n
        center = center + change.mean(axis=0)
        group_cpu += data["cpu"].sum()
        if low < chain_root:
            variance = variance + se(change)**2
            group_se = se(change)
            group_cpu = float(data["cpu"].sum())
        else:
            if low == chain_root:
                start_variance = variance.copy()
                group_cpu = float(data["cpu"].sum())
            chain_change = chain_change + change
            group_se = se(chain_change)
            variance = start_variance + group_se**2
        direct_wall += data["wall"].sum()
        levels.append(dict(
            low=low, high=high, n=n, center=center.copy(), se=np.sqrt(variance),
            change=change.mean(axis=0), change_se=se(change), abs_change=abs(change).mean(axis=0),
            abs_se=se(abs(change)), direct=data["p_hi"].mean(axis=0),
            direct_se=se(data["p_hi"]), timing=np.median(data["timing_hi"], axis=0),
            wall=float(data["wall"].sum()), cpu=float(data["cpu"].sum()),
            group_se=group_se, group_cpu=group_cpu,
            accumulated_wall=float(direct_wall), time_change=dynamics_change.mean(axis=0),
            time_change_se=se(dynamics_change),
            finite_box_time=data["time_hi"].mean(axis=0),
            direct_deficit=(data["p_hi"][:, [0, 3, 10], None] - data["time_hi"]).mean(axis=0),
            direct_deficit_se=se(data["p_hi"][:, [0, 3, 10], None] - data["time_hi"]),
        ))
    return levels


def size_allowance(levels):
    return np.maximum.reduce([level["abs_change"] + 2*level["abs_se"] for level in levels[-2:]])


def length_data(w):
    with np.load(data_path("transfer", w)) as arrays:
        return {key: arrays[key] for key in arrays.files}


def xi_samples(data, column, mode):
    length = data["lengths"][:, column]
    log_xi = np.interp(np.abs(data["dos"].ravel()), data["energies"], np.log(length))
    if mode == "scalar":
        return np.array([np.exp(log_xi.mean())])
    return np.exp(log_xi)


def scaling_curve(params, radii, xi):
    scale, stretch = np.exp(params)
    x = scale*(np.asarray(radii)[:, None]+0.5)/xi
    return np.exp(-x**stretch).mean(axis=1)


def fit_scaling(training, lengths, radius, column, mode):
    prepared = [(xi_samples(lengths[w], column, mode), value, sigma)
                for w, (value, sigma) in training.items()]

    def error(params):
        return np.concatenate([(scaling_curve(params, radius, xi)-value)/sigma
                               for xi, value, sigma in prepared])

    return least_squares(error, np.zeros(2), bounds=([-4, -2], [4, 2])).x


def lock_predictions():
    started = perf_counter()
    length_tables = {w: length_data(w) for w in (*CALIBRATION, 8, 4)}
    training = {}
    diagnostics = {}
    for w in CALIBRATION:
        levels = volume_summary(w)
        end = levels[-1]
        volume = size_allowance(levels)
        training[w] = (end["center"], np.maximum(0.002, np.hypot(end["se"], volume)))
        diagnostics[w] = dict(half=end["high"], n=end["n"], max_size_indicator=float(max(volume)))
    variants = []
    for mode in ("scalar", "mixture"):
        for name, column in LENGTH_VARIANTS.items():
            fitted = fit_scaling(training, length_tables, SCALING_RADII, column, mode)
            residuals = []
            all_residuals = []
            for holdout, (value, _) in training.items():
                reference = {w: training[w] for w in training if w != holdout}
                fold = fit_scaling(reference, length_tables, SCALING_RADII, column, mode)
                evaluated = scaling_curve(fold, SCALING_RADII,
                                          xi_samples(length_tables[holdout], column, mode))
                residuals.append(evaluated-value)
                all_residuals.append(
                    scaling_curve(fitted, SCALING_RADII,
                                  xi_samples(length_tables[holdout], column, mode))-value
                )
            residuals = np.asarray(residuals)
            predictions = {}
            for w in (4, 8):
                curve_input = xi_samples(length_tables[w], column, mode)
                predictions[w] = scaling_curve(fitted, PREDICTION_RADII, curve_input).tolist()
            variants.append(dict(
                mode=mode, length=name, parameters=np.exp(fitted).tolist(),
                predictions=predictions, rms_in=float(np.sqrt(np.mean(np.asarray(all_residuals)**2))),
                rms_loo=float(np.sqrt(np.mean(residuals**2))),
                max_loo=float(np.max(abs(residuals))),
                residuals_loo=residuals.tolist(),
            ))
    primary = next(v for v in variants if v["mode"] == "mixture" and v["length"] == "strip32")
    summary = {}
    for w in (4, 8):
        point = np.asarray(primary["predictions"][w])
        model_spread = np.max(abs(np.asarray([v["predictions"][w] for v in variants])-point), axis=0)
        # Uniform held-out calibration radius in absolute probability. A nearby radius
        # can correspond to a very different scaled distance, so retain the global maximum.
        calibration_margin = primary["max_loo"]
        summary[w] = dict(point=point.tolist(), spread=model_spread.tolist(),
                          indicator=(model_spread+calibration_margin).tolist())
    write_json(HERE / "data" / "scaling_locked.json",
               dict(calibration=list(CALIBRATION), calibration_diagnostics=diagnostics,
                    variants=variants, summary=summary, fit_wall=perf_counter()-started))
    print("Locked held-out spatial predictions before reading any W=4 or W=8 diagonal ensembles.",
          flush=True)


def reference_values():
    result = {}
    contents = read_rows(BENCH / "reference" / "reference.csv")
    for row in contents:
        if row["t"] != "inf" and row["init"] == "A" and row["dist"] == "uniform":
            key = int(row["W"]), int(row["R"]), float(row["t"])
            result[key] = dict(mean=float(row["P_esc"]), se=float(row["stderr"]),
                               lo=float(row["lo"]), hi=float(row["hi"]))
    return result


def time_shape(name, times, gamma=0.0):
    t = np.asarray(times)
    if name == "1/t":
        return 1/t
    if name == "log2/t":
        return np.log(t)**2/t
    if name == "log/t":
        return np.log1p(t)/t
    if name == "log-normal":
        return np.exp(-gamma*np.log(t)**2)
    raise ValueError(name)


def bounded_tail(h, y, sigma):
    """Weighted least squares with 0 <= intercept <= 1 and amplitude >= 0."""
    h = h / np.max(h)
    weight = 1/np.maximum(sigma, SIGMA_FLOOR)**2
    mh = np.average(h, weights=weight)
    my = np.average(y, weights=weight)
    a = max(0.0, -np.dot(weight*(h-mh), y-my)/np.dot(weight*(h-mh), h-mh))
    plateau = np.clip(my+a*mh, 0, 1)
    if plateau in (0, 1):
        a = max(0.0, np.dot(weight*h, plateau-y)/np.dot(weight*h, h))
    loss = np.sum(weight*(plateau-a*h-y)**2)
    return float(loss), float(plateau), float(a)


def fit_tail(name, times, mean, sigma, predict):
    grid = GAMMAS if name == "log-normal" else [0.0]
    best = None
    for gamma in grid:
        h = time_shape(name, times, gamma)
        loss, plateau, amplitude = bounded_tail(h, mean, sigma)
        model = (loss, plateau, gamma, amplitude/np.max(h))
        if best is None or loss < best[0]:
            best = model
    loss, plateau, gamma, amplitude = best
    return plateau, plateau-amplitude*time_shape(name, predict, gamma), float(gamma), loss


def forecast(source, w, radius, fit_times, fit_mean, fit_se, target_times, block=None):
    rng = rng_for(5, w, radius, int(fit_times[0]), 0 if source == "M01" else 1)
    if block is None:
        draws = rng.normal(fit_mean, fit_se, (BOOTSTRAPS, len(fit_mean)))
    else:
        indices = rng.integers(len(block), size=(BOOTSTRAPS, len(block)))
        draws = block[indices].mean(axis=1)
    out = []
    for name in SHAPES:
        plateau, predictions, gamma, loss = fit_tail(
            name, fit_times, fit_mean, fit_se, target_times
        )
        replicates = [fit_tail(name, fit_times, draw, fit_se, target_times)[:2] for draw in draws]
        p_interval = np.quantile([r[0] for r in replicates], [0.025, 0.975])
        t_interval = np.quantile([r[1] for r in replicates], [0.025, 0.975], axis=0)
        out.append(dict(shape=name, plateau=plateau, predictions=predictions,
                        gamma=gamma, loss=loss, p_interval=p_interval, t_interval=t_interval))
    return out


def late_fit_summary(fits):
    return min(f["p_interval"][0] for f in fits), max(f["p_interval"][1] for f in fits)
