#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -v 1953125
bench_dir="$(cd ../.. && pwd -P)"
exec nice -n 19 "$bench_dir/.venv/bin/python" -u study.py "$@"
