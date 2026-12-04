"""Combine reproducible measurements, convergence checks, and certificates."""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from certify_pt import METHOD, HEADER
from lattice import RADII, VARIANTS


def collect():
    records = {}
    for filename in sorted(Path("runs").glob("lattice_*.npz")):
        with np.load(filename) as run:
            W = float(run["W"])
            if W == 0:
                continue
            for i, t in enumerate(run["times"]):
                key = W, float(t), int(run["side"]), int(run["substeps"])
                measurement = (run["escape"][:, :, i], run["minimum"][:, i],
                               run["maximum"][:, i], run["mass"][:, i])
                # Keep the shorter run if it shares a prefix and integration parameters.
                if key not in records or len(run["times"]) < records[key][1]:
                    records[key] = (float(run["elapsed_seconds"]), len(run["times"]), *measurement)
    return records


def references():
    data = {}
    for path in sorted(Path("runs").glob("reference_*.csv")):
        with path.open() as file:
            for row in csv.DictReader(file):
                key = float(row["W"]), int(row["R"]), float(row["t"])
                if key not in data or int(row["N"]) > data[key][2]:
                    data[key] = float(row["mean"]), float(row["stderr"]), int(row["N"])
    return data


def collect_grouped():
    records = {}
    for filename in sorted(Path("runs").glob("tcl_*.npz")):
        with np.load(filename) as run:
            for i, t in enumerate(run["times"]):
                key = float(run["W"]), float(t), int(run["side"]), float(run["tolerance"])
                if key not in records or len(run["times"]) < records[key][1]:
                    records[key] = (float(run["elapsed_seconds"]), len(run["times"]),
                                    run["escape"][:, i], float(run["minimum"][i]),
                                    float(run["maximum"][i]), float(run["mass"][i]))
    return records


def measurements(records, grouped):
    lattice_keys = {key[:2] for key in records}
    for W, t in sorted(lattice_keys | {key[:2] for key in grouped}):
        choices = [key for key in records if key[:2] == (W, t)]
        target_side = 25 if t <= 4 else 33 if t <= 8 else 49
        group_choices = [key for key in grouped if key[:2] == (W, t) and key[2] >= target_side]
        group_key = min(group_choices) if group_choices else None
        if choices:
            eligible = [key for key in choices if key[2] >= target_side]
            key = max(eligible or choices, key=lambda a: (a[3], a[2]))
            _, _, side, steps = key
            wall, _, values, minima, maxima, mass = records[key]
            lower_h = [a for a in choices if a[2] == side and a[3] < steps]
            smaller_side = [a for a in choices if a[2] < side and a[3] == steps]
            coarse = records[max(lower_h)][2] if lower_h else None
            smaller = records[max(smaller_side)][2] if smaller_side else None
        for ri, r in enumerate(RADII):
            for vi, variant in enumerate(VARIANTS):
                if vi == 0 and group_key is not None:
                    gwall, _, gvalues, gmin, gmax, gmass = grouped[group_key]
                    _, _, gside, rtol = group_key
                    notes = [f"periodic L={gside}", f"analytic lag and DOP853 rtol={rtol:g}",
                             f"min site={gmin:.4g}", f"max site={gmax:.4g}",
                             f"trace error={gmass-1:.3g}", "shared solve time for all radii and saved times"]
                    other = [a for a in group_choices if a[2] == gside and a[3] > rtol]
                    if other:
                        difference = abs(gvalues[ri]-grouped[min(other)][2][ri])
                        notes.append(f"abs tolerance change={difference:.5g}")
                    larger = [a for a in group_choices if a[2] > gside]
                    if larger:
                        difference = abs(gvalues[ri]-grouped[min(larger)][2][ri])
                        notes.append(f"abs larger-side change={difference:.5g}")
                    if choices and side == gside:
                        notes.append(f"abs fixed-step difference={abs(gvalues[ri]-values[ri,vi]):.5g}")
                    if abs(gvalues[ri]) < 1e-13:
                        notes.append("escape near binary64 cancellation floor")
                    yield [METHOD, variant, "uniform", f"{W:g}", r, "A", f"{t:g}", f"{gvalues[ri]:.13g}",
                           "", "", "none", f"{gwall:.6g}", ", ".join(notes)]
                    continue
                if not choices:
                    continue
                value = values[ri, vi]
                notes = [f"periodic L={side}", f"h=1/{steps}", f"min site={minima[vi]:.4g}",
                         f"max site={maxima[vi]:.4g}", f"trace error={mass[vi]-1:.3g}",
                         "shared solve time for all variants radii and saved times"]
                if coarse is not None:
                    notes.append(f"abs step change={abs(value-coarse[ri,vi]):.5g}")
                if smaller is not None:
                    notes.append(f"abs size change={abs(value-smaller[ri,vi]):.5g}")
                if abs(value) < 1e-13:
                    notes.append("escape near binary64 cancellation floor")
                yield [METHOD, variant, "uniform", f"{W:g}", r, "A", f"{t:g}", f"{value:.13g}",
                       "", "", "none", f"{wall:.6g}", ", ".join(notes)]


def main():
    records = collect()
    grouped = collect_grouped()
    refs = references()
    rows = list(measurements(records, grouped))
    with open("runs/certificates.csv") as cert, open("results.csv", "w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(HEADER)
        writer.writerows(rows)
        reader = csv.reader(cert)
        next(reader)
        writer.writerows(reader)
    public = {(float(w), r, float(t), variant): float(p)
              for _, variant, _, w, r, _, t, p, *_ in rows}
    notes = {(float(w), r, float(t), variant): n
             for _, variant, _, w, r, _, t, _, _, _, _, _, n in rows}
    print("W R t       TCL2            NZ2            PT2         MC(mean ± SE)")
    pairs = sorted({key[:2] for key in records} | {key[:2] for key in grouped})
    for W, t in pairs:
        for r in RADII:
            prediction = [public.get((W, r, t, variant), float("nan")) for variant in VARIANTS]
            mean, se, _ = refs.get((W, r, t), (float("nan"), float("nan"), 0))
            print(f"{W:2g} {r:2d} {t:5g} " + " ".join(f"{p:14.8g}" for p in prediction)
                  + f" {mean:13.8g} ± {se:.3g}")
        print("    " + " | ".join(notes[W, 0, t, v].split(", max site")[0]
                                  for v in VARIANTS if (W, 0, t, v) in notes))

    print("\nR=0 details at t>=1")
    for W, t in pairs:
        if t >= 1:
            for v in VARIANTS:
                if (W, 0, t, v) in notes:
                    print(f"{W:g} {t:g} {v} {notes[W,0,t,v]}")


if __name__ == "__main__":
    main()
