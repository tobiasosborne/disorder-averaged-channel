#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
ulimit -v 1953125
script=${1:-compute}
if (($#)); then shift; fi
case "$script" in
    compute) script=compute.py ;;
    checks) script=checks.py ;;
    compare) script=compare.py ;;
    reference) script=reference_check.py ;;
    *) echo "Usage: ./run.sh [compute|checks|compare|reference] [options]" >&2; exit 2 ;;
esac
bench_dir=$(cd ../.. && pwd -P)
exec nice -n 19 timeout -k 2s 595s "$bench_dir/.venv/bin/python" "$script" "$@"
