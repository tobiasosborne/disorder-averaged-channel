#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
if [[ ${1:-} == plot ]]; then
  export MPLCONFIGDIR="$PWD/.mplconfig" XDG_CACHE_HOME="$PWD/.cache"
fi
ulimit -v 1953125
if [[ ! -e stencil.so || stencil.c -nt stencil.so ]]; then
  nice -n 19 timeout --kill-after=3s 30s cc -O3 -march=native -ffp-contract=off -fPIC -shared stencil.c -o stencil.so
fi
exec nice -n 19 timeout --kill-after=3s 560s "$(cd ../.. && pwd)/.venv/bin/python" -u benchmark.py "$@"
