#!/usr/bin/env python3
"""Central scoring of every method against the reference, on a disorder x time regime matrix.

Reads reference/reference.csv (+ reference/reference_ext.csv if present) and methods/*/results.csv.
Writes eval_cells.csv (every comparable number), eval_matrix.csv (per method/variant/regime) and EVAL.md.

Regimes:  disorder  weak: W<=2 | mid: W=4 | strong: W>=8      (also 'W->0': W<1, 'W->inf': W>16 if present)
          time      short: t<=1 | mid: 1<t<=16 | long: t>=32 (incl. inf)
Scores per (method, variant, regime):
  n            number of grid cells with both a method value and a reference value (init A, uniform)
  med_err/max_err   |P_method - P_ref| on non-trivial cells only (0.01 < P_ref < 0.99); n_within_tol = how many are within 0.01
  n_cert       number of cells where the method supplies its own interval [lo,hi] of a rigorous type
  cert_ok      of those, how many are consistent with the reference interval (must be all, else the "bound" is wrong)
  med_width    median certified width (hi-lo); width>=0.999 counts as vacuous
"""
import csv, glob, os, math, collections, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))


def fnum(s):
    s = (s or "").strip()
    if s == "":
        return None
    if s.lower() in ("inf", "infinity"):
        return math.inf
    try:
        return float(s)
    except ValueError:
        return None


def key(r):
    return (r.get("dist", "uniform").strip() or "uniform", fnum(r["W"]), int(float(r["R"])), r["init"].strip(), fnum(r["t"]))


def wclass(W):
    return "W->0" if W < 1 else "weak" if W <= 2 else "mid" if W <= 4 else "strong" if W <= 16 else "W->inf"


def tclass(t):
    return "short" if t <= 1 else "mid" if t <= 16 else "long"


def load_ref():
    ref = {}
    for fn in ("reference/reference_ext.csv", "reference/reference.csv"):
        p = os.path.join(HERE, fn)
        if not os.path.exists(p):
            continue
        for r in csv.DictReader(open(p)):
            try:
                k = key(r)
            except Exception:
                continue
            P, lo, hi = fnum(r["P_esc"]), fnum(r.get("lo")), fnum(r.get("hi"))
            if P is None:
                continue
            se = fnum(r.get("stderr")) or 0.0
            # prefer rigorous-probabilistic rows; otherwise use +-4 sigma as a soft interval
            rig = r.get("bound_type", "").startswith("rigorous")
            if lo is None or hi is None or not rig:
                lo, hi = P - 4 * se - 1e-9, P + 4 * se + 1e-9
            if k not in ref or (rig and not ref[k]["rig"]) or (rig == ref[k]["rig"] and hi - lo < ref[k]["hi"] - ref[k]["lo"]):
                ref[k] = {"P": P, "lo": lo, "hi": hi, "rig": rig, "se": se}
    return ref


def main():
    ref = load_ref()
    cells = []
    for f in sorted(glob.glob(os.path.join(HERE, "methods", "*", "results.csv"))):
        mdir = os.path.basename(os.path.dirname(f))
        if mdir.startswith("M01"):
            continue
        for r in csv.DictReader(open(f)):
            try:
                k = key(r)
            except Exception:
                continue
            if k not in ref or k[0] != "uniform":
                continue
            P, lo, hi = fnum(r.get("P_esc")), fnum(r.get("lo")), fnum(r.get("hi"))
            bt = (r.get("bound_type") or "none").strip()
            R = ref[k]
            cert = bt.startswith("rigorous") and lo is not None and hi is not None
            cells.append({
                "method": mdir, "variant": r.get("variant", ""), "W": k[1], "R": k[2], "init": k[3], "t": k[4],
                "wclass": wclass(k[1]), "tclass": tclass(k[4]), "P": P, "P_ref": R["P"],
                "err": None if P is None else abs(P - R["P"]), "ref_hw": (R["hi"] - R["lo"]) / 2,
                "bound_type": bt, "lo": lo, "hi": hi,
                "cert": cert, "cert_ok": (cert and lo <= R["hi"] + 1e-12 and hi >= R["lo"] - 1e-12),
                "width": (hi - lo) if cert else None, "wall_s": fnum(r.get("wall_s")),
            })
    with open(os.path.join(HERE, "eval_cells.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cells[0].keys())); w.writeheader(); w.writerows(cells)

    # ---- aggregation -------------------------------------------------------------------------
    # Accuracy is scored only on NON-TRIVIAL cells (LO < P_ref < HI): cells where the answer is ~0 or ~1
    # are matched by almost anything and would flatter every method.
    LO, HI, TOL = 0.01, 0.99, 0.01
    A = [c for c in cells if c["init"] == "A"]
    nontriv = lambda c: LO < c["P_ref"] < HI
    agg = collections.defaultdict(list)
    for c in A:
        agg[(c["method"], c["variant"], c["wclass"], c["tclass"])].append(c)
    rows = []
    for (m, v, wc, tc), cs in sorted(agg.items()):
        nt = [c for c in cs if nontriv(c) and c["err"] is not None]
        errs = [c["err"] for c in nt]
        certs = [c for c in cs if c["cert"]]
        rows.append({"method": m, "variant": v, "wclass": wc, "tclass": tc, "n": len(cs), "n_nontrivial": len(nt),
                     "n_within_tol": sum(e <= TOL for e in errs),
                     "med_err": st.median(errs) if errs else None, "max_err": max(errs) if errs else None,
                     "n_cert": len(certs), "cert_ok": sum(c["cert_ok"] for c in certs),
                     "med_width": st.median([c["width"] for c in certs]) if certs else None,
                     "n_nonvacuous": sum(1 for c in certs if c["width"] < 0.999),
                     "n_tight": sum(1 for c in certs if c["width"] <= 1e-2)})
    with open(os.path.join(HERE, "eval_matrix.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

    # one PRIMARY variant per method, fixed across all regimes (no per-regime hindsight):
    # the variant with the most non-trivial cells within TOL overall; ties -> more cells, lower median error.
    methods = sorted({c["method"] for c in A})
    primary = {}
    for m in methods:
        best = None
        for v in sorted({c["variant"] for c in A if c["method"] == m}):
            e = [c["err"] for c in A if c["method"] == m and c["variant"] == v and nontriv(c) and c["err"] is not None]
            if not e:
                continue
            sc = (sum(x <= TOL for x in e), len(e), -st.median(e))
            if best is None or sc > best[0]:
                best = (sc, v)
        primary[m] = best[1] if best else None

    WC = ["W->0", "weak", "mid", "strong", "W->inf"]; TC = ["short", "mid", "long"]
    fmt = lambda x: "—" if x is None else (f"{x:.1e}" if x < 1e-2 else f"{x:.3f}")
    out = ["# Central evaluation: accuracy and certified bounds by regime\n",
           f"Init A, uniform disorder, all R pooled. Accuracy uses only non-trivial cells ({LO} < P_ref < {HI}). "
           f"Each cell: `k/n` = cells within {TOL} of the reference out of n, then median (max) |error|, for the method's "
           "single PRIMARY variant (fixed across regimes: the variant with most cells within tolerance overall; "
           "every variant is in eval_matrix.csv). Second line: certificates pooled over all variants — "
           "`cert a/b/n` = intervals of width <= 1e-2 / non-vacuous / supplied, labelled rigorous or rigorous-probabilistic by the method. "
           "A `!` marks rigorous-labelled intervals that miss the reference interval.\n",
           "Regimes: W->0: W<1 | weak: W=1,2 | mid: W=4 | strong: W=8,16 | W->inf: W>16; short t<=1, mid 1<t<=16, long t>=32.\n",
           "Primary variants: " + "; ".join(f"{m.split('_')[0]}=`{primary[m]}`" for m in methods) + "\n"]
    summary = []
    for tc in TC:
        out.append(f"\n## time: {tc}\n\n| method | " + " | ".join(WC) + " |\n|---|" + "---|" * len(WC))
        for m in methods:
            line = f"| {m} |"
            for wc in WC:
                rs = [r for r in rows if r["method"] == m and r["wclass"] == wc and r["tclass"] == tc]
                if not rs:
                    line += " · |"; continue
                cell = ""
                p = [r for r in rs if r["variant"] == primary[m] and r["n_nontrivial"]]
                if p:
                    b = p[0]
                    cell += f"{b['n_within_tol']}/{b['n_nontrivial']} {fmt(b['med_err'])} ({fmt(b['max_err'])})"
                    summary.append({"method": m, "wclass": wc, "tclass": tc, "variant": b["variant"], "n": b["n_nontrivial"],
                                    "within_tol": b["n_within_tol"], "med_err": b["med_err"], "max_err": b["max_err"]})
                ncert = sum(r["n_cert"] for r in rs)
                if ncert:
                    nv = sum(r["n_nonvacuous"] for r in rs); ntg = sum(r["n_tight"] for r in rs)
                    bad = sum(r["n_cert"] - r["cert_ok"] for r in rs)
                    cell += ("<br>" if cell else "") + f"cert {ntg}/{nv}/{ncert}" + (f" **!{bad}**" if bad else "")
                line += " " + (cell or "·") + " |"
            out.append(line)
    open(os.path.join(HERE, "EVAL.md"), "w").write("\n".join(out) + "\n")
    with open(os.path.join(HERE, "eval_summary.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0].keys())); w.writeheader(); w.writerows(summary)
    print(f"{len(cells)} comparable cells, {len(rows)} (method,variant,regime) rows, {len(methods)} methods")


if __name__ == "__main__":
    main()
