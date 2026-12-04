"""Assemble the benchmark rows and retain the invalid shuffling proxy separately."""
import csv
from pathlib import Path
import sys

FIELDS = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")


def assemble(inputs):
    rows = []
    shuffled = []
    for path in inputs:
        with open(path, newline="") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames != FIELDS:
                raise ValueError(f"{path}: unexpected CSV header")
            for row in reader:
                if row["variant"].endswith("shuffled_diagnostic"):
                    shuffled.append(row)
                elif float(row["W"]) > 0 and float(row["t"]) > 0:
                    rows.append(row)
    keys = [(row["variant"], float(row["W"]), float(row["t"])) for row in rows]
    if len(set(keys)) != len(keys):
        raise ValueError("Duplicate benchmark variant, disorder, and time")
    rows.sort(key=lambda row: (row["variant"], float(row["W"]), float(row["t"])))
    for path, data in [("results.csv", rows), ("diagnostics/shuffled.csv", shuffled)]:
        with open(path, "w", newline="") as file:
            writer = csv.DictWriter(file, FIELDS)
            writer.writeheader()
            writer.writerows(data)
    print(f"Assembled {len(rows)} benchmark rows and {len(shuffled)} shuffling diagnostics")


if __name__ == "__main__":
    Path("diagnostics").mkdir(exist_ok=True)
    assemble(sys.argv[1:])
