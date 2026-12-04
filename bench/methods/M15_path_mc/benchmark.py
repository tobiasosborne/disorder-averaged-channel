"""Reproduce the benchmark, all output paths relative to this method directory."""

import csv
from collections import Counter, defaultdict
from itertools import product
from math import ceil, exp, factorial, log, sqrt
from pathlib import Path
import sys
from time import perf_counter

import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_jacobi, roots_legendre

from path_mc import (bridge_proposal, dimer_escape, draw, evaluate,
                     free_escape, rounding_allowance)

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "common"))
import anderson

WS = [1, 2, 4, 8, 16]
RS = [0, 3]
TS = [.25, .5, 1, 1.25, 1.5, 1.75, 2, 2.25, 2.5, 3, 4]
FITTED_GRID = {(1, 0): 1.5, (1, 3): 1.75, (2, 0): 1.5, (2, 3): 1.75, (4, 0): 1.25}
EPS = .01
DELTA = .01
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")


def write_csv(name, rows):
    with open(name, "w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def read_csv(name):
    with open(name, newline="") as stream:
        return list(csv.DictReader(stream))


def dimer_path_sum(t, w, max_hops, order):
    """Enumerate all matching endpoint path pairs with total hops <= max_hops."""
    times = [(np.array([t]), np.array([1.0]))]
    for n in range(1, max_hops + 1):
        a, b = n//2 + 1, (n + 1)//2
        x, weights = roots_jacobi(order, b - 1, a - 1)
        times.append((t*(x + 1)/2, weights / weights.sum()))
    sums = np.zeros(2)
    for n in range(max_hops + 1):
        s, sw = times[n]
        for m in range(n % 2, max_hops - n + 1, 2):
            u, uw = times[m]
            f = np.sinc(w * (s[:, None] - u[None, :]) / (2*np.pi))**2
            weight = (-1)**((n - m)//2) * t**(n + m) / (factorial(n)*factorial(m))
            sums[n % 2] += weight * (sw @ f @ uw)
    return sums


def dimer_disorder_average(t, w, order):
    x, weights = roots_legendre(order)
    p = np.zeros(2)
    for i, a in enumerate(w*x/2):
        for j, b in enumerate(w*x/2):
            e, v = eigh([[a, -1.0], [-1.0, b]])
            u = v @ (np.exp(-1j*t*e) * v[0])
            p += weights[i]*weights[j]/4 * np.abs(u)**2
    return p


def simplex_grid(n, t, order):
    """Product of beta rules for a uniform simplex, using stick breaking."""
    nodes, weights = [], []
    for remaining in range(n, 0, -1):
        x, y = roots_jacobi(order, remaining - 1, 0)
        nodes.append((x + 1)/2)
        weights.append(y / y.sum())
    sticks = np.array(list(product(*nodes)))
    quad_weights = np.prod(np.array(list(product(*weights))), axis=1)
    left = np.column_stack((np.ones(len(sticks)), (1-sticks).cumprod(axis=1)))
    durations = np.column_stack((sticks*left[:, :-1], left[:, -1])) * t
    return durations, quad_weights


def lattice_path_sum(t, w, radius, max_hops, order):
    """Enumerate directions and group path pairs by site visit multiplicities."""
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
    by_endpoint = []
    for n in range(max_hops + 1):
        observed = defaultdict(Counter)
        for steps in product(directions, repeat=n):
            x = y = 0
            profile = Counter({(0, 0): 1})
            for dx, dy in steps:
                x += dx
                y += dy
                profile[x, y] += 1
            if max(abs(x), abs(y)) > radius:
                observed[x, y][tuple(sorted(profile.items()))] += 1
        by_endpoint.append(observed)

    grids = [simplex_grid(n, t, order) for n in range(max_hops + 1)]

    def local_times(grid, profile):
        totals = {}
        index = 0
        for site, count in profile:
            totals[site] = grid[:, index:index+count].sum(axis=1)
            index += count
        return totals

    answer = 0.0
    for n in range(max_hops//2 + 1):
        a, aw = grids[n]
        for m in range(n, max_hops-n+1, 2):
            b, bw = grids[m]
            coef = (2 if n != m else 1) * (-1)**((n-m)//2)
            coef *= t**(n+m)/(factorial(n)*factorial(m))
            for e in by_endpoint[n].keys() & by_endpoint[m].keys():
                for ap, ac in by_endpoint[n][e].items():
                    at = local_times(a, ap)
                    for bp, bc in by_endpoint[m][e].items():
                        bt = local_times(b, bp)
                        f = np.ones((len(a), len(b)))
                        for site in at.keys() | bt.keys():
                            plus = at[site][:, None] if site in at else 0
                            minus = bt[site][None, :] if site in bt else 0
                            f *= np.sinc(w * (plus-minus)/(2*np.pi))
                        answer += coef * ac * bc * (aw @ f @ bw)
    return answer


def check_bridge_mass(t, radius, depth):
    """Enumerate direction strings and compare endpoint/binomial weights at toy depth."""
    end = Counter({(0, 0): 1})
    by_order = [end]
    for _ in range(depth):
        end = Counter()
        for (x, y), count in by_order[-1].items():
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                end[x + dx, y + dy] += count
        by_order.append(end)
    for n, endpoints in enumerate(by_order):
        for (x, y), count in endpoints.items():
            from math import comb
            assert count == comb(n, (n+x+y)//2)*comb(n, (n+x-y)//2)
    exact = 0.0
    for n, ends in enumerate(by_order):
        for m, others in enumerate(by_order):
            for x, y in ends.keys() & others.keys():
                if max(abs(x), abs(y)) > radius:
                    exact += ends[x, y]*others[x, y]*t**(n+m)/(factorial(n)*factorial(m))
    prop = bridge_proposal(t, radius, "out")
    assert abs(exact - prop.mass) < 1e-14


def validate():
    lines = []
    check_bridge_mass(.01, 0, 8)
    for t, w in [(.25, 1), (.5, 4), (.7, 16)]:
        path = dimer_path_sum(t, w, 16, 24)
        refined = dimer_path_sum(t, w, 16, 32)
        direct = dimer_disorder_average(t, w, 30)
        tail = (2*t)**17 / factorial(17) / (1 - 2*t/18)
        discrepancy = np.max(np.abs(path-direct))
        block_error = abs(float(dimer_escape(t, w)) - direct[1])
        message = (f"dimer t={t} W={w} Pesc={path[1]:.12f}, pair vs ED {discrepancy:.3g}, "
                   f"hop tail {tail:.3g}, simplex refinement {np.max(abs(refined-path)):.3g}, "
                   f"ball block vs ED {block_error:.3g}")
        assert discrepancy < 1e-6 and block_error < 1e-12
        lines.append(message)
    for i, (t, r, variant) in enumerate([(.5, 0, "poisson"), (.5, 0, "bridge"),
                                       (1, 0, "blocked"), (1, 3, "bridge")]):
        result = evaluate(t, 0, r, 500_000, 54321+i, variant, "out" if variant == "poisson" else "auto")
        exact = float(free_escape(t, r))
        assert abs(result["estimate"] - exact) <= result["h"]
        lines.append(f"free {variant} t={t} R={r} MC={result['estimate']:.9g}, "
                     f"exact={exact:.9g}, Hoeffding={result['h']:.4g}")
    t = .05
    hoptail = (8*t)**7 / factorial(7) / (1 - 8*t/8)
    for w in (0, 16):
        p = lattice_path_sum(t, w, 0, 6, 3)
        p4 = lattice_path_sum(t, w, 0, 6, 4)
        assert abs(p4-p) < 1e-10
        if w == 0:
            assert abs(float(free_escape(t, 0)) - p4) < hoptail
        lines.append(f"lattice total hops <=6, t={t} W={w}, Pesc={p4:.12f}, "
                     f"refinement={abs(p4-p):.3g}, hop tail={hoptail:.3g}")
    Path("validation.txt").write_text("\n".join(lines)+"\n")
    print("\n".join(lines), flush=True)


def warmup():
    evaluate(.5, 4, 0, 1000, 12, "blocked_center")
    evaluate(.5, 4, 0, 1000, 13, "poisson", "out")


def pilot():
    warmup()
    rows = []
    for iw, w in enumerate(WS):
        for ir, r in enumerate(RS):
            for it, t in enumerate(TS):
                for iv, variant in enumerate(["bridge", "blocked", "blocked_center", "poisson"]):
                    if variant == "poisson" and (w not in (1, 8, 16) or t not in (.5, 1, 1.5, 2, 3)):
                        continue
                    seed = 120000 + 10000*iw + 1000*ir + 10*it + iv
                    stats = evaluate(t, w, r, 200_000, seed, variant,
                                     "out" if variant == "poisson" else "auto")
                    rows.append(dict(W=w, R=r, t=t, variant=variant, seed=seed, **stats))
            print(f"pilot W={w} R={r} complete", flush=True)
    write_csv("pilot.csv", rows)


def reference():
    rows = []
    rng = np.random.default_rng(1284)
    for w in WS:
        start = perf_counter()
        a = anderson.spectral_radius_bound(w)
        k = anderson.cheb_order(a * max(TS), 1e-11)
        rmax = max(RS)
        ldom = ceil((k - 1)/2) + rmax + 1
        size = 2*ldom + 1
        init = anderson.initial_state(rmax, "A")
        n = 3000
        data = np.empty((n, len(RS), len(TS)))
        for j in range(n):
            v = anderson.sample_potential((size, size), w, rng)
            moments = anderson.cheb_box_moments(v, init, rmax, k, a)
            for ir, r in enumerate(RS):
                sub = moments[:, rmax-r:rmax+r+1, rmax-r:rmax+r+1]
                data[j, ir] = 1 - anderson.pin_from_moments(sub, TS, a)
        for ir, r in enumerate(RS):
            for it, t in enumerate(TS):
                x = data[:, ir, it]
                rows.append(dict(W=w, R=r, t=t, N=n, P_esc=x.mean(),
                                 se=x.std(ddof=1)/sqrt(n),
                                 eb99=anderson.empirical_bernstein_halfwidth(x) + 3e-11))
        print(f"Chebyshev reference W={w} {perf_counter()-start:.2f}s", flush=True)
    write_csv("reference_check.csv", rows)


def abs_importance():
    warmup()
    rows = []
    for w in (1, 8, 16):
        for t in (1., 1.5, 2., 3.):
            for r in RS:
                start = perf_counter()
                prop = bridge_proposal(t, r)
                args = (t, w, r, prop.cutoff, prop.endpoint_cdf, prop.coordinates, prop.hop_cdfs)
                seed = 240000 + 1000*w + 100*int(2*t) + r
                n = 200_000
                independent = draw(*args, n, seed, False, prop.region == "in", False, n)
                raw = independent[0]
                z = np.abs(raw).mean()
                target = max(64, min(30_000, int(1_000_000*z)))
                q = log(8/DELTA)
                az = sqrt(2 * np.abs(raw).var(ddof=1) * q/n) + 7*q/(3*(n-1))
                abs_draw = draw(*args, 6_000_000, seed+1, False, prop.region == "in",
                                False, target, True)
                _, _, accepted, _, proposed, positive, _, _ = abs_draw
                if accepted != target:
                    raise RuntimeError("absolute sampler exhausted proposal cap")
                mu = 2*positive/target - 1
                amu = sqrt(2*log(4/DELTA)/target)
                coeff = prop.mass if prop.region == "out" else -prop.mass
                base = 0.0 if prop.region == "out" else 1.0
                center = base + coeff*z*mu
                corners = [base+coeff*zz*mm
                           for zz in (max(0, z-az), min(1, z+az))
                           for mm in (max(-1, mu-amu), min(1, mu+amu))]
                tail = prop.tail + rounding_allowance(t, prop.mass, prop.cutoff)
                raw_var = raw.var(ddof=1)
                # Factor relative to ordinary MC at equal proposal cost, assuming Z known.
                price_ratio = z*(1-mu**2)/raw_var
                rows.append(dict(W=w, R=r, t=t, estimate=center, lo=min(corners)-tail,
                                 hi=max(corners)+tail, wall=perf_counter()-start,
                                 z=z, abs_sign=mu, proposed=proposed, price_ratio=price_ratio,
                                 accepted=accepted, n_normalizer=n, region=prop.region))
        write_csv("absolute.csv", rows)
        print(f"absolute proposal W={w} complete", flush=True)


def n_needed(sd, bound, allowance, empirical):
    target = EPS - allowance
    if target <= 0:
        return np.inf
    if not empirical:
        return ceil(2 * bound**2 * log(2/DELTA) / target**2)
    a = sqrt(2 * sd**2 * log(4/DELTA))
    b = 14 * bound * log(4/DELTA)/3
    return 1 + ceil(((a + sqrt(a*a + 4*target*b))/(2*target))**2)


def calibrate():
    warmup()
    rows = []
    for iw, w in enumerate(WS):
        for ir, r in enumerate(RS):
            for it, t in enumerate(TS):
                if not 0.5 <= t <= 2.5:
                    continue
                for iv, variant in enumerate(("blocked", "blocked_center")):
                    seed = 260000 + 1000*iw + 100*ir + 2*it + iv
                    n = 60_000
                    result = evaluate(t, w, r, n, seed, variant)
                    rows.append(dict(W=w, R=r, t=t, variant=variant, n=n,
                                     wall=result["wall"], cpu=result["cpu"]))
    write_csv("calibration.csv", rows)


def projections(pilot_rows):
    calibration = {(x["W"], x["R"], x["t"], x["variant"]): x
                   for x in read_csv("calibration.csv")} if Path("calibration.csv").exists() else {}
    rows = []
    for row in pilot_rows:
        if row["variant"] not in ("blocked", "blocked_center", "blocked_fitted"):
            continue
        w, r, t = int(row["W"]), int(row["R"]), float(row["t"])
        timing = calibration.get((row["W"], row["R"], row["t"], row["variant"]), row)
        n = int(timing["n"])
        cost = float(timing["wall"])/n
        cpu = float(timing.get("cpu", "nan"))/n
        sd, bound, allowance = (float(row[key]) for key in ("sd", "envelope", "allowance"))
        nh, ne = [n_needed(sd, bound, allowance, e) for e in (False, True)]
        rows.append(dict(W=w, R=r, t=t, variant=row["variant"], nh=nh, ne=ne,
                         seconds_hoeffding=nh*cost, seconds_eb=ne*cost, seconds_per_draw=cost,
                         cpu_seconds_hoeffding=nh*cpu, cpu_seconds_eb=ne*cpu, cpu_per_draw=cpu))
    return rows


def frontier(w, r):
    warmup()
    rows = projections(read_csv("pilot.csv"))
    plans = []
    budget = 420.0
    for t in reversed(TS):
        if t == FITTED_GRID.get((w, r)):
            continue
        here = [x for x in rows if (x["W"], x["R"], x["t"]) == (w, r, t)]
        pick = min(here, key=lambda x: x["seconds_eb"])
        # Independent confirmation at fixed N. Pilot and frontier seeds are disjoint.
        cost = pick["seconds_eb"] * 1.10
        if t >= 1 and cost < budget and pick["ne"] > 160_000:
            plans.append((t, pick["variant"], ceil(pick["ne"]*1.10)))
            budget -= cost
    estimates = []
    for j, (t, variant, n) in enumerate(reversed(plans)):
        seed = 330000 + 1000*w + 100*r + j
        stats = evaluate(t, w, r, n, seed, variant)
        estimates.append(dict(W=w, R=r, t=t, variant=variant+"_frontier", seed=seed, **stats))
        write_csv(f"frontier_{w}_{r}.csv", estimates)
        print(f"frontier W={w} R={r} t={t} N={n} EB={stats['eb']:.5g} "
              f"wall={stats['wall']:.2f}s CPU={stats['cpu']:.2f}s", flush=True)


def fitted(w, r):
    warmup()
    t = FITTED_GRID[w, r]
    # Here every sinc is nonnegative, so the original pilot provides E_q[F].
    if w*t/2 >= np.pi:
        raise ValueError("mean absolute influence would not give mean influence")
    training = next(x for x in read_csv("pilot.csv") if x["W"] == str(w) and x["R"] == str(r)
                    and float(x["t"]) == t and x["variant"] == "blocked")
    beta = float(training["absmean"])
    seed = 420000 + 1000*w + 100*r
    variant = "blocked_fitted"
    probe = evaluate(t, w, r, 200_000, seed, variant, fitted_beta=beta)
    rows = [dict(W=w, R=r, t=t, variant=variant, seed=seed, beta=beta, **probe)]
    path = f"fitted_{w}_{r}.csv"
    write_csv(path, rows)
    n = ceil(1.10*n_needed(probe["sd"], probe["envelope"], probe["allowance"], True))
    cost = n*probe["wall"]/probe["n"]
    print(f"fitted W={w} R={r} t={t} beta={beta:.5g} predicted {cost:.2f}s for N={n}", flush=True)
    if cost < 420:
        stats = evaluate(t, w, r, n, seed+1, variant, fitted_beta=beta)
        rows.append(dict(W=w, R=r, t=t, variant=variant+"_frontier", seed=seed+1, beta=beta, **stats))
        write_csv(path, rows)
        print(f"fitted W={w} R={r} t={t} N={n} EB={stats['eb']:.5g} "
              f"wall={stats['wall']:.2f}s CPU={stats['cpu']:.2f}s", flush=True)


def fitted_rows():
    rows = []
    for w, r in FITTED_GRID:
        path = Path(f"fitted_{w}_{r}.csv")
        if path.exists():
            rows.extend(read_csv(path))
    return rows


def interval(center, halfwidth):
    lo, hi = max(0., center-halfwidth), min(1., center+halfwidth)
    return (lo, hi) if lo <= hi else (0., 1.)


def summarize():
    pilot_rows = read_csv("pilot.csv") + fitted_rows()
    write_csv("projections.csv", projections(pilot_rows))
    rows = pilot_rows.copy()
    for w in WS:
        for r in RS:
            path = Path(f"frontier_{w}_{r}.csv")
            if path.exists():
                rows.extend(read_csv(path))
    out = []
    for row in rows:
        center, width = float(row["estimate"]), float(row["eb"])
        # EB alone gives delta=.01 without selecting between two concentration bounds.
        lo, hi = interval(center, width)
        notes = (f"delta=0.01 pointwise EB; n={row['n']}; cap={row['k']}; {row['region']}; "
                 f"EB={width:.6g}; Hoeffding={float(row['h']):.6g}; "
                 f"signed_raw_over_absolute={float(row['sign']):.6g}")
        if "beta" in row:
            notes += f"; fitted_beta={float(row['beta']):.8g}"
        out.append(dict(zip(HEADER, ["M15_path_mc", row["variant"], "uniform", row["W"], row["R"],
                                     "A", row["t"], center, lo, hi, "rigorous-probabilistic",
                                     row["wall"], notes])))
    for row in read_csv("absolute.csv"):
        lo, hi = max(0., float(row["lo"])), min(1., float(row["hi"]))
        if lo > hi:
            lo, hi = 0., 1.
        out.append(dict(zip(HEADER, ["M15_path_mc", "absolute_importance", "uniform", row["W"], row["R"],
                                     "A", row["t"], row["estimate"], lo, hi,
                                     "rigorous-probabilistic", row["wall"],
                                     f"delta=0.01 product interval; signs={row['accepted']}; "
                                     f"normalizer draws={row['n_normalizer']}; {row['region']}"])))
    write_csv("results.csv", out)


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    pilot_rows = read_csv("pilot.csv") + fitted_rows()
    reference_rows = {(int(x["W"]), int(x["R"]), float(x["t"])): float(x["P_esc"])
                      for x in read_csv("reference_check.csv")}
    fig, axes = plt.subplots(1, 3, figsize=(12.2, 3.8), layout="constrained")
    for w in WS:
        rows = [x for x in pilot_rows if x["variant"] == "bridge" and x["W"] == str(w)
                and x["R"] == "0" and float(x["t"]) <= 3]
        ts = [float(x["t"]) for x in rows]
        probabilities = [reference_rows[w, 0, t] for t in ts]
        sign = [(p if x["region"] == "out" else 1-p)/(float(x["mass"])*float(x["absmean"]))
                for x, p in zip(rows, probabilities)]
        axes[0].semilogy(ts, sign, ".-", label=f"W = {w}")
        axes[1].semilogy(ts, [float(x["sd"]) for x in rows], ".-")
    rates = projections(pilot_rows)
    for r, line in ((0, "-"), (3, "--")):
        for w, color in zip((1, 8, 16), ("C0", "C3", "C4")):
            ts = [t for t in TS if .5 <= t <= 2.5]
            costs = [min(x["seconds_eb"] for x in rates if (x["W"], x["R"], x["t"]) == (w, r, t))
                     for t in ts]
            axes[2].semilogy(ts, costs, "."+line, color=color, label=f"W = {w}, R = {r}")
    axes[2].axhline(600, color=".4", linewidth=1)
    for ax, title, label in zip(axes, ("Average sign, R = 0", "Single-draw spread, R = 0",
                                      "Projected 0.01 accuracy"),
                                ("Reference probability / absolute mass", "Standard deviation",
                                 "Single-thread wall time (s)")):
        ax.set(title=title, xlabel="Time t", ylabel=label)
        ax.grid(True, which="major", alpha=.25)
    axes[0].legend(fontsize=8)
    axes[2].legend(fontsize=7, loc="lower right")
    fig.savefig("sign_problem.png", dpi=170)
    plt.close(fig)


def metrics():
    pilot_rows = read_csv("pilot.csv") + fitted_rows()
    projected = projections(pilot_rows)
    refs = {(int(x["W"]), int(x["R"]), float(x["t"])): x for x in read_csv("reference_check.csv")}
    for w in WS:
        for r in RS:
            path = Path(f"frontier_{w}_{r}.csv")
            candidates = [x for x in pilot_rows if x["W"] == str(w) and x["R"] == str(r)]
            if path.exists():
                candidates.extend(read_csv(path))
            good = [x for x in candidates if float(x["eb"]) <= EPS]
            best = max(good, key=lambda x: (float(x["t"]), -float(x["eb"])))
            t = float(best["t"])
            ref = refs[w, r, t]
            costs = {key: max((t for t in TS if min(x[key] for x in projected
                     if (x["W"], x["R"], x["t"]) == (w, r, t)) <= 600), default=None)
                     for key in ("seconds_hoeffding", "seconds_eb", "cpu_seconds_hoeffding", "cpu_seconds_eb")}
            print(f"frontier W={w} R={r} actual t={t} P={float(best['estimate']):.7g} "
                  f"hw={float(best['eb']):.4g} H={float(best['h']):.4g} "
                  f"ref={float(ref['P_esc']):.7g} se={float(ref['se']):.3g} "
                  f"N={best['n']} wall={float(best['wall']):.2f}s {costs}")
    for w in (1, 8, 16):
        rows = [x for x in pilot_rows if x["variant"] == "bridge" and x["W"] == str(w)
                and x["R"] == "0" and float(x["t"]) in (1, 1.5, 2, 3, 4)]
        for x in rows:
            t = float(x["t"])
            p = float(refs[w, 0, t]["P_esc"])
            sign = (p if x["region"] == "out" else 1-p)/(float(x["mass"])*float(x["absmean"]))
            print(f"sign W={w} t={t} samp={float(x['sign']):.3g} ref_based={sign:.3g} "
                  f"sd={float(x['sd']):.3g} Z={float(x['absmean']):.3g} "
                  f"cost={float(x['wall'])/int(x['n']):.3g} P={float(x['estimate']):.4g} EB={float(x['eb']):.4g}")


def replay(filename, index):
    row = read_csv(filename)[int(index) - 1]
    warmup()
    beta = float(row["beta"]) if "beta" in row else None
    result = evaluate(float(row["t"]), int(row["W"]), int(row["R"]), int(row["n"]),
                      int(row["seed"]), row["variant"].removesuffix("_frontier"), row["region"], beta)
    for key in ("estimate", "eb", "h"):
        print(f"{key} measured={result[key]:.16g} recorded={float(row[key]):.16g}")
        if not np.isclose(result[key], float(row[key]), rtol=1e-12, atol=1e-13):
            raise RuntimeError(f"replay mismatch in {key}")


if __name__ == "__main__":
    stage = sys.argv[1]
    if stage.startswith("frontier-"):
        _, w, r = stage.split("-")
        frontier(int(w), int(r))
    elif stage.startswith("fitted-"):
        _, w, r = stage.split("-")
        fitted(int(w), int(r))
    elif stage == "replay":
        replay(*sys.argv[2:])
    else:
        {"validate": validate, "pilot": pilot, "reference": reference, "calibrate": calibrate,
         "absolute": abs_importance, "summarize": summarize, "plot": plot, "metrics": metrics}[stage]()
