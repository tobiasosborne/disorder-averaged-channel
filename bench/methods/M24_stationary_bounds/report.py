"""Populate the nine-section report from certificates and independent references."""
import csv
from decimal import Decimal
import json
from pathlib import Path
from statistics import median

BENCH = Path(__file__).resolve().parents[2]


def read_csv(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def interval(lo, hi):
    return f"[{float(lo):.7g}, {float(hi):.7g}]"


def table(header, rows):
    return "\n".join(("| " + " | ".join(header) + " |",
                      "| " + " | ".join("---" for _ in header) + " |",
                      *("| " + " | ".join(map(str, row)) + " |" for row in rows)))


def stationary_tables(data):
    ed = {(r["w"], r["radius"]): r for r in data["ed"]}
    levels, intervals, edge = [], [], []
    for record in data["stationary"]:
        w = record["w"]
        e = record["edge"]
        edge.append([w, f"{e['contraction']:.3g}", e["power"],
                     f"{e['log10_mass']:.6g}"])
        for radius, item in record["radii"].items():
            values = item["levels"]
            level_text = [" / ".join(f"{r[key]:.6g}" for key in
                          ("gap_floor", "joint_floor", "auxiliary_floor")) for r in values]
            levels.append([w, radius, *level_text, f"{item['rank_lower']:.6g}",
                           item["rank_trial_t"], f"{values[-1]['joint_raw_cap']:.6g}"])
            comparison = ed[w, int(radius)]["sizes"]
            ed_means = " / ".join(f"{r['mean']:.6g}" for r in comparison)
            intervals.append([w, radius, interval(item["lo"], item["hi"]),
                              f"{item['m11_floor']:.5g}", f"{item['m11_hi']:.6g}",
                              ed_means, f"{comparison[-1]['stderr']:.3g}"])

    condensed = table(["W", "R", "Certified interval", "M11 floor", "M11 ceiling",
                       "Finite Dirichlet ED means, L = 4 / 8 / 12", "ED SE at L = 12"],
                      intervals)
    levels_table = table(["W", "R", "n=2", "n=4", "n=6", "Spatial-rank floor",
                          "Trial t", "Raw R=0 or box cap at n=6"], levels)
    edge_table = table(["W", "Edge contraction upper", "k for ceiling $1-10^{-k}$",
                         r"$\log_{10}$ of trial mass floor"], edge)
    dimer = max(data["dimer_error"].values())
    ed_n = data["ed"][0]["n"]
    last = data["stationary"][-1]
    rank = (f"For $W={last['w']}$, the full-band ratio dual gives an origin retention floor "
            f"of {last['rank_floor']:.8g} at $s={last['rank_s']}$, with ratio-moment "
            f"cap {last['rank_cap']:.6g}. The separate normalized box dual gives an escape "
            f"ceiling of {last['rank_box_cap']:.7g} at $s={last['rank_box_s']}$ before intersection "
            "with the published M11 ceiling. At lower widths the tested self-avoiding "
            "full-band criterion did not close.")
    return "\n\n".join([
        "### Infinite-time escape",
        f"Endpoints in display tables are abbreviated. ED used {ed_n} samples per width, "
        f"radius and domain size. The maximum difference in the independent dimer check was {dimer:.3g}.",
        condensed,
        "### Relaxation levels",
        "Entries at each level are the gap-only, joint-energy and auxiliary escape floors. "
        "The scalar order-eleven bound reproduces M17 at the common widths and extends the same "
        "dual to the two larger widths. All plain moment and auxiliary upper endpoints are one. "
        "The joint-energy tests improve the scalar floor at the higher tested local levels. "
        "The raw box retention cap explains why increasing the available polynomial degree does "
        "not yield a useful box floor through that particular semidefinite program.",
        levels_table,
        "### Resolvent insertion",
        rank,
        edge_table,
        "The edge floor on retained mass is represented exactly as $10^{-k}$ in the notes. "
        "This strictly improves a ceiling of one even in cells where standard decimal "
        "arithmetic cannot distinguish the two.",
    ])


def fourier_table(data):
    production = {(int(r["W"]), int(float(r["t"]))): r
                  for r in read_csv(BENCH/"reference/reference.csv")
                  if int(r["R"]) == 0 and r["t"] != "inf" and float(r["t"]) in (2, 4, 8)}
    m17 = {(int(r["W"]), int(float(r["t"]))): r
           for r in read_csv(BENCH/"methods/M17_moment_bounds/results.csv")
           if int(r["R"]) == 0 and r["variant"] == "gap_moments22_jensen_wegner"
           and r["t"] != "inf" and float(r["t"]) in (2, 4, 8)}
    fourier = {(r["w"], r["m"], r["support"], r["t"]): r for r in data["fourier"]}
    rows = []
    overlap = 0
    for w in sorted({r["w"] for r in data["fourier"]}):
        for t in (2, 4, 8):
            ref = production[w, t]
            old = m17[w, t]
            entries = []
            for m, support in ((4, False), (8, False), (8, True)):
                row = fourier[w, m, support, t]
                entries.append(interval(row["lo"], row["hi"]))
            overlap += int(max(row["lo"], float(ref["lo"])) <= min(row["hi"], float(ref["hi"])))
            rows.append([w, t, *entries, interval(old["lo"], old["hi"]),
                         f"{float(ref['P_esc']):.7g}"])
    max_repair = max(r["max_repair"] for r in data["fourier"])
    max_input = max(r["max_input_width"] for r in data["fourier"])
    intro = ("The highest tested Fourier sample count is eight within $[0,1]$. "
             f"The maximum input interval width is {max_input:.4g}. The maximum downward "
             f"repair of a signed floating grid objective is {max_repair:.4g}. The arc intervals "
             f"overlap the production confidence intervals in {overlap}/{len(rows)} displayed cells. "
             "The full-circle calculation removes the Anderson bandwidth restriction on the "
             "continuation. M17 instead imposes energy-gap support and more constraints than "
             "the tested short-time Fourier samples. Small differences between independent arc and circle "
             "certificates can reflect dual conditioning and continuous residual corrections.")
    return "\n\n".join(["### Positive-definite extension at finite times", intro,
                          table(["W", "t", "4 samples, circle", "8 samples, circle",
                                 "8 samples, arc", "M17 moment/Jensen bound",
                                 "Production reference mean"], rows)])


def complexity_tables(data):
    sample = data["stationary"][0]
    points = [(n, *sample["cost"][str(n)]) for n in (8, 10, 11, 12)]
    last_level, count, elapsed = points[-1]
    ratio = count/points[-2][1]
    future = 17
    future_count = count*ratio**(future-last_level)
    future_time = elapsed*ratio**(future-last_level)
    future_gib = future_count*48/2**30
    time_values = [r["total_s"] for r in data["fourier"]]
    return "\n\n".join([
        table(["Legendre depth", "Reachable orbits in last layer", "Cumulative seconds, W=4"],
              [[n, f"{c:,}", f"{t:.5g}"] for n, c, t in points]),
        f"The last measured state ratio is {ratio:.3g}. Extending that ratio to depth "
        f"{future} predicts {future_count:.3g} last-layer states and {future_time:.3g} seconds "
        f"at the measured time per state. At 48 bytes per map entry for the key and integer "
        f"object alone, the final layer would already require {future_gib:.3g} GiB. "
        "This extrapolation excludes hash buckets, integer limbs and earlier layers and "
        "would also require expanding the current encoding.",
        f"The measured median and maximum times for a Fourier configuration with three target "
        f"times are {median(time_values):.3g} s and {max(time_values):.3g} s. "
        f"The Python sweep including ED took {data['python_wall_s']:.3g} s and reached "
        f"{data['max_rss_kib']/1024:.3g} MiB RSS. The reproducible workflow streams exact "
        "graph output through separate guarded, single-threaded runs.",
    ])


def verify_csv(data):
    header = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
    rows = read_csv(Path("results.csv"))
    assert list(rows[0]) == header
    keys = [(r["variant"], r["W"], r["R"], r["t"]) for r in rows]
    assert len(set(keys)) == len(keys)
    assert all(r["bound_type"] == "rigorous" and not r["P_esc"] for r in rows)
    assert all(0 <= Decimal(r["lo"]) <= Decimal(r["hi"]) <= 1 for r in rows)
    final = {(int(r["W"]), int(r["R"])): r for r in rows
             if r["variant"] == "stationary_plus_resolvent"}
    for record in data["stationary"]:
        for rad, values in record["radii"].items():
            row = final[record["w"], int(rad)]
            assert row["t"] == "inf" and row["lo"] == values["lo"] and row["hi"] == values["hi"]
            assert f"10^-{record['edge']['power']}" in row["notes"]
    assert sum(r["t"] != "inf" for r in rows) == len(data["fourier"])
    return len(rows)


def main():
    data = json.loads(Path("diagnostics.json").read_text())
    row_count = verify_csv(data)
    template = Path("REPORT.template.md").read_text()
    report = template.replace("@@RESULTS@@", "\n\n".join([stationary_tables(data), fourier_table(data)]))
    report = report.replace("@@COMPLEXITY@@", complexity_tables(data))
    assert "@@" not in report and sum(line.startswith("## ") for line in report.splitlines()) == 9
    Path("REPORT.md").write_text(report)
    print(f"Verified {row_count} certificate rows and all nine report sections.")


if __name__ == "__main__":
    main()
