#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
mkdir -p data/tmp data/matplotlib
export TMPDIR="$PWD/data/tmp" MPLCONFIGDIR="$PWD/data/matplotlib"
ulimit -v 1950000
run() (
    flock -x 9
    timeout -k 3s 590s nice -n 19 "$(realpath ../..)/.venv/bin/python" "$@"
) 9>>data/compute.lock
if [[ $# -gt 0 ]]; then
    run "$@"
    exit
fi
mkdir -p data
for phase in molecule typical dynamics checks; do
    bash schedule.sh "$phase"
done
run assemble.py
