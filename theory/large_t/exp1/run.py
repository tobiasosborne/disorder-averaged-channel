"""Run independent, restartable blocks of Gaussian fields with one BLAS thread each."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from itertools import zip_longest
import os
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
# label, sigma, side, d_max, independent sigma seed, mode, samples per block
CELLS = {
    "s6": (6, 33, 12, 961572, "full", 32),
    "s4": (4, 43, 16, 741532, "full", 16),
    "s3": (3, 53, 19, 351529, "full", 12),
    "s2309": (2.309, 81, 26, 231591, "full", 4),
    "s2309_L65": (2.309, 65, 26, 231591, "full", 4),
    "s2309_L91": (2.309, 91, 26, 231591, "diagonal", 2),
    "s6_L45": (6, 45, 12, 961572, "full", 8),
    "audit": (6, 15, 6, 491592, "audit", 4),
}


def run_block(job):
    label, lo, size = job
    sigma, side, d_max, seed, mode, _ = CELLS[label]
    stem = RAW / f"{label}_{lo:05d}"
    out = stem.with_suffix(".bin")
    if out.exists():
        return
    temp = stem.with_suffix(".part")
    command = [ROOT / "spectrum", side, sigma, d_max, seed, lo, size, mode, temp]
    env = os.environ | {name: "1" for name in (
        "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"
    )}
    niceness = max(0, 10 - os.nice(0))
    started = time.monotonic()
    with stem.with_suffix(".log").open("w") as log:
        subprocess.run(["nice", "-n", str(niceness), *map(str, command)], env=env, check=True,
                       stdout=log, stderr=subprocess.STDOUT)
    temp.replace(out)
    print(f"{label:13} {lo:5d}..{lo+size-1:5d}  {time.monotonic()-started:7.1f} s", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=6, choices=range(1, 7))
    parser.add_argument("counts", nargs="+", help="CELL:SAMPLES; counts must use whole blocks")
    args = parser.parse_args()
    RAW.mkdir(exist_ok=True)
    queues = []
    for spec in args.counts:
        label, count = spec.split(":")
        size = CELLS[label][-1]
        if int(count) <= 0 or int(count) % size:
            parser.error(f"{label} requires a positive multiple of {size} samples")
        queues.append([(label, i, size) for i in range(0, int(count), size)])
    jobs = (job for row in zip_longest(*queues) for job in row if job is not None)
    with ThreadPoolExecutor(args.workers) as pool:
        list(pool.map(run_block, jobs))


if __name__ == "__main__":
    main()
