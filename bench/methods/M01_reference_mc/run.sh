#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR="$PWD/.matplotlib"
if [[ "${1:-}" == analyze ]]; then
  exec timeout 595s nice -n 19 "$(realpath -s ../../.venv/bin/python)" analyze.py
fi
exec timeout 595s nice -n 19 "$(realpath -s ../../.venv/bin/python)" reference_mc.py "$@"
