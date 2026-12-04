#!/usr/bin/env bash
# Applies the workstation limits to one foreground Python invocation.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p runs
ulimit -v 2097152
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export NUMBA_CACHE_DIR="$PWD/runs/.numba_cache"
export MPLCONFIGDIR="$PWD/runs/.matplotlib"
venv="$(cd ../.. && pwd -P)/.venv"
exec timeout --kill-after=5s 590s nice -n 19 "$venv/bin/python" "$@"
