#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python="$(cd ../.. && pwd)/.venv/bin/python"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NUMBA_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$PWD/.mpl-cache"
run() (
    ulimit -v 2097152
    nice -n 19 timeout -k 5s 590s "$python" "$@"
)
if (( $# )); then
    run "$@"
    exit
fi
run spectrum.py
run experiment.py catalog
run experiment.py short
run experiment.py economy
run experiment.py middle_a
run experiment.py middle_b
run experiment.py strong_a
run experiment.py strong_b
run experiment.py hybrid
run experiment.py split
run experiment.py validate
run summarize.py
