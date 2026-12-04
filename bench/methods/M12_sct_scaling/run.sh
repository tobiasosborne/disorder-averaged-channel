#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$PWD/.matplotlib"
ulimit -v 1953125
venv_dir=$(cd ../../.venv && pwd)

run() {
    nice -n 19 /usr/bin/time -f 'elapsed=%e cpu_user=%U cpu_sys=%S maxrss_KiB=%M' \
        timeout --kill-after=4s 585s "$venv_dir/bin/python" -u benchmark.py "$@"
}

if (($#)); then
    run "$@"
else
    run transfer
    run sct
    run reference short
    run reference long
    run reference ed
    run checks
    run compare
    run plot
fi
