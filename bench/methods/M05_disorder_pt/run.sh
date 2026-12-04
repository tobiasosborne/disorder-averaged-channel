#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bench_dir="$(cd ../.. && pwd -P)"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
ulimit -v 1953125
exec nice -n 19 timeout -k 3s 590s "$bench_dir/.venv/bin/python" -B benchmark.py "$@"
