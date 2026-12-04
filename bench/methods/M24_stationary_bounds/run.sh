#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 TMPDIR="$PWD"
ulimit -v 1953125
python="$(realpath ../../.venv)/bin/python"
run() { nice -n 19 timeout -k 2 585 "$@"; }
if (( $# )); then
    run "$python" "$@"
    exit
fi
run g++ -O3 -std=c++20 -Wall -Wextra spatial_gram.cpp -o spatial_gram -lgmpxx -lgmp
trap 'rm -f -- spatial_gram moment_{0,4,8,16,32,64}.tmp' EXIT
for w in 0 4 8 16 32 64; do
    run ./spatial_gram "$w" 12 > "moment_${w}.tmp"
done
run "$python" -u experiment.py
run "$python" report.py
