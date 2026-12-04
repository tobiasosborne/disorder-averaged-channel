"""Reproduce the numerical tables, the benchmark CSV, and the report."""

import csv
import json
import math
import re

import numpy as np
from scipy.optimize import brentq
from scipy.special import rel_entr
from scipy.stats import t as student

from sweep import EXPONENTS, HERE, moment_bound, prefactor


BENCH = HERE.parent.parent
METRICS = ("full", "full_m11", "full_optimistic", "depleted_screen")
W_VALUES = (4, 8, 16, 32)
RADII = (0, 3, 10)
FULL_S = EXPONENTS[EXPONENTS < .5]
CLIP = 4.


def fmt(value):
    return f"{value:.4g}"


def markdown(header, rows):
    cells = [header, ["---"]*len(header), *rows]
    return "\n".join("| " + " | ".join(str(x) for x in row) + " |" for row in cells)


def select(summary, variant):
    estimate = summary[variant]
    index = np.argmin(estimate.max(axis=0))
    worst = estimate[:, index].argmax()
    return index, worst, estimate[worst, index]


def read_runs():
    results = {}
    for path in sorted((HERE / "runs").glob("*.npz")):
        match = re.fullmatch(r"(main|fine)_W(\d+)_L(\d+)\.npz", path.name)
        if match is None:
            continue
        tag, w, radius = match.groups()
        w, radius = int(w), int(radius)
        with np.load(path) as a:
            x = a["data"]
            n = x.shape[1]
            bonds = 4*(2*radius+1)
            energies = a["energy"]
            if (energies[0] != 0 or energies[-1] != 4+w/2
                    or not np.all(np.diff(energies) > 0) or n < 2):
                raise ValueError(f"Incomplete spectral grid in {path}")
            if x.shape != (len(energies), n, len(EXPONENTS)) or not np.all(np.isfinite(x)):
                raise ValueError(f"Invalid moment array in {path}")
            row = {
                "tag": tag, "W": w, "L": radius, "energy": energies,
                "cpu": a["cpu"].sum(), "wall": a["wall"].sum(), "n": n,
                "seconds": a["cpu"] / n, "mean": x.mean(axis=1),
                "se": x.std(axis=1, ddof=1)/np.sqrt(n),
                "max_fraction": x.max(axis=1)/x.sum(axis=1),
                "first_mean": x[:, :n//2].mean(axis=1),
                "second_mean": x[:, n//2:].mean(axis=1),
                "clip_mean": np.minimum(1, x[:, :, :len(FULL_S)]
                                        * prefactor(w, FULL_S, bonds, "full")/CLIP).mean(axis=1),
            }
        row["bonds"] = bonds
        for variant in METRICS:
            s = FULL_S if variant in ("full", "full_m11") else EXPONENTS
            row[variant] = row["mean"][:, :len(s)] * prefactor(w, s, bonds, variant)
        results[tag, w, radius] = row
    return results


def size_table(runs):
    rows = []
    for (_, w, radius), row in sorted(runs.items(), key=lambda x: (x[0][1], x[0][2], x[0][0])):
        index, j, b = select(row, "full")
        s = EXPONENTS[index]
        factor = prefactor(w, s, row["bonds"], "full")
        # Nominal pointwise t-intervals, then take the maximum at this fixed s.
        se = row["se"][:, index]
        hw = student.ppf(.975, row["n"]-1)*se*factor
        lower = np.max(np.maximum(0, row["full"][:, index] - hw))
        upper = np.max(row["full"][:, index] + hw)
        rows.append([
            w, radius, row["tag"], row["n"], fmt(np.diff(row["energy"]).max()), fmt(s),
            fmt(row["energy"][j]), fmt(b), f"{fmt(lower)}–{fmt(upper)}",
            fmt(np.max(np.min(row["full"], axis=1))),
            fmt(select(row, "full_m11")[2]), fmt(select(row, "full_optimistic")[2]),
            fmt(select(row, "depleted_screen")[2]),
            f'{100*row["max_fraction"][j, index]:.1f}%',
        ])
    return markdown(["W", "L", "Grid", "N/E", "Max ΔE", "s", "Worst E", "Max b",
                     "Nominal interval", "Adaptive s", "M11 constant b",
                     "D=1 b", "Full term of (1.9)", "Largest draw share"], rows)


def write_detail(runs):
    with (HERE / "criterion.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["tag", "W", "L", "E", "s", "n", "cpu_per_solve",
                         "boundary_sum", "stderr", "max_draw_share", "mean_first_half",
                         "mean_second_half", *METRICS])
        for row in runs.values():
            for j, energy in enumerate(row["energy"]):
                for k, s in enumerate(EXPONENTS):
                    writer.writerow([
                        row["tag"], row["W"], row["L"], energy, s, row["n"], row["seconds"][j],
                        row["mean"][j, k], row["se"][j, k], row["max_fraction"][j, k],
                        row["first_mean"][j, k], row["second_mean"][j, k],
                        *[row[name][j, k] if k < row[name].shape[1] else "" for name in METRICS],
                    ])


def escape_sum(w, s, b, radius, r):
    """Unclipped site sum, when a true full-band contraction b is available."""
    h = radius+1
    c = (1+8/w)*4**s
    d = r+1
    k = d//h
    end = (k+1)*h - 1
    first = (end-d+1)*(end+d)/2 * b**k
    sum_b = b**(k+1)/(1-b)
    sum_kb = sum_b*(k+1 + b/(1-b))
    return 8*c*(first + h*h*sum_kb + h*(h-1)/2*sum_b)


def escape_table(runs):
    table = []
    all_times = {}
    for w in W_VALUES:
        candidates = [r for key, r in runs.items() if key[1] == w]
        if not candidates:
            continue
        # Use the tightest illustrative shell bound at the largest requested radius.
        trials = []
        for row in candidates:
            index, _, b = select(row, "full")
            if b < 1:
                s = EXPONENTS[index]
                trials.append((escape_sum(w, s, b, row["L"], max(RADII)), row, s, b))
        if not trials:
            continue
        _, row, s, b = min(trials, key=lambda x: x[0])
        radius = row["L"]
        mu = -math.log(b)/(radius+1)
        r = 0
        while escape_sum(w, s, b, radius, r) >= 1:
            r += 1
        all_times[w] = row, s, b
        table.append([w, radius, row["tag"], fmt(s), fmt(b), fmt(mu),
                      fmt(moment_bound(w,s)/b), fmt((1+8/w)*4**s/b),
                      *[fmt(escape_sum(w,s,b,radius,x)) for x in RADII], r])
    if not table:
        return "No sampled full-band grid crossed the full-box threshold.", all_times
    return markdown(["W", "L", "Grid", "s", "b", "μ", "Resolvent prefactor",
                     "Correlator prefactor", *[f"Raw sum R={r}" for r in RADII],
                     "First R with sum < 1"], table), all_times


def crossing_text(runs):
    entries = []
    lines = []
    for w in W_VALUES:
        family = [row for (_, ww, _), row in runs.items() if ww == w]
        if not family:
            continue
        best = min(family, key=lambda row: select(row, "full")[2])
        largest = max(row["L"] for row in family)
        details = []
        for name in METRICS:
            crossed = [row["L"] for row in family if select(row, name)[2] < 1]
            details.append(str(min(crossed)) if crossed else "none")
        sizes = sorted({row["L"] for row in family})
        agreed = [l for l in sizes
                  if all(select(row, "full")[2] < 1 for row in family if row["L"] == l)]
        entries.append([w, largest, best["L"], fmt(select(best, "full")[2]), details[0],
                        str(min(agreed)) if agreed else "none", *details[1:]])
        sample = sorted((row for row in runs.values() if row["W"] == w and row["tag"] == "fine"),
                        key=lambda r: r["L"])
        for row in sample:
            i, j, value = select(row, "full")
            a = prefactor(w, EXPONENTS[i], row["bonds"], "full")
            orig = runs.get(("main", w, row["L"]))
            against = ""
            if orig is not None:
                coarse_index, _, coarse = select(orig, "full")
                fixed = row["full"][:, coarse_index].max()
                against = (f" The main sweep gave {fmt(coarse)} at the same radius. "
                           f"Keeping its exponent $s={fmt(EXPONENTS[coarse_index])}$ fixed "
                           f"gives {fmt(fixed)} on the repeat.")
            grid_step = np.diff(row["energy"])
            lines.append(f"- At $W={w},L={row['L']}$ an independent grid with spacing "
                         f"{fmt(grid_step.min())} to {fmt(grid_step.max())} and "
                         f"{row['n']} draws per energy "
                         f"gave $b={fmt(value)}$ at $E={fmt(row['energy'][j])}$ and "
                         f"$s={fmt(EXPONENTS[i])}$. The means at this cell from the two halves "
                         f"give $b={fmt(a*row['first_mean'][j,i])}$ and "
                         f"$b={fmt(a*row['second_mean'][j,i])}$." + against)
    table = markdown(["W", "Largest L", "L at smallest b", "Smallest b", "First L full",
                      "First L with all tested grids below one", "First L M11 constant",
                      "First L D=1", "First L (1.9) full term"],
                     entries)
    return table, "\n".join(lines)


def mesh_allowances(runs):
    rows = []
    for w in W_VALUES:
        candidates = [row for row in runs.values() if row["W"] == w and row["tag"] == "main"]
        row = min(candidates, key=lambda x: select(x, "full")[2])
        index, _, b = select(row, "full")
        s = EXPONENTS[index]
        d = np.diff(row["energy"]).max()/2
        x = d/w
        k = moment_bound(w, s)
        allowance = row["bonds"]*k*(((2*row["L"]+1)**2-2)*x+2*x**(1-s))
        factor = prefactor(w, s, row["bonds"], "full")
        rows.append([w, row["L"], fmt(b), fmt(d), fmt(allowance*factor)])
    return markdown(["W", "L", "Estimated b", "Max distance to grid E", "Added modulus in b"], rows)


def sampling_limits(runs):
    family = sum(row["clip_mean"].size for row in runs.values())
    alpha = .05 / (2*family)
    rows = []
    for w in W_VALUES:
        candidates = [row for row in runs.values() if row["W"] == w and row["tag"] == "main"]
        row = min(candidates, key=lambda x: select(x, "full")[2])
        i, _, _ = select(row, "full")
        observed = row["clip_mean"]
        kl = rel_entr(observed, 1/CLIP) + rel_entr(1-observed, 1-1/CLIP)
        fails = np.any((observed > 1/CLIP) & (row["n"]*kl > -np.log(alpha)), axis=0)
        s = EXPONENTS[i]
        factor = prefactor(w, s, row["bonds"], "full")
        std_bound = row["bonds"]*np.sqrt(moment_bound(w, 2*s))
        radius = factor*std_bound*np.sqrt((1/alpha-1)/row["n"])
        rows.append([w, row["L"], int(fails.sum()), len(fails), fmt(radius)])
    return markdown(["W", "L", "Exponents with grid failure", "Exponents tested",
                     "Cantelli upper margin in b"], rows)


def reference_values():
    with (BENCH / "reference" / "reference.csv").open() as file:
        ref = {(int(r["W"]), int(r["R"]), float(r["t"])): float(r["P_esc"])
               for r in csv.DictReader(file) if r["init"] == "A" and r["t"] != "inf"}
    with (BENCH / "methods" / "M02_ed" / "results.csv").open() as file:
        ed = {(int(r["W"]), int(r["R"])): float(r["P_esc"]) for r in csv.DictReader(file)
              if r["variant"] == "ED_L24_dirichlet" and r["t"] == "inf"}
    supplemental = {}
    with np.load(HERE / "W8_t256_230.npz") as a:
        meta = json.loads(a["meta"].item())
        x = a["samples"][:, 0, :]
        means, se = x.mean(axis=0), x.std(axis=0, ddof=1)/np.sqrt(len(x))
        for r, estimate, error in zip(RADII, means, se, strict=True):
            supplemental[8, r, 256] = f"{fmt(estimate)} ± {fmt(error)}*"
        volume = fmt(a["domain"].mean())
    entries = {key: fmt(value) for key, value in ref.items()}
    for key, value in supplemental.items():
        entries.setdefault(key, value)
    rows = [[w, r, entries[w, r, 64], entries.get((w, r, 256), "—"), "[0, 1]",
             fmt(ed[w, r])] for w in W_VALUES[:-1] for r in RADII]
    notes = (f"*Supplemental run using M01's compact propagator at $W={meta['W']}$, "
             f"$L={meta['L']}$ and $t={max(meta['times'])}$. "
             f"The uncertainty shown is one sampling standard error from {len(x)} draws. "
             f"The mean Duhamel allowance over these draws is {volume}.")
    return markdown(["W", "R", "M01 t=64", "M01 t=256", "ASFH all-time interval",
                     "M02 finite-box dephased"], rows) + "\n\n" + notes


def transfer_lengths():
    with (BENCH / "methods" / "M12_sct_scaling" / "strip_lengths.csv").open() as file:
        rows = [r for r in csv.DictReader(file) if r["W"] in ("4", "8", "16")
                and float(r["E"]) == 0 and r["M"] == "32"]
    return ", ".join(f"{fmt(float(r['lambda_M']))} at $W={r['W']}$" for r in rows)


def fit_radius(rows, points):
    """Fit the largest sizes at each fixed exponent over common central energies."""
    fit = rows[-points:]
    limits = []
    for k, s in enumerate(FULL_S):
        radii = [row["L"] for row in fit]
        means = [np.max(row["mean"][np.isin(row["energy"], [0, 1, 2]), k])/row["bonds"]
                 for row in fit]
        slope, intercept = np.polyfit(radii, np.log(means), 1)
        if slope >= 0:
            continue
        w = fit[-1]["W"]

        def log_b(radius):
            bonds = 4*(2*radius+1)
            pref = prefactor(w, s, bonds, "full")
            return np.log(pref*bonds) + intercept + slope*radius

        turn = max(1, -3/slope)
        edge = max(radii[-1], 2*turn)
        while log_b(edge) > 0 and edge < 1e7:
            edge *= 2
        if log_b(edge) <= 0:
            start = brentq(log_b, turn, edge) if log_b(turn) > 0 else turn
            limits.append((int(np.ceil(start)), s, -1/slope))
    return min(limits, default=None)


def proof_budget(w, radius, s, sec):
    """Illustrative cost at b=0, assigning half the threshold to each margin."""
    n = (2*radius+1)**2
    bonds = 4*(2*radius+1)
    a = prefactor(w, s, bonds, "full")
    k = moment_bound(w, s)
    epsilon = .5/a

    def allowance(d):
        x = d/w
        return bonds*k*((n-2)*x + 2*x**(1-s))

    rho = brentq(lambda log_d: allowance(np.exp(log_d))-epsilon, -180, 0)
    spacing = 2*np.exp(rho)
    mesh_count = int(np.ceil((4+w/2)/spacing))+1
    wide_step = w*np.expm1(np.log(2)/n)
    wide_count = int(np.ceil((4+w/2)/wide_step))+1
    blocks = 2*math.ceil(4*math.log(mesh_count/.05))+1
    block_size = math.ceil(4*bonds*bonds*moment_bound(w, 2*s)/epsilon**2)
    cap_draw_min = math.ceil(math.log(mesh_count/.05) / -np.log1p(-epsilon/(bonds*k)))
    return [fmt(x) for x in [spacing, mesh_count, block_size*blocks, cap_draw_min,
                              sec*mesh_count*cap_draw_min/3600, wide_count]]


def complexity_tables(runs, all_times):
    timings, projections, proof = [], [], []
    for w in W_VALUES:
        rows = sorted([row for (tag, ww, _), row in runs.items()
                       if tag == "main" and ww == w], key=lambda r: r["L"])
        if len(rows) < 4:
            continue
        largest = rows[-1]
        central_sec = largest["seconds"][0]
        for row in (rows[len(rows)//2], largest):
            timings.append([w, row["L"], row["n"], fmt(row["seconds"][0]), fmt(row["cpu"]),
                            fmt(row["wall"])])
        fit4, fit3 = fit_radius(rows, 4), fit_radius(rows, 3)
        if fit4 is not None:
            l, s, xi = fit4
            # This extrapolation is for an ordinary fixed-grid screening run.
            sec = central_sec*((2*l+1)/(2*largest["L"]+1))**3
            hours = sec*128*(2*(4+w/2)+1)/3600
            projections.append([w, fmt(s), fmt(xi), l, fit3[0] if fit3 else "none",
                                fmt(sec), fmt(hours)])
            if w <= 16 and (w not in all_times):
                proof.append([w, l, fmt(s), *proof_budget(w, l, s, sec)])
        else:
            projections.append([w, "—", "—", "no decaying fit", fit3[0] if fit3 else "none",
                                "—", "—"])
            if w not in all_times:
                i, _, _ = select(largest, "full")
                s = EXPONENTS[i]
                proof.append([w, largest["L"], fmt(s),
                              *proof_budget(w, largest["L"], s, central_sec)])
        if w in all_times:
            row, s, _ = all_times[w]
            proof.append([w, row["L"], fmt(s), *proof_budget(w, row["L"], s, row["seconds"][0])])
    return (
        markdown(["W", "L", "N/E", "CPU seconds per E=0 draw", "Grid CPU s", "Grid wall s"], timings),
        markdown(["W", "s", "Fitted moment length", "L crossing, last four", "L crossing, last three",
                  "CPU seconds per draw", "Fixed-grid CPU h"], projections),
        markdown(["W", "L", "s", "Max mesh step", "Mesh energies", "MoM N per energy",
                  "Bounded N floor per energy", "Bounded CPU h floor",
                  "Widened-law mesh energies"], proof),
    )


def write_results(runs):
    with (HERE / "results.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow("method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(","))
        for w in W_VALUES[:-1]:
            candidates = [row for row in runs.values() if row["W"] == w]
            best = min(candidates, key=lambda row: select(row, "full")[2])
            index, _, b = select(best, "full")
            for r in RADII:
                base = ["M23_fv_localisation", None, "uniform", w, r, "A", "inf"]
                base[1] = "asfh_full_screen"
                note = f"criterion only;grid max b={b:.9g};L={best['L']};s={EXPONENTS[index]};no escape estimate"
                writer.writerow([*base, "", "", "", "a-posteriori-estimate", f"{best['wall']:.4f}", note])
                base[1] = "asfh_all_time"
                writer.writerow([*base, "", 0, 1, "rigorous", 0,
                                 "normalization bound at all times and for the dephased probability"])


def main():
    runs = read_runs()
    write_detail(runs)
    write_results(runs)
    crossings, fine = crossing_text(runs)
    escapes, all_times = escape_table(runs)
    timings, estimates, budgets = complexity_tables(runs, all_times)
    validation = json.loads((HERE / "validation.json").read_text())
    with (HERE / "solver_timings.csv").open() as file:
        solver = list(csv.DictReader(file))
    ordering_max = max(float(r["max_relative_moment_diff"]) for r in solver
                       if r["ordering"] in {"NESTED", "STATIC"} and float(r["pivot"]) == .01)
    context = {
        "crossings": crossings, "fine": fine, "sizes": size_table(runs),
        "escapes": escapes, "reference": reference_values(), "timings": timings,
        "mesh_allowances": mesh_allowances(runs), "schenker_W": fmt(2*22.8),
        "sampling_limits": sampling_limits(runs), "clip": fmt(CLIP),
        "transfer_lengths": transfer_lengths(),
        "estimates": estimates, "budgets": budgets, "grids": len(runs),
        "solves": f"{sum(x['n']*len(x['energy']) for x in runs.values()):,}",
        "cpu_hours": fmt(sum(x["cpu"] for x in runs.values())/3600),
        "validation_cases": validation["dense_quadrature_cases"],
        "quadrature_error": fmt(validation["dense_quadrature_max_rel"]),
        "validation_n": validation["n"],
        "variance_ratio": ", ".join(map(fmt, validation["variance_ratio_raw_to_conditional"])),
        "variance_s": ", ".join(map(fmt, validation["s"])),
        "validation_z": fmt(max(map(abs, validation["paired_z"]))),
        "ordering_error": fmt(ordering_max),
        "validate_W": validation["w"], "validate_E": fmt(validation["energy"]),
        "validate_L": validation["L"],
    }
    template = (HERE / "report_template.md").read_text()
    for key, value in context.items():
        template = template.replace("{{" + key + "}}", str(value))
    if re.search(r"{{[a-z_]+}}", template):
        raise ValueError("Unresolved report field")
    (HERE / "REPORT.md").write_text(template)


if __name__ == "__main__":
    main()
