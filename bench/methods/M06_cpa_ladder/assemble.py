"""Combine refined grids and reference checks into the benchmark CSV."""

from argparse import ArgumentParser
import csv
from pathlib import Path


METHOD = "M06_cpa_ladder"
HEADER = ("method", "variant", "dist", "W", "R", "init", "t", "P_esc", "lo", "hi",
          "bound_type", "wall_s", "notes")


def read(path):
    with open(path, newline="") as stream:
        return list(csv.DictReader(stream))


def key(row):
    return int(float(row["W"])), int(row["R"]), float(row["t"])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ladder", nargs="+", required=True, help="Raw ladder runs in refinement order")
    parser.add_argument("--crossed", nargs="*", default=[], help="Crossed runs in refinement order")
    parser.add_argument("--reference", nargs="*", default=[], help="Reference checks in preference order")
    args = parser.parse_args()
    fine = {}
    differences = {}
    for path in args.ladder:
        for row in read(path):
            idx = key(row)
            if idx[0] == 0 or idx[2] == 0:
                continue
            if idx in fine:
                differences[idx] = abs(float(fine[idx]["P_in"]) - float(row["P_in"]))
            fine[idx] = row
    estimates = []

    def result(idx, variant, point, elapsed, notes):
        w, r, t = idx
        estimates.append([METHOD, variant, "uniform", w, r, "A", f"{t:g}", f"{point:.14g}",
                          "", "", "none", elapsed, notes])

    for idx, row in sorted(fine.items()):
        pin = float(row["P_in"])
        notes = (f"n_k={row['nk']}, n_theta={row['ne']}, h={row['height']}, "
                 f"mass error={abs(float(row['mass'])-1):.2g}")
        if idx in differences:
            notes += f", grid change={differences[idx]:.2g}"
        point = 1 - pin
        if not 0 <= point <= 1 and -5e-8 < point < 1 + 5e-8:
            notes += f", clamped roundoff ({1-pin:.2g} raw escape)"
            point = max(0, min(1, point))
        result(idx, "cpa_ladder", point, row["wall_s"], notes)

    for w, r in sorted({idx[:2] for idx in fine}):
        result((w, r, float("inf")), "cpa_ladder_limit", 1, 0,
               "Infinite-lattice diffuson limit of the CPA model")

    crossed = {}
    crossed_diff = {}
    for path in args.crossed:
        for row in read(path):
            idx = key(row)
            if idx[0] == 0 or idx[2] == 0:
                continue
            if idx in crossed:
                crossed_diff[idx] = [abs(float(row[col]) - float(crossed[idx][col]))
                                     for col in ("crossed_dPin", "nonlocal_dPin")]
            crossed[idx] = row
    for idx, row in sorted(crossed.items()):
        for i, label in enumerate(("crossed", "nonlocal")):
            pin = float(row["P_in"]) + float(row[f"{label}_dPin"])
            mass = float(row["mass"]) + float(row[f"{label}_dMass"])
            notes = (f"raw 1-P_in, total mass={mass:.9g}, n_k={row['nk']}, "
                     f"n_theta={row['ne']}, h={row['height']}")
            if idx in crossed_diff:
                notes += f", correction grid change={crossed_diff[idx][i]:.2g}"
            result(idx, f"cpa_ladder_plus_{label}_crossed" if i else "cpa_ladder_plus_bare_crossed",
                   1-pin, row["wall_s"], notes)

    with open("results.csv", "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(HEADER)
        writer.writerows(estimates)

    standard = {(int(row[3]), int(row[4]), float(row[6])): float(row[7])
                for row in estimates if row[1] in ("cpa_ladder", "cpa_ladder_limit")}
    refs = {}
    for path in args.reference:
        for row in read(path):
            col = "P_esc" if "P_esc" in row else "sample_mean"
            refs.setdefault(key(row), (float(row[col]), float(row["stderr"]), Path(path).name,
                                       row.get("lo", ""), row.get("hi", ""),
                                       row.get("mean_abs_ed_side37_minus_side27", "")))
    with open("comparison.csv", "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["W", "R", "t", "P_esc_CPA", "reference", "CPA_minus_ref",
                         "reference_stderr", "reference_source", "reference_lo", "reference_hi",
                         "mean_abs_ed_grid_change"])
        for idx in sorted(standard.keys() & refs.keys()):
            rv, rse, source, lo, hi, ed_change = refs[idx]
            point = standard[idx]
            writer.writerow([*idx, point, rv, point-rv, rse, source, lo, hi, ed_change])


if __name__ == "__main__":
    main()
