"""Generate benchmark estimates and diagnostics. Run through run.sh."""
import argparse
import csv
from math import ceil, exp, factorial
from pathlib import Path
import sys
from time import perf_counter

import numpy as np
from flint import arb, ctx

from dyson import (
    RADII, arithmetic_error, bounded_probability, certified_graphs, configure,
    graph_factor, legendre, second,
)

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common"))
import anderson


ctx.prec = 96
W_GRID = (1, 2, 4, 8, 16)
CORE_TIMES = (.25, .5, 1., 2., 4., 8., 16., 32., 64.)
ALL_TIMES = (.015625, .03125, .0625, .125) + CORE_TIMES + (128., 256.)
COLUMNS = "method variant dist W R init t P_esc lo hi bound_type wall_s notes".split()


def save(path, columns, rows):
    with open(path, "w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def upper(x):
    return float(np.nextafter(float(x.upper()), np.inf))


def graph_data(t, q, cutoff):
    start = perf_counter()
    graphs = certified_graphs(t, 4, q, cutoff)
    keys = ("free", "self", "vertex", "cross", "other", "k4")
    values = {key: [arb(0) for _ in RADII] for key in keys}
    errors = {key: arb(0) for key in keys}
    walls = dict.fromkeys(keys, 0.0)
    for graph in graphs:
        factor = graph_factor(graph, t)
        key = graph.name
        # Store positive self integral, signed time factors for the fourth-order groups.
        if key == "self":
            factor = -factor
        for i, component in enumerate(graph.components):
            values[key][i] += factor * arb(float(component))
        errors[key] += abs(factor) * graph.defect
        walls[key] += graph.wall
    elapsed = perf_counter() - start
    return values, errors, walls, elapsed


def add_result(rows, t, W, R, variant, estimate, wall, notes, bounds=None):
    lo, hi = bounds if bounds is not None else ("", "")
    rows.append(dict(
        method="M05_disorder_pt", variant=variant, dist="uniform", W=W, R=R,
        init="A", t=t, P_esc=estimate, lo=lo, hi=hi,
        bound_type="rigorous" if bounds is not None else "none",
        wall_s=round(wall, 6), notes=notes,
    ))


def survival_resum(base, exponent):
    if base <= 0 or exponent + np.log(base) >= 700:
        return ""
    return 1 - exp(np.log(base) + exponent)


def compute():
    rows, diagnostics = [], []
    for t in ALL_TIMES:
        start = perf_counter()
        p0, self_term, vertex, decay = second(t)
        fast_wall = perf_counter() - start
        start = perf_counter()
        p0_check, self_check, vertex_check, decay_check = second(
            t, q=max(25, int(np.ceil(7 * t)) + 16),
            lattice=int(np.ceil(2 * t + 14 * (2 * t + 1)**(1 / 3) + 22)),
        )
        check_wall = perf_counter() - start
        fast_error = np.max(np.abs(
            np.asarray([p0, self_term, vertex]) - np.asarray([p0_check, self_check, vertex_check])
        ))
        values = errors = None
        if t <= 2:
            q, cutoff = configure(t, "standard")
            values, errors, walls, graph_wall = graph_data(t, q, cutoff)
            for key, fast in (("free", p0), ("self", self_term), ("vertex", vertex)):
                assert max(abs(float(value) - check) for value, check in zip(values[key], fast)) < (
                    upper(errors[key]) + 1e-12
                ), (t, key)
            print(f"t={t:g}, q={q}, L={cutoff}: graph {graph_wall:.3f}s, fast {fast_wall:.3f}s",
                  flush=True)
        for i, R in enumerate(RADII):
            row = dict(t=t, R=R, free=p0[i], self_term=self_term[i], vertex=vertex[i],
                       D=decay, fast_delta=fast_error, D_delta=abs(decay - decay_check),
                       fast_wall_s=fast_wall, refined_wall_s=check_wall)
            if values is not None:
                row.update(
                    q=q, L=cutoff, graph_wall_s=graph_wall,
                    fourth_wall_s=sum(walls[key] for key in ("cross", "other", "k4")),
                )
                for key in values:
                    row["graph_" + key] = float(values[key][i])
                    row["err_" + key] = upper(errors[key])
            diagnostics.append(row)
            for W in W_GRID:
                variance = W**2 / 12
                c2 = variance * (vertex[i] - self_term[i])
                estimate = 1 - p0[i] - c2
                if values is None:
                    add_result(rows, t, W, R, "dyson_W2", estimate, fast_wall,
                               f"quadrature/cutoff refinement max coefficient change {fast_error:.3g}")
                else:
                    variance_exact = arb(W**2) / 12
                    c2_exact = variance_exact * (values["vertex"][i] - values["self"][i])
                    center = 1 - values["free"][i] - c2_exact
                    err2 = errors["free"] + variance_exact * (errors["vertex"] + errors["self"])
                    lo, hi, remainder = bounded_probability(center, err2, W, t, 2)
                    add_result(rows, t, W, R, "dyson_W2", float(center),
                               sum(walls[key] for key in ("free", "self", "vertex")),
                               f"Taylor remainder {remainder:.8g}; numerical error <= {upper(err2):.5g}",
                               (lo, hi))
                    m4 = -arb(W**4) / 120
                    c4 = variance_exact**2 * (values["cross"][i] + values["other"][i])
                    c4 += m4 * values["k4"][i]
                    err4 = err2 + variance_exact**2 * (errors["cross"] + errors["other"])
                    err4 += abs(m4) * errors["k4"]
                    lo, hi, remainder = bounded_probability(center - c4, err4, W, t, 4)
                    add_result(rows, t, W, R, "dyson_W4", float(center - c4), graph_wall,
                               f"Taylor remainder {remainder:.8g}; numerical error <= {upper(err4):.5g}",
                               (lo, hi))
                    cumulant4 = survival_resum(
                        p0[i], c2 / p0[i] + float(c4) / p0[i] - (c2 / p0[i])**2 / 2
                    )
                    add_result(rows, t, W, R, "log_survival_W4", cumulant4, graph_wall,
                               "uncontrolled log-survival expansion; empty on overflow")
                cumulant2 = survival_resum(p0[i], c2 / p0[i])
                add_result(rows, t, W, R, "log_survival_W2", cumulant2, fast_wall,
                           "uncontrolled log-survival expansion; empty on overflow")
    all_diagnostics = list(dict.fromkeys(key for row in diagnostics for key in row))
    save("coefficients.csv", all_diagnostics, diagnostics)
    save("results.csv", COLUMNS, rows)


def fgr():
    """Exponentiate the complex, momentum-diagonal second-order self-energy."""
    from scipy.fft import ifft2
    from scipy.special import jv

    with open("coefficients.csv") as stream:
        coefficients = list(csv.DictReader(stream))
    with open("results.csv") as stream:
        rows = [row for row in csv.DictReader(stream)
                if row["variant"] not in ("exp_self_plus_vertex", "fgr_plus_vertex")]
    for t in (time for time in CORE_TIMES if time <= 16):
        coeff = {int(row["R"]): row for row in coefficients if float(row["t"]) == t}
        start = perf_counter()
        n = 1 << (ceil(8 * t + 2 * max(RADII) + 24) - 1).bit_length()
        hopping = -2 * np.cos(2 * np.pi * np.arange(n) / n)
        energy = hopping[:, None] + hopping[None, :]
        u, w = legendre(max(20, ceil(6 * t) + 12))
        u *= t
        w *= t
        weight = w * (t - u) * jv(0, 2 * u)**2
        damping = np.zeros_like(energy, dtype=np.complex128)
        for delay, factor in zip(u, weight):
            damping += factor * np.exp(1j * energy * delay)
        clean = np.exp(-1j * energy * t)
        free = ifft2(clean, workers=1)
        slope = ifft2(clean * damping, workers=1)
        indices = {r: np.arange(-r, r + 1) % n for r in RADII}
        for r, idx in indices.items():
            box = np.ix_(idx, idx)
            self_term = 2 * np.vdot(free[box], slope[box]).real
            assert abs(self_term - float(coeff[r]["self_term"])) < 1e-10
        shared = perf_counter() - start
        for W in W_GRID:
            start = perf_counter()
            variance = W**2 / 12
            evolved = ifft2(clean * np.exp(-variance * damping), workers=1)
            for R, idx in indices.items():
                survival = np.sum(np.abs(evolved[np.ix_(idx, idx)])**2)
                estimate = 1 - survival - variance * float(coeff[R]["vertex"])
                add_result(rows, t, W, R, "fgr_plus_vertex", estimate,
                           shared + perf_counter() - start,
                           "uncontrolled complex self-energy exponential; bare vertex")
    save("results.csv", COLUMNS, rows)


def checks():
    # W=0, independent Chebyshev propagation with shared locality machinery.
    ts = np.array([.25, .5, 1., 2., 4.])
    free_check = max(
        np.max(np.abs(
            [1 - second(t)[0][i] for t in ts]
            - anderson.escape_samples(0., R, "A", ts, 1, eps=1e-13)[0]
        )) for i, R in enumerate(RADII)
    )
    assert free_check < 3e-13
    print(f"Free check versus shared Chebyshev for three radii: max |difference|={free_check:.3g}")
    # To leading order in t, one hop contributes t^2*sinc^2((v_x-v_0)t/2).
    # At exact W^2 t^4 and W^4 t^6, extra hops are impossible.
    for t in (1 / 16, 1 / 32):
        values, _, _, _ = graph_data(t, 7, 9)
        c2_esc = float((values["self"][0] - values["vertex"][0]) / 12)
        c4_esc = float(
            -(values["cross"][0] + values["other"][0]) / 144 + values["k4"][0] / 120
        )
        scaled2, scaled4 = c2_esc / t**4, c4_esc / t**6
        assert abs(scaled2 / (-1 / 18) - 1) < 30 * t**2
        assert abs(scaled4 / (1 / 1350) - 1) < 30 * t**2
        print(f"t={t:g}: W2/t^4={scaled2:.10g} (limit {-1 / 18:.10g}), "
              f"W4/t^6={scaled4:.10g} (limit {1 / 1350:.10g})")
    # Total probability is one. Very short t makes R=10 indistinguishable from all space.
    t = .25
    values, _, _, _ = graph_data(t, 7, 10)
    cancellation = abs(float(values["self"][-1] - values["vertex"][-1]))
    fourth = max(abs(float(values["k4"][-1])),
                 abs(float(values["cross"][-1] + values["other"][-1])))
    assert cancellation < 2e-14 and fourth < 2e-13
    print(f"Near-total norm at t=.25,R=10: linear combinations cancel to "
          f"{cancellation:.3g} at W2 and {fourth:.3g} at W4.")


def monte_carlo(w, n, t_max):
    # Reuse the same Chebyshev amplitudes for every radius and time of a given W.
    t = np.array([time for time in CORE_TIMES if time <= t_max])
    R = RADII[-1]
    eps = 1e-12
    a = anderson.spectral_radius_bound(w)
    K = anderson.cheb_order(a * max(t), eps)
    L = (K + 1) // 2 + R + 1
    k = np.arange(K + 1)
    from scipy.special import jv
    ck = 2 * (-1j)**(k % 4) * jv(k, a * t[:, None])
    ck[:, 0] *= .5
    ck = np.ascontiguousarray(ck)
    init = anderson.initial_state(R, "A")
    rng = np.random.default_rng(20261204 + w)
    samples = np.empty((n, len(RADII), t.size))
    start = perf_counter()
    for i in range(n):
        v = anderson.sample_potential((2 * L + 1, 2 * L + 1), w, rng)
        moments = anderson.cheb_box_moments(v, init, R, K, a).reshape(K + 1, -1)
        psi = (ck @ moments).reshape(-1, 2 * R + 1, 2 * R + 1)
        for j, r in enumerate(RADII):
            box = slice(R - r, R + r + 1)
            samples[i, j] = 1 - (np.abs(psi[:, box, box])**2).sum(axis=(1, 2))
    wall = perf_counter() - start
    mean = samples.mean(axis=0)
    sd = samples.std(axis=0, ddof=1)
    rows = [dict(W=w, R=r, t=time, P_esc=mean[j, p],
                 stderr=sd[j, p] / np.sqrt(n), n_samples=n, K=K, L=L, wall_s=wall)
            for j, r in enumerate(RADII) for p, time in enumerate(t)]
    save(f"mc_W{w}.csv", list(rows[0]), rows)
    print(f"W={w}, n={n}, t_max={t_max}, K={K}, L={L}: {wall:.3f}s", flush=True)


def comparison():
    reference = {}
    paths = [ROOT / "reference" / name for name in ("reference_v0.csv", "reference.csv")]
    paths.extend(Path(f"mc_W{w}.csv") for w in W_GRID)
    for path in paths:
        if not path.exists():
            continue
        with open(path) as stream:
            for row in csv.DictReader(stream):
                if row["t"] == "inf" or row.get("init", "A") != "A" or row.get("dist", "uniform") != "uniform":
                    continue
                key = (float(row["W"]), int(row["R"]), float(row["t"]))
                n = float(row["n_samples"])
                if key not in reference or n >= float(reference[key]["n_samples"]):
                    reference[key] = dict(row, source=path.name)
    with open("results.csv") as stream:
        rows = list(csv.DictReader(stream))
    comparisons = []
    for row in rows:
        key = (float(row["W"]), int(row["R"]), float(row["t"]))
        if key not in reference or not row["P_esc"]:
            continue
        ref = reference[key]
        error = float(row["P_esc"]) - float(ref["P_esc"])
        comparisons.append(dict(
            W=row["W"], R=row["R"], t=row["t"], variant=row["variant"], PT=row["P_esc"],
            reference=ref["P_esc"], reference_stderr=ref["stderr"], n=ref["n_samples"],
            reference_source=ref["source"], error=error,
        ))
    save("comparison.csv", list(comparisons[0]), comparisons)


def kinetic():
    from scipy.special import jv

    rows = []
    for t in (4., 8., 16., 32., 64., 128., 256.):
        u, w = legendre(int(7 * t) + 32)
        gap = jv(0, 2 * t * u)**2
        rows.append(dict(t=t, D_over_t=t * (w * (1 - u)) @ gap,
                         G_over_t=t * (w * (1 - u)) @ (gap**2)))
    save("kinetic.csv", list(rows[0]), rows)


def windows():
    """Uniform bound using standard configuration for all t <= x/W, W >= 1."""
    for order, product, tolerance in ((2, .083, 1e-6), (4, .335, 1e-6),
                                       (2, .83, 1e-2), (4, 1.55, 1e-2)):
        product = float(np.nextafter(product, np.inf))
        # configure's first acceptable q and cutoff cannot grow at smaller t.
        q, cutoff = configure(product, "standard")
        distance = max(2 * cutoff, cutoff + max(RADII))
        x = arb(product)
        errors = [arithmetic_error(product, q, cutoff, distance, n) for n in (0, 2, 4)]
        for i, n in ((1, 2), (2, 4)):
            # Each branch's quadrature defect is at most the configuration goal.
            errors[i] += arb("2e-8") * (1 + 2 * arb("1.000000000001")**n)
        numeric = errors[0] + x**2 * errors[1] / 6
        if order == 4:
            numeric += (arb(3) / 144 + arb(1) / 120) * (2 * x)**4 * errors[2] / 24
        remainder = x**(order + 2) / (2 * factorial(order + 2))
        assert upper(numeric + remainder) < tolerance
        print(f"W{order}, Wt <= {product:g}, q <= {q}, L <= {cutoff}: "
              f"numerical <= {upper(numeric):.9g}, total <= {upper(numeric + remainder):.9g}")


def refinement():
    for t in (.25, .5, 1., 2.):
        q, cutoff = configure(t, "tight")
        values, errors, _, wall = graph_data(t, q, cutoff)
        print(f"t={t:g}, q={q}, L={cutoff}, wall={wall:.3f}s", flush=True)
        for i, r in enumerate(RADII):
            quartic = (values["cross"][i] + values["other"][i]) / 144 - values["k4"][i] / 120
            err = (errors["cross"] + errors["other"]) / 144 + errors["k4"] / 120
            print(f"  R={r}: P_in W4 coefficient {float(quartic):+.12e}; error <= {upper(err):.6g}",
                  flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=("pt", "check", "mc", "compare", "kinetic", "refine", "fgr",
                                         "windows"))
    parser.add_argument("--w", type=int, choices=W_GRID)
    parser.add_argument("--n", type=int, default=800)
    parser.add_argument("--t-max", type=float, default=8)
    args = parser.parse_args()
    if args.task == "mc":
        if args.w is None or args.n < 2 or not .25 <= args.t_max <= 16:
            parser.error("mc requires --w, --n >= 2 and .25 <= --t-max <= 16")
        monte_carlo(args.w, args.n, args.t_max)
    else:
        dict(pt=compute, check=checks, compare=comparison, kinetic=kinetic,
             refine=refinement, fgr=fgr, windows=windows)[args.task]()
