"""Event-driven transport and energy-resolved diffusion on the square lattice."""

import csv
from time import perf_counter

import numpy as np
from numba import njit
from scipy.integrate import quad
from scipy.special import ellipe, ellipkm1, erfc, jv

CORE_TIMES = (0.25, 0.5, 1, 2, 4, 8, 16, 32, 64)
TIMES = CORE_TIMES + (128, 256)
DISORDERS = (1, 2, 4, 8, 16)
RADII = (0, 3, 10)
SCALE_DISORDERS = (0.5, 1, 2, 4)
KINETIC_TIMES = (1, 1.5)
SCALED_RADII = (16, 32)  # W^2 R
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
MODEL_NAMES = ("boltz_cell", "boltz_literal", "diffusion_cell", "ballistic_cell")


def write_csv(path, header, rows):
    with open(path, "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def shell_stats(q):
    """For q=|E|/4 return nu(E), one-coordinate mean square speed, and 1-m."""
    delta = np.minimum(1.0, 4.0 * q / (1.0 + q) ** 2)
    elliptic_k = ellipkm1(delta)
    density = elliptic_k / (np.pi**2 * (1.0 + q))
    variance = 4.0 * (1.0 + q) * ((1.0 + q) * ellipe(1.0 - delta) / elliptic_k - 2.0 * q)
    return density, np.maximum(variance, 0.0), delta


@njit
def shell_velocity(q, delta, cutoff):
    """Sample the coarea shell law using r=|atanh(sin(theta))|."""
    while True:
        envelope_draw = (cutoff + 1.0) * np.random.random()
        if envelope_draw <= cutoff:
            exp_r = np.exp(envelope_draw)
            inverse_envelope = 1.0
        else:
            tail_probability = (cutoff + 1.0) - envelope_draw
            exp_r = 2.0 / (np.sqrt(delta) * tail_probability)
            inverse_envelope = 1.0 / tail_probability
        sinh_r = 0.5 * (exp_r - 1.0 / exp_r)
        if np.random.random() * np.sqrt(1.0 + delta * sinh_r**2) <= inverse_envelope:
            break

    inverse_exp_square = (1.0 / exp_r) ** 2
    z = (1.0 - q) * (1.0 - inverse_exp_square) / (1.0 + inverse_exp_square)
    if np.random.random() < 0.5:
        z = -z
    cos_x, cos_y = q + z, q - z
    vx = 2.0 * np.sqrt(max(0.0, (1.0 - cos_x) * (1.0 + cos_x)))
    vy = 2.0 * np.sqrt(max(0.0, (1.0 - cos_y) * (1.0 + cos_y)))
    return (vx if np.random.random() < 0.5 else -vx,
            vy if np.random.random() < 0.5 else -vy)


@njit
def simulate(times, thresholds, initial_v, qs, deltas, cutoffs, rates, seed):
    """Observe the flight at time T, in spatial coordinates Y=W^2*x/12."""
    np.random.seed(seed)
    counts = np.zeros(thresholds.shape, dtype=np.int64)
    collisions = 0
    for i in range(len(rates)):
        vx, vy = initial_v[i]
        x, y = 0.0, 0.0
        last_event = 0.0
        next_event = np.random.exponential() / rates[i] if rates[i] else np.inf
        for j in range(len(times)):
            while next_event <= times[j]:
                elapsed = next_event - last_event
                x += elapsed * vx
                y += elapsed * vy
                vx, vy = shell_velocity(qs[i], deltas[i], cutoffs[i])
                last_event = next_event
                next_event += np.random.exponential() / rates[i]
                collisions += 1
            elapsed = times[j] - last_event
            distance = max(abs(x + elapsed * vx), abs(y + elapsed * vy))
            for k in range(thresholds.shape[1]):
                counts[j, k] += distance > thresholds[j, k]
    return counts, collisions


def flight_inputs(n, seed):
    k = np.random.default_rng(seed).uniform(-np.pi, np.pi, (n, 2))
    q = np.clip(np.abs(np.cos(k).sum(axis=1)) / 2.0, np.finfo(float).eps, 1.0)
    density, _, delta = shell_stats(q)
    return 2.0 * np.sin(k), q, delta, np.log(2.0 / np.sqrt(delta)), 2.0 * np.pi * density


def diffusion(w, t, half_width, tolerance=2e-10):
    """Density-of-states mixture of heat kernels, each with variance 2 D(E) t."""
    variance_disorder = w**2 / 12.0

    def integrand(q):
        density, velocity_variance, _ = shell_stats(q)
        d = velocity_variance / (2.0 * np.pi * variance_disorder * density)
        outside_one_axis = erfc(half_width / np.sqrt(4.0 * d * t))
        return 8.0 * density * outside_one_axis * (2.0 - outside_one_axis)

    return quad(integrand, 0.0, 1.0, epsabs=tolerance, epsrel=tolerance, limit=200)[0]


def ballistic(t, half_width):
    """Two independent arcsine-distributed coordinate velocities."""
    inside_one_axis = 2.0 / np.pi * np.arcsin(min(1.0, half_width / (2.0 * t)))
    return 1.0 - inside_one_axis**2


def model_row(variant, w, r, t, value, elapsed, notes):
    return ["M07_kinetic", variant, "uniform", w, r, "A", t, f"{value:.12g}",
            "", "", "none", f"{elapsed:.8g}", notes]


def run_models():
    rows, timings = [], []
    inputs = flight_inputs(2, 1)
    simulate(np.array([1.0]), np.array([[0.5]]), *inputs, 2)
    for w in DISORDERS:
        print(f"Core and extended models W={w}", flush=True)
        n = 2**17
        variance_disorder = w**2 / 12.0
        times = np.asarray(TIMES)
        radii = np.asarray(RADII)
        thresholds = variance_disorder * np.tile(np.r_[radii + 0.5, radii], (len(times), 1))
        start = perf_counter()
        counts, collisions = simulate(variance_disorder * times, thresholds,
                                      *flight_inputs(n, 1600 + w), 8500 + w)
        elapsed = perf_counter() - start
        timings.append(("grid", w, n, times[-1], variance_disorder * times[-1],
                        collisions, f"{elapsed:.6f}"))
        for j, t in enumerate(TIMES):
            for i, r in enumerate(RADII):
                for variant, k in (("boltz_cell", i), ("boltz_literal", i + len(radii))):
                    value = counts[j, k] / n
                    notes = f"N={n}; model_MC_SE={np.sqrt(value * (1 - value) / n):.5g}"
                    rows.append(model_row(variant, w, r, t, value, elapsed / counts.size, notes))
                start = perf_counter()
                value = diffusion(w, t, r + 0.5)
                rows.append(model_row("diffusion_cell", w, r, t, value, perf_counter() - start,
                                      "energy-shell heat kernel; abs/rel quad tolerance=2e-10"))
                start = perf_counter()
                value = ballistic(t, r + 0.5)
                rows.append(model_row("ballistic_cell", w, r, t, value, perf_counter() - start,
                                      "collisionless comparator for stated W"))
        for r in RADII:
            for variant in MODEL_NAMES:
                rows.append(model_row(variant, w, r, "inf", 1.0, 0.0, "effective-model limit"))
    write_csv("models_grid.csv", HEADER, rows)

    rows = []
    n = 2**20
    # In kinetic coordinates the literal thresholds are the same for all W.
    # Joint paths also resolve the estimated effect of adding the half-cell.
    scaled_radii = np.asarray(SCALED_RADII) / 12.0
    cell_radii = [scaled_radii + w**2 / 24.0 for w in SCALE_DISORDERS]
    thresholds = np.tile(np.concatenate([scaled_radii, *cell_radii]), (len(KINETIC_TIMES), 1))
    start = perf_counter()
    counts, collisions = simulate(np.asarray(KINETIC_TIMES, dtype=float), thresholds,
                                  *flight_inputs(n, 1206), 2381)
    elapsed = perf_counter() - start
    timings.append(("matched", "", n, "", KINETIC_TIMES[-1], collisions, f"{elapsed:.6f}"))
    for j, kinetic_time in enumerate(KINETIC_TIMES):
        for i, w in enumerate(SCALE_DISORDERS):
            for k, scaled_r in enumerate(SCALED_RADII):
                r = int(scaled_r / w**2)
                for variant, column in (
                    ("boltz_literal", k),
                    ("boltz_cell", (1 + i) * len(SCALED_RADII) + k),
                ):
                    value = counts[j, column] / n
                    notes = (f"matched T={kinetic_time}, W^2R={scaled_r}; "
                             f"N={n}; model_MC_SE={np.sqrt(value * (1 - value) / n):.5g}")
                    rows.append(model_row(variant, w, r, 12.0 * kinetic_time / w**2,
                                          value, elapsed / counts.size, notes))
    write_csv("models_scaling.csv", HEADER, rows)
    write_csv("model_timings.csv",
              ("family", "W", "N", "t_max", "T_max", "collisions", "wall_s"), timings)


@njit
def sample_shell_moments(q, delta, cutoff, n):
    np.random.seed(500)
    total = np.zeros(3)
    for _ in range(n):
        vx, vy = shell_velocity(q, delta, cutoff)
        total[0] += vx**2
        total[1] += vy**2
        total[2] += vx * vy
    return total / n


def validate_models():
    density_mass = quad(lambda q: 8.0 * shell_stats(q)[0], 0.0, 1.0, epsabs=1e-11)[0]
    velocity_variance = quad(lambda q: 8.0 * np.prod(shell_stats(q)[:2]),
                             0.0, 1.0, epsabs=1e-11)[0]
    assert abs(density_mass - 1.0) < 1e-8
    assert abs(velocity_variance - 2.0) < 1e-8
    print(f"DOS mass {density_mass:.12f}, BZ mean vx^2 {velocity_variance:.12f}")
    for q in (1e-9, 0.01, 0.3, 0.9):
        density, variance, delta = shell_stats(q)
        samples = sample_shell_moments(q, delta, np.log(2.0 / np.sqrt(delta)), 300_000)
        assert np.max(np.abs(samples - [variance, variance, 0.0])) < 0.015
        print(f"q={q:g}: vx^2, vy^2, vx*vy {samples}; expected {variance:.8f}, {variance:.8f}, 0")

    inputs = flight_inputs(300_000, 1320)
    counts, collisions = simulate(np.array([0.75, 4.0, 16.0]),
                                  np.array([[0.5, 0.0], [3.5, 3.0], [10.5, 10.0]]),
                                  *inputs[:-1], np.zeros_like(inputs[-1]), 571)
    assert collisions == 0
    for i, (t, a) in enumerate(((0.75, 0.5), (4.0, 3.5), (16.0, 10.5))):
        estimate = counts[i, 0] / 300_000
        analytical = ballistic(t, a)
        r = int(a)
        exact_quantum = 1.0 - np.sum(jv(np.arange(-r, r+1), 2.0 * t)**2)**2
        assert abs(estimate - analytical) < 0.003
        print(f"W=0 R={r} t={t}: flight {estimate:.8f}, ballistic {analytical:.8f}, "
              f"lattice Bessel {exact_quantum:.8f}")

    _, events = simulate(np.array([1.5]), np.array([[0.5]]), *inputs, 611)
    expected_events = 1.5 * np.sum(inputs[-1])
    assert abs(events - expected_events) < 5.0 * np.sqrt(expected_events)
    print(f"Collision clock at T=1.5: {events} events, conditional mean {expected_events:.2f}")

    for w, t, a in ((1.0, 0.25, 0.5), (4.0, 8.0, 3.5), (16.0, 64.0, 10.5)):
        loose = diffusion(w, t, a, tolerance=2e-10)
        tight = diffusion(w, t, a, tolerance=2e-12)
        assert abs(loose - tight) < 1e-8
        print(f"Diffusion quadrature W={w:g}, t={t:g}, a={a:g}: delta={abs(loose-tight):.3g}")


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["validate"]:
        validate_models()
    elif sys.argv[1:]:
        raise SystemExit("usage: kinetic.py [validate]")
    else:
        run_models()
