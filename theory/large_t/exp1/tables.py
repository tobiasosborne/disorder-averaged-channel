"""Write the Markdown tables for the report from analyzed CSV and JSON files."""
import csv
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results"
CELLS = ("s6", "s4", "s3", "s2309")
MODELS = ("1/3", "1/2", "1", "log", "log2", "free")
MODEL_NAMES = {"1/3": "$d^{1/3}$", "1/2": "$\\sqrt d$", "1": "$d$",
               "log": "$\\ln d$", "log2": "$2\\ln d$ (fixed slope)", "free": "Free power"}


def p_value(p):
    return "~0.00042" if p < 0.0005 else f"{p:.4f}" if p < 0.01 else f"{p:.3f}"


def fixed(mean, error, decimals=3):
    return f"{float(mean):.{decimals}f} ± {float(error):.{decimals}f}"


def scientific(mean, error):
    mean, error = float(mean), float(error)
    digits = 4 if mean >= .001 else 3
    return f"{mean:.{digits}g} ± {error:.2g}"


def table(head, rows):
    print("| " + " | ".join(head) + " |")
    print("|" + "|".join("---" for _ in head) + "|")
    for row in rows:
        print("| " + " | ".join(map(str, row)) + " |")
    print()


def read_distances(label):
    raw = csv.DictReader((OUT / f"{label}.csv").open())
    return [{k: float(v) if v else None for k, v in row.items()} for row in raw]


def distances(cells):
    for label in CELLS:
        c = cells[label]
        print(f"### $\\sigma/J={c['sigma']:g}$, side {c['side']}, {c['n']:,} fields\n")
        rows = []
        for r in read_distances(label):
            d = int(r["d"])
            rows.append([
                str(d) if d <= c["reliable"] else f"{d}*",
                scientific(r["plateau"], r["plateau_se"]),
                fixed(r["step_rate"], r["step_rate_se"]) if d > 1 else "—",
                *(fixed(r[f"log_t{q}"], r[f"log_t{q}_se"]) for q in (25, 50, 75))
            ])
        table(["$d$", "$Q_d(\\infty)$", "$\\ln(Q_{d-1}/Q_d)$",
               "$\\ln(JT_{1/4})$", "$\\ln(JT_{1/2})$", "$\\ln(JT_{3/4})$"], rows)


def fits(cells):
    rows = []
    for c in cells.values():
        for k in MODELS:
            if k not in c["fits"]:
                continue
            r = c["fits"][k]
            a, *coeff = r["coeff"]
            b = coeff[0] if coeff else 2
            chi = f"{r['chi']:.3f}" if k == "free" else "—"
            rows.append([f"{c['sigma']:g}", MODEL_NAMES[k], f"{a:.3f}", f"{b:.3f}", chi,
                         f"{r['rss']:.4g}", f"{r['wrss']:.4g}", p_value(r["p"])])
    table(["$\\sigma/J$", "Distance term", "$a$", "$b$", "$\\hat\\chi$", "RSS", "GLS RSS",
           "$p$"], rows)


def gap_stats(cells):
    rows = []
    for label in CELLS:
        c = cells[label]
        wanted = {1, 5, 10, c["reliable"], c["d_max"]}
        for r in read_distances(label):
            d = int(r["d"])
            if d not in wanted:
                continue
            gaps = ", ".join(f"{r[key]:.2f}" for key in ("gap_q10", "gap_median", "gap_q90"))
            rows.append([f"{c['sigma']:g}", d, f"{100*r['relative_se']:.1f}%",
                         f"{100*r['top_share']:.1f}%", f"{r['ess']:.1f}", gaps,
                         f"{100*r['negative_dom']:.0f}%", f"{r['dom_over_plateau']:.2f}"])
    table(["$\\sigma/J$", "$d$", "Plateau SE", "Largest share", "ESS",
           "Gap log$_{10}$ (10%, 50%, 90%)", "Dominant pair negative", "Mean dominant $|w|/Q$"], rows)


def references(cells):
    refs = {6: (".4233 ± .0040", ".00227 ± .00018"),
            4: (".2521 ± .0031", ".0389 ± .0022"),
            2.309: (".0778 ± .0022", ".333 ± .010")}
    rows = []
    for c in cells.values():
        sigma = c["sigma"]
        fit_dist = f"{c['fit_d'][0]}–{c['fit_d'][-1]}" if c["fits"] else "—"
        stored = f"1–{c['d_max']}"
        precise = f"1–{c['reliable']}" if c["reliable"] else "—"
        decay = fixed(c["decay"], c["decay_se"]) if c["fits"] else "—"
        ret, esc = refs.get(sigma, ("—", "—"))
        rows.append([f"{sigma:g}", c["side"], f"{c['n']:,}", stored, precise, fit_dist,
                     decay, fixed(c["returns"], c["returns_se"], 4), ret,
                     fixed(c["escape10"], c["escape10_se"], 5), esc])
    table(["$\\sigma/J$", "Side", "Fields", "Stored $d$", "≤10% SE", "Fit $d$",
           "Log decay per step", "Open return", "47 torus return", "Open $P_{10}$",
           "47 torus $P_{10}$"], rows)


def shapes(cells):
    rows = []
    for c in cells.values():
        s = c["shapes"]
        if not s:
            continue
        def p_pair(k):
            return " / ".join(p_value(r["p"]) for r in s[k])
        rows.append([f"{c['sigma']:g}", *(p_pair(str(x)) for x in (0, 1/3, 0.5, 1)),
                     p_value(s["bridge_ratio"]["p"]), p_pair("bridge_scaled_widths"),
                     p_value(s["strict_bridge"]["p"])])
    table(["$\\sigma/J$", "Constant widths", "$d^{1/3}$", "$d^{1/2}$", "$d$",
           "Bridge width ratio", "Median-fitted bridge", "Strict bridge median"], rows)


def paired(checks):
    for check in checks.values():
        print(f"### Sides {check['small']} and {check['large']}, {check['n']} paired fields\n")
        rows = []
        selected = {"return", "escape10", "1", "5", "10", "11", "12", "16", "20", "26"}
        for r in check["rows"]:
            if r["index"] not in selected:
                continue
            t_mid = r["large_t50"]
            rows.append([r["index"], f"{r['small']:.5g}", f"{r['large']:.5g}",
                         scientific(r["difference"], r["difference_se"]),
                         fixed(t_mid - r["small_t50"], r["diff_t50_se"]) if t_mid is not None else "—"])
        table(["Observable/$d$", "Small patch", "Large patch", "Large minus small",
               "$\\Delta\\ln(JT_{1/2})$"], rows)


if __name__ == "__main__":
    report = json.loads((OUT / "summary.json").read_text())
    for render in (references, distances, fits, shapes, gap_stats):
        render(report["cells"])
    paired(report["checks"])
