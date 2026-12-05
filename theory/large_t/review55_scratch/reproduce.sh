#!/usr/bin/env bash
# Run in the review scratch directory. The author routines skip existing NPZs.
# For a fresh numerical replay, use an empty output directory for the two solvers.
set -euo pipefail
cd "$(dirname "$0")"
review_python="${REVIEW55_PYTHON:-python3}"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2
ulimit -v 2500000
nice -n 10 taskset -c 0,1 "$review_python" ../scratch55/benchmark.py 41 48
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 taskset -c 2 "$review_python" ../scratch55/energy.py sweep 8
nice -n 10 taskset -c 2 "$review_python" audit.py
nice -n 10 taskset -c 2 "$review_python" compare.py
nice -n 10 taskset -c 2 "$review_python" tables.py
