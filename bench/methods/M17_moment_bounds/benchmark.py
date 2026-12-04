"""Reproduce the benchmark results and the diagnostics used by REPORT.md."""
import csv
import json
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
from time import perf_counter

from flint import arb

from box import BoxProblem, read_gram, crosscheck_taylor
from density import density_bound
from moments import BENCH, M04, Q, atom_max, gap_moments
from scalar import MomentProblem

WS = (1, 2, 4, 8, 16)
TS = tuple(Q(t) for t in ("1/4", "1/2", "1", "2", "4", "8", "16", "32", "64", "128", "256"))
EPS = (Q(1, 10**6), Q(1, 10**3), Q(1, 10**2))
ORDERS = (2, 4, 6, 8, 11)
METHOD = "M17_moment_bounds"
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")


def save_csv(path, rows, fields=None):
    rows = list(rows)
    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def near(x, n=14):
    return float(x) if n is None else float(f"{float(x):.{n}g}")


def decimal(x, upper=False, places=45):
    """Round an Arb endpoint to an exact outward decimal using integers."""
    m, e = (x.upper() if upper else x.lower()).man_exp()
    m, e = int(m), int(e)
    a = m*10**places
    if e > 0:
        q = a << e
    elif upper:
        q = -((-a) >> (-e))
    else:
        q = a >> (-e)
    sign = "-" if q < 0 else ""
    digits = str(abs(q)).zfill(places+1)
    return (sign+digits[:-places]+"."+digits[-places:]).rstrip("0").rstrip(".")


def pair(lo, hi):
    return near(lo), near(hi)


def extract(f):
    return ((1-f.hi).lower(), (1-f.lo).upper())


def physical(lo, hi):
    return max(arb(0), lo), min(arb(1), hi)


def jensen(lo, hi):
    if lo > 0:
        return (lo*lo).lower()
    if hi < 0:
        return (hi*hi).lower()
    return arb(0)


def analytic_free(t, radius):
    c = 2*arb(t)
    return 1-(c.bessel_j(0)**2 + 2*sum(c.bessel_j(k)**2 for k in range(1, radius+1)))**2


def validation():
    checks = []
    for w in (0, *WS):
        g = read_gram(w)
        degree = crosscheck_taylor(g)
        checks.append({"type": "exact crosscheck with M04 path coefficients",
                       "W": w, "R": 3, "total_degree": degree})
        if w == 0:
            for k, mom in enumerate(g.dos()):
                assert mom*g.scale**(2*k) == comb(2*k, k)**2
            checks.append({"type": "exact DOS free walk count", "W": w,
                           "R": 0, "total_degree": 2*g.order})
    box = BoxProblem(read_gram(0))
    moments = MomentProblem(gap_moments(0))
    for t in TS[:6]:
        val = analytic_free(t, 0)
        lo, hi = extract(moments.bound(8*t))
        assert lo <= val.lower() and hi >= val.upper()
        checks.append(dict(type="free Bessel", W=0, R=0, t=float(t), P=near(val),
                           lo=near(lo), hi=near(hi)))
        val = analytic_free(t, 3)
        lo, hi, _ = box.bound(t)
        assert lo <= val.lower() and hi >= val.upper()
        checks.append(dict(type="free Bessel", W=0, R=3, t=float(t), P=near(val),
                           lo=near(lo), hi=near(hi)))
    return checks


def windows(w_only=None):
    rows = []
    strengths = WS if w_only is None else (int(w_only),)
    for w in strengths:
        for n in ORDERS:
            p = MomentProblem(gap_moments(w, n))
            for eps in EPS:
                start = perf_counter()
                lo, hi, calls = p.crossing(8+w, eps)
                seconds = perf_counter()-start
                row = dict(W=w, n=n, tolerance=float(eps),
                           t_lower=decimal(arb(lo), places=11),
                           t_upper=decimal(arb(hi), upper=True, places=11),
                           solver_points=calls, wall_s=f"{seconds:.5f}")
                print(row, flush=True)
                rows.append(row)
    path = "windows.csv" if w_only is None else f"windows_{w_only}.csv"
    save_csv(path, rows)


def grid(w_only=None):
    strengths = WS if w_only is None else (int(w_only),)
    start = perf_counter()
    diagnostics = {"validation": validation() if w_only in (None, '1') else [], "grid": {}, "atoms": {}, "cost": {},
                   "parameters": {"W": WS, "t": [float(t) for t in TS], "n": ORDERS,
                                  "finite_fourier_until": 16,
                                  "fourier_samples": [0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 16],
                                  "density_times": [2, 4, 8], "hypothetical_atom_factor": .9}}
    rows = []

    def store(w, r, t, variant, lo, hi, seconds, notes):
        assert lo <= hi
        rows.append(dict(method=METHOD, variant=variant, dist="uniform", W=w, R=r, init="A",
                         t="inf" if t == "inf" else float(t), P_esc="", lo=decimal(lo),
                         hi=decimal(hi, upper=True), bound_type="rigorous",
                         wall_s=f"{seconds:.6g}", notes=notes))

    for w in strengths:
        print("grid W =", w, flush=True)
        a, b = Q(8+w, 2), 8+w
        gm = gap_moments(w)
        setup = perf_counter()
        pm = MomentProblem(gm)
        gp = read_gram(w)
        dm = gp.dos()
        pd = MomentProblem(dm)
        pb = BoxProblem(gp)
        diagnostics["cost"][str(w)] = {"layers": gp.cost, "python_setup_s": perf_counter()-setup}
        dos = {}
        dens = {}
        sample_times = {Q(str(Fraction(s))) for s in diagnostics["parameters"]["fourier_samples"]}
        for t in sorted(set(TS) | sample_times):
            ds = pd.bound(a*t)
            dos[t] = ds.lo, ds.hi
        for t in map(Q, diagnostics["parameters"]["density_times"]):
            lo, hi = density_bound(dm, a*t, 2*a/w)
            dens[t] = max(lo, dos[t][0]), min(hi, dos[t][1])
        diagnostic = diagnostics["grid"][str(w)] = {}

        for t in TS:
            row = diagnostic[str(float(t))] = {}
            time_raw = perf_counter()
            bm = pm.bound(b*t)
            lo, hi = extract(bm)
            time_raw = perf_counter()-time_raw
            store(w, 0, t, "gap_moments22_raw", lo, hi, time_raw,
                  f"{bm.kind}; support and gap moments, before clipping")
            row["raw"] = pair(lo, hi)
            row["raw_kind"] = bm.kind
            row["valid_witnesses"] = bm.witness_lo is not None and bm.witness_hi is not None
            if row["valid_witnesses"]:
                row["outer_slack"] = near(max((bm.witness_lo-bm.lo).upper(),
                                              (bm.hi-bm.witness_hi).upper()))
                row["witness_width_lower"] = near(bm.witness_hi.lower()-bm.witness_lo.upper())
            else:
                row["outer_slack"] = None
            row["raw_s"] = time_raw

            flo, fhi = physical(lo, hi)
            store(w, 0, t, "gap_moments22_physical", flo, fhi, time_raw,
                  "pointwise Fourier nonnegativity; upper bound on return is automatic")
            row["physical"] = pair(flo, fhi)

            al, ah = dos[t]
            floor = jensen(al, ah)
            row["dos_amplitude"] = pair(al, ah)
            row["jensen_target"] = near(floor)
            density_floor = arb(0)
            if t in dens:
                row["density_dos_amplitude"] = pair(*dens[t])
                density_floor = jensen(*dens[t])
                row["jensen_density_target"] = near(density_floor)
            fl, fh = flo, fhi
            aux = []
            elapsed_fourier = 0.0
            if Q(2) <= t <= diagnostics["parameters"]["finite_fourier_until"]:
                aux = sorted((sample_times | {t/2, 2*t}) - {t})
                fixed = [(b*s, Q(0)) for s in aux]
                more_start = perf_counter()
                extra = pm.bound(b*t, fixed, accuracy=2e-6)
                l, h = extract(extra)
                fl, fh = max(flo, l), min(fhi, h)
                elapsed_fourier = perf_counter()-more_start
                store(w, 0, t, "gap_moments22_sampled_fourier", fl, fh,
                      time_raw+elapsed_fourier,
                      f"return >= 0 at target and {len(aux)} auxiliary times")
                row["fourier_aux"] = [float(s) for s in aux]
            row["fourier"] = pair(fl, fh)

            jstart = perf_counter()
            jlo, jhi = fl, min(fh, (1-floor).upper())
            row["jensen_point_only"] = pair(jlo, jhi)
            if aux:
                # The exact lower endpoint of every ball is a dyadic rational.
                def rational_lower(x):
                    mant, expo = map(int, x.lower().man_exp())
                    return Q(mant << expo) if expo >= 0 else Q(mant, 1 << (-expo))
                auxiliary_floors = []
                for s in aux:
                    if s not in dos:
                        ds = pd.bound(a*s)
                        dos[s] = ds.lo, ds.hi
                    f = jensen(*dos[s])
                    if f > 0:
                        auxiliary_floors.append((b*s, rational_lower(f)))
                    else:
                        auxiliary_floors.append((b*s, Q(0)))
                if any(f for _, f in auxiliary_floors):
                    jb = pm.bound(b*t, auxiliary_floors, accuracy=2e-6)
                    l, h = extract(jb)
                    jlo, jhi = max(jlo, l), min(jhi, h)
            row["jensen"] = pair(jlo, jhi)
            store(w, 0, t, "gap_moments22_jensen", jlo, jhi, time_raw+elapsed_fourier+perf_counter()-jstart,
                  f"DOS moments through order {2*gp.order}; sampled Jensen when available")
            if t in dens:
                dlo, dhi = jlo, min(jhi, (1-density_floor).upper())
                row["density_jensen"] = pair(dlo, dhi)
                store(w, 0, t, "gap_moments22_jensen_wegner", dlo, dhi,
                      time_raw+elapsed_fourier+perf_counter()-jstart, "Wegner cap on DOS used at target only")

            bs = perf_counter()
            blo, bhi, details = pb.bound(t)
            row["box"] = pair(blo, bhi)
            row["box_s"] = perf_counter()-bs
            row["box_candidates"] = {name: {"interval": pair(l,h), "state_error": near(e),
                                             "polynomial_projection": near(q)}
                                    for name,(l,h,e,q) in details.items()}
            store(w, 3, t, f"mixed_psd_degree{gp.order}", blo, bhi, row["box_s"],
                  "infinite-volume mixed Gram and ball-certified operator contraction")
            # An independently valid four-half-plane cut bound, for comparison.
            locality = (4*(arb(t)**4/24)**2).upper()
            row["box_locality_only"] = near(min(arb(1), locality))

        at = perf_counter()
        alpha_max = atom_max(gm)
        actual_lo = arb(1-alpha_max).lower()
        store(w, 0, "inf", "gap_moments22_atom_ceiling", actual_lo, arb(1), perf_counter()-at,
              "Cesaro/dephased observable; sharp scalar maximum mass at zero")
        alpha = Q(9, 10)*alpha_max
        q = MomentProblem([1-alpha, *gm[1:]])
        atom_diag = diagnostics["atoms"][str(w)] = {
            "max": float(alpha_max), "dephased_escape_floor": near(actual_lo),
            "M11_escape_floor": float(Q(64)/(168+Q(4*w*w, 3))),
            "hypothetical_exact_atom": float(alpha),
            "conditional_late_escape_ceiling": min(1., float(2*(1-alpha))),
            "conditional_finite": {},
        }
        for t in (1, 2, 4, 16, 64):
            r = q.bound(b*t)
            lo, hi = physical((1-arb(alpha)-r.hi).lower(), (1-arb(alpha)-r.lo).upper())
            base = diagnostic[str(float(t))]["physical"]
            atom_diag["conditional_finite"][str(t)] = (max(near(lo), base[0]), min(near(hi), base[1]))
    diagnostics["grid_elapsed_s"] = perf_counter()-start
    if w_only is None:
        write_results(rows, diagnostics)
    else:
        Path(f"grid_{w_only}.json").write_text(json.dumps([rows, diagnostics])+chr(10))


def write_results(rows, diagnostics):
    save_csv("results.csv", rows, HEADER)
    Path("diagnostics.json").write_text(json.dumps(diagnostics, indent=2)+chr(10))


def merge():
    window_rows = []
    for w in WS:
        with open(f"windows_{w}.csv", newline="") as file:
            window_rows.extend(csv.DictReader(file))
    save_csv("windows.csv", window_rows)
    parts = [json.loads(Path(f"grid_{w}.json").read_text()) for w in WS]
    rows = [r for part, _ in parts for r in part]
    first = parts[0][1]
    for _, data in parts[1:]:
        for key in ("grid", "atoms", "cost"):
            first[key].update(data[key])
        first["grid_elapsed_s"] += data["grid_elapsed_s"]
    write_results(rows, first)


if __name__ == "__main__":
    tasks = {"grid": grid, "windows": windows, "merge": merge}
    tasks[sys.argv[1]](*sys.argv[2:])
