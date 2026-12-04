#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
ulimit -v 1953125
export MPLCONFIGDIR="$(mktemp -d "$PWD/.mpl.XXXXXX")"
trap 'rm -rf -- "$MPLCONFIGDIR"' EXIT

run() {
    /usr/bin/time -f "wall=%e user=%U sys=%S RSS_KiB=%M" timeout 590s nice -n 19 "$(cd ../.. && pwd)/.venv/bin/python" "$@"
}

case "${1:-all}" in
    all)
        for group in free weak strong finite replicate extended wide wide_spatial weaklong finite64; do
            run diagnostic.py "$group"
        done
        for group in free weak mid strong refine; do
            run evolve.py "$group"
        done
        run validate.py
        run report.py
        ;;
    report) run report.py ;;
    validate) run validate.py ;;
    diagnostics)
        for group in free weak strong finite replicate extended wide wide_spatial weaklong finite64; do
            run diagnostic.py "$group"
        done
        ;;
    free|weak|strong|finite|replicate|extended|wide|wide_spatial|weaklong|finite64) run diagnostic.py "$1" ;;
    evolve-*) run evolve.py "${1#evolve-}" ;;
    *) echo "Unknown command: ${1:-all}" >&2; exit 2 ;;
esac
