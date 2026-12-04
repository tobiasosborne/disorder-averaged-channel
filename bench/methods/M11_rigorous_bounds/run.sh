#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
python="$(cd ../.. && pwd)/.venv/bin/python"
build_dir="$(mktemp -d "$PWD/.build.XXXXXX")"
trap 'rm -rf -- "$build_dir"' EXIT
export MPLCONFIGDIR="$build_dir"
ulimit -v 1953125
run() { nice -n 19 timeout -k 5s 590s "$@"; }
run c++ -std=c++17 -O3 saw.cpp -o "$build_dir/saw"
run "$build_dir/saw" 14 > /dev/null
run "$build_dir/saw" 16 > /dev/null
run "$build_dir/saw" 18 > saw_counts.csv
run "$python" -B bounds.py
run "$python" -B finite_volume.py
run "$python" -B compare.py core
run "$python" -B compare.py extra
for width in 32 64 128 256 1024; do
    run "$python" -B compare.py ed "$width"
done
run "$python" -B compare.py shared
run "$python" -B compare.py plot
