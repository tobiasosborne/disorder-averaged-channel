#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
ulimit -v 1953125
export MPLCONFIGDIR="$PWD/diagnostics/matplotlib" XDG_CACHE_HOME="$PWD/diagnostics/cache"
exec nice -n 19 timeout --kill-after=5s 590s "$(realpath ../../.venv)/bin/python" "$@"
