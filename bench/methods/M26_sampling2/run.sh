#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR="$PWD/.numba"
export MPLCONFIGDIR="$PWD/.matplotlib" XDG_CACHE_HOME="$PWD/.cache"
ulimit -v 1953125
python="$(realpath ../..)/.venv/bin/python"
run() { nice -n 19 timeout -k 5s 570s "$python" "$@"; }
if (( $# )); then
    run "$@"
else
    run experiments.py validate
    run speed.py
    run experiments.py deep
    for cell in 0 1 2 3 4 5 6; do run experiments.py rare "$cell"; done
    run experiments.py tails 0
    run experiments.py tails 2
    run experiments.py conditional
    run long.py pilot
    for shard in {0..47}; do run long.py production "$shard"; done
    for shard in {0..7}; do run long.py far "$shard"; done
    for shard in {0..7}; do run long.py refine "$shard"; done
    run proxy.py timing
    run proxy.py
    run analyze.py
    run report.py
fi
