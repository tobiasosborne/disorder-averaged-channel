#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$PWD"
ulimit -v 1953125
python="$(realpath ../../.venv)/bin/python"
run() {
    nice -n 19 timeout -k 2 585 "$@"
}
if (( $# )); then
    run "$python" "$@"
    exit
fi
run g++ -O3 -std=c++20 -Wall -Wextra gram.cpp -o gram_tool -lgmpxx -lgmp
for w in 0 1 2 4 8 16; do
    run ./gram_tool "$w" 14 > "gram_${w}.txt"
done
for w in 1 2 4 8 16; do
    run "$python" -u benchmark.py windows "$w"
    run "$python" -u benchmark.py grid "$w"
done
run "$python" benchmark.py merge
run "$python" report.py
rm -- gram_tool gram_{0,1,2,4,8,16}.txt grid_{1,2,4,8,16}.json windows_{1,2,4,8,16}.csv
