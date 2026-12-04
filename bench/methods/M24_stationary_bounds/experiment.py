"""Reproduce the stationary, resolvent and Carathéodory–Toeplitz certificates."""
import csv
from decimal import Decimal
import json
from math import atan, hypot, log1p
from pathlib import Path
import resource
import sys
from time import perf_counter

from flint import arb, ctx
import numpy as np
from scipy.integrate import quad
from scipy.special import j0

from certificates import edge, high_disorder, probability_text
from krein import band
from spatial import rank_bound
from moments import (BENCH, JointMoments, Q, filter_polynomial, gap_moments, integrate,
                     principal, scalar_entry, stationary_gram)

sys.path.insert(0, str(BENCH/"common"))
from anderson import pinf_ed_samples  # noqa: E402

ctx.prec = 280
ctx.threads = 1

METHOD = "M24_stationary_bounds"
WIDTHS = (4, 8, 16, 32, 64)
RADII = (0, 3)
LEVELS = (2, 4, 6)
TIMES = (2, 4, 8)
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")


def add_row(rows, variant, w, radius, time, low, high, seconds, notes):
    lo = probability_text(low, False)
    hi = probability_text(high, True)
    assert Decimal(lo) <= Decimal(hi)
    rows.append([METHOD, variant, "uniform", w, radius, "A", time, "", lo, hi,
                 "rigorous", f"{seconds:.6g}", notes])


def retention_ceiling(matrix, size):
    if size == 1:
        return arb(matrix[0, 0])
    # Dual of max A01, 0 <= A <= C. In normalized coordinates the dual
    # PSD multiplier is the positive part of C^(1/2) E01^sym C^(1/2).
    a, b, d = (arb(matrix[i, j]) for i, j in ((0, 0), (0, 1), (1, 1)))
    assert a > 0 and d > 0 and a*d > b*b
    return (b+(a*d).sqrt())/2


def aux_bound(moments, n, box_moments):
    h = filter_polynomial(moments, n)
    assert h(0) == 1
    a = arb(integrate(h, moments))
    d = arb(integrate(h, box_moments))
    return (a*d).sqrt()


def m11_volume_floor(w, radius):
    if radius == 0:
        return arb(Q(64)/(168+Q(4*w*w, 3)))
    inverse = 1+sum((w+7)**(2*(radius+1-abs(k))) for k in range(-radius, radius+1))
    return arb(Q(1, inverse))


def m11_caps():
    with (BENCH/"methods/M11_rigorous_bounds/results.csv").open() as stream:
        return {(int(row["W"]), int(row["R"])): Q(*Decimal(row["hi"]).as_integer_ratio())
                for row in csv.DictReader(stream)
                if row["t"] == "inf" and row["bound_type"] == "rigorous"}


def stationarity(rows):
    summaries = []
    m11 = m11_caps()
    for w in (0, *WIDTHS):
        dispatched = perf_counter()
        data = JointMoments(Path(f"moment_{w}.tmp"), w)
        data.validate()
        parse_seconds = perf_counter()-dispatched
        setup_seconds = data.cost[data.max_degree][1]+parse_seconds
        all_gap = gap_moments(w)
        gaussian_nodes, gaussian_weights = principal(all_gap, False)
        assert all(x > 0 for x in gaussian_nodes) and all(x > 0 for x in gaussian_weights)
        if w == 0:
            # Closed free-lattice count <0|H^(2k)|0> = binom(2k,k)^2.
            from math import comb
            for k in range(7):
                assert data.raw.get((0, 2*k, 0, 0), 0)*(8**(2*k)) == comb(2*k, k)**2
            continue
        t0 = perf_counter()
        edge_bound = edge(w)
        rank = high_disorder(w)
        resolvent_seconds = perf_counter()-t0
        return_dual, box_dual = (None, None) if rank is None else rank
        high = arb(1) if return_dual is None else 1-return_dual[0]
        summary = dict(w=w, edge=edge_bound, cost=data.cost, parsing=parse_seconds,
                       resolvent_s=resolvent_seconds,
                       rank_floor=None if rank is None else float(return_dual[0]),
                       rank_s=None if rank is None else str(return_dual[1]),
                       rank_cap=None if rank is None else float(return_dual[2]),
                       rank_box_cap=None if rank is None else float(box_dual[0]),
                       rank_box_s=None if rank is None else str(box_dual[1]), radii={})
        for radius in RADII:
            size = 1 if radius == 0 else 2
            entry = data.matrix(radius)
            box_moments = [entry(2*k, 0, size-1, size-1) for k in range(7)]
            record = {"levels": []}
            best_low = m11_volume_floor(w, radius)
            for n in LEVELS:
                started = perf_counter()
                gap_matrix = stationary_gram(entry, n, size, False)
                joint_matrix = stationary_gram(entry, n, size, True)
                naive = retention_ceiling(gap_matrix, size)
                joint = retention_ceiling(joint_matrix, size)
                aux = aux_bound(all_gap, n, box_moments)
                assert joint.lower() <= naive.upper()
                duration = setup_seconds+perf_counter()-started
                for name, retained in (("stationary_gap", naive),
                                       ("stationary_joint", joint),
                                       ("auxiliary_quadratic", aux)):
                    floor = (1-retained).max(arb(0))
                    add_row(rows, f"{name}_n{n}", w, radius, "inf", floor, arb(1),
                            duration, "Cesaro. Exact local moments and Schur or commutator dual.")
                    best_low = best_low.max(floor)
                record["levels"].append(dict(n=n, gap_floor=float((1-naive).max(arb(0))),
                                             joint_floor=float((1-joint).max(arb(0))),
                                             auxiliary_floor=float((1-aux).max(arb(0))),
                                             joint_raw_cap=float(joint), wall_s=duration))
            started = perf_counter()
            spatial_lo, trial_time, finite_lo = rank_bound(data, radius)
            elapsed = perf_counter()-started
            best_low = best_low.max(spatial_lo)
            add_row(rows, "stationary_spatial_rank", w, radius, "inf", spatial_lo, arb(1),
                    setup_seconds+elapsed, f"Spectral rank inequality. Chebyshev trial time {trial_time}.")
            record["rank_lower"] = float(spatial_lo)
            record["rank_trial_t"] = str(trial_time)
            record["rank_finite_lo"] = float(finite_lo)
            if radius == 0:
                started = perf_counter()
                cap = retention_ceiling(stationary_gram(scalar_entry(all_gap), 11, 1, False), 1)
                floor = 1-cap
                best_low = best_low.max(floor)
                add_row(rows, "stationary_gap_n11", w, radius, "inf", floor, arb(1),
                        perf_counter()-started, "M04 Taylor data. Reproduces M17 Christoffel dual.")
                record["gap_n11"] = float(floor)
            best_hi = high
            if radius == 3 and box_dual is not None:
                best_hi = best_hi.min(box_dual[0])
            best_hi = best_hi.min(arb(m11.get((w, radius), Q(1))))
            record["lo"] = probability_text(best_low, False)
            record["hi"] = probability_text(best_hi, True)
            record["m11_floor"] = float(m11_volume_floor(w, radius))
            record["m11_hi"] = float(m11.get((w, radius), Q(1)))
            floor_power = edge_bound["power"]
            add_row(rows, "stationary_plus_resolvent", w, radius, "inf", best_low, best_hi,
                    setup_seconds+resolvent_seconds,
                    f"Intersection with M11 when available; edge independently gives hi <= 1-10^-{floor_power}")
            summary["radii"][radius] = record
        summaries.append(summary)
        print(f"Stationary W={w}: {[(r, d['lo'], d['hi']) for r, d in summary['radii'].items()]}", flush=True)
    return summaries


def fourier(rows):
    summaries = []
    for w in (0, 1, 4, 8, 16):
        for samples, use_support in ((4, False), (8, False), (8, True)):
            started = perf_counter()
            bands = band(w, samples, TIMES, use_support, grid_size=8193)
            duration = perf_counter()-started
            for time, data in bands.items():
                low, high = data.pop("lo"), data.pop("hi")
                if w == 0:
                    free = arb(1) - arb(2*time).bessel_j(0)**4
                    assert not free < low and not free > high
                    assert abs(float(1-free)-j0(2*time)**4) < 1e-14
                    continue
                suffix = "gap_support" if use_support else "full_circle"
                add_row(rows, f"krein_{suffix}_m{samples}", w, 0, time, low, high,
                        duration/len(TIMES), "Certified short-time intervals and full-arc rational polynomial dual")
                summaries.append(dict(w=w, m=samples, support=use_support, t=time,
                                      lo=float(low), hi=float(high), total_s=duration, **data))
        print(f"Fourier W={w} complete", flush=True)
    return summaries


def validate_rank_one():
    """Compare the conditional spectral Jacobian to an independently averaged dimer."""
    discrepancies = {}
    for w in (4, 16, 64):
        def conditional(v1):
            values = []
            for sign in (-1, 1):
                def energy(v0):
                    return (v0+v1+sign*hypot(v0-v1, 2))/2
                values.append(atan(energy(w/2)-v1)-atan(energy(-w/2)-v1))
            return sum(values)/w
        given_cavity = quad(conditional, -w/2, w/2, epsabs=1e-14, epsrel=1e-13)[0]/w
        fully_averaged = 2*atan(w/2)/w-2*log1p(w*w/4)/(w*w)
        error = abs(given_cavity-fully_averaged)
        assert error < 1e-13
        discrepancies[w] = error
    return discrepancies


def ed_reference():
    references = []
    for radius in RADII:
        n = 48
        for w in WIDTHS:
            estimates = []
            for side_radius in (4, 8, 12):
                started = perf_counter()
                x = pinf_ed_samples(w, radius, "A", side_radius, n, seed=2409)
                estimates.append(dict(domain_radius=side_radius, mean=float(x.mean()),
                                      stderr=float(x.std(ddof=1)/np.sqrt(n)),
                                      wall_s=perf_counter()-started))
            references.append(dict(w=w, radius=radius, n=n, sizes=estimates))
    return references


def main():
    started = perf_counter()
    rows = []
    stationary = stationarity(rows)
    freqs = fourier(rows)
    check = validate_rank_one()
    refs = ed_reference()
    with Path("results.csv").open("w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(rows)
    with Path("diagnostics.json").open("w") as stream:
        json.dump(dict(stationary=stationary, fourier=freqs, ed=refs, dimer_error=check,
                       max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                       python_wall_s=perf_counter()-started), stream, indent=2)
        stream.write("\n")


if __name__ == "__main__":
    main()
