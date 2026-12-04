#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
bench_dir=$(cd ../.. && pwd)
python="$bench_dir/.venv/bin/python"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export TMPDIR="$PWD"
ulimit -v 1953125

run() {
    nice -n 19 timeout -k 5s 585s "$@"
}

run g++ -O3 -std=c++17 -Wall -Wextra -pedantic walks.cpp -o walks
run ./walks 16 28 >walks.csv 2>walk_times.csv
run ./walks 18 0 18 >>walks.csv 2>walk_times_stage.csv
tail -n +2 walk_times_stage.csv >>walk_times.csv
run ./walks 0 30 2 30 >>walks.csv 2>walk_times_stage.csv
tail -n +2 walk_times_stage.csv >>walk_times.csv
rm -- walk_times_stage.csv
for mode in taylor hopping_low; do
    run "$python" -B coefficients.py "$mode" >"$mode.log"
done
for box in 0 3 10; do
    run "$python" -B coefficients.py hopping_high --box "$box" >"hopping_high_R$box.log"
done
run "$python" -B benchmark.py
run "$python" -B reference_check.py
run "$python" -B plot_results.py
