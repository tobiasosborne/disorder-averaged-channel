#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python="$(cd ../.. && pwd -P)/.venv/bin/python"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
ulimit -v 1953125
exec timeout --kill-after=5 590 nice -n 19 "$python" "$@"
