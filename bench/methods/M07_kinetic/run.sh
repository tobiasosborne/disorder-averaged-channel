#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bench_dir=$(cd ../.. && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$PWD/.matplotlib"
ulimit -v 2097152
exec nice -n 19 timeout --kill-after=5s 590s "$bench_dir/.venv/bin/python" "$@"
