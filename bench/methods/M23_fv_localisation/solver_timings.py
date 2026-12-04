"""Use the same orbitals to compare pivot thresholds and sparse orderings."""

import csv
import time

import numpy as np

from sweep import Cavity, EXPONENTS, HERE, uniform_pole


def main():
    rng = np.random.default_rng(4451)
    small = Cavity(1)
    small.response(np.arange(small.n-1)+1., -10., "STATIC")
    with (HERE / "solver_timings.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow(["W", "L", "ordering", "pivot", "n", "cpu_per_solve",
                         "max_relative_moment_diff"])
        for w, radius in [(8, 24), (16, 48), (32, 64)]:
            cv = Cavity(radius)
            samples = rng.uniform(-w/2, w/2, (12, cv.n-1))
            for ordering, pivot in [("COLAMD", 1.), ("MMD_AT_PLUS_A", .01),
                                    ("NESTED", .01), ("NESTED", 0.), ("STATIC", .01)]:
                start = time.process_time()
                xs = []
                for v in samples:
                    r = cv.response(v, 0, ordering, pivot)
                    a = r[cv.neighbors].sum()
                    xs.append((cv.multiplicity @ abs(r[cv.boundary, None])**EXPONENTS)
                              * uniform_pole(a, w/2, EXPONENTS))
                xs = np.asarray(xs)
                if ordering == "COLAMD":
                    baseline = xs
                row = [w, radius, ordering, pivot, len(samples),
                       (time.process_time()-start)/len(samples), np.max(abs(xs/baseline-1))]
                assert row[-1] < 1e-7, row
                print(row, flush=True)
                writer.writerow(row)


if __name__ == "__main__":
    main()
