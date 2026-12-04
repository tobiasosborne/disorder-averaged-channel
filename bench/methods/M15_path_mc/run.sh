#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$PWD/.mplconfig"
ulimit -v 2097152
bench_dir="$(cd ../.. && pwd)"
run_stage() {
  nice -n 19 timeout --kill-after=5s 590s /usr/bin/time -f 'elapsed=%e cpu_user=%U cpu_sys=%S max_RSS_KiB=%M' \
    "$bench_dir"/.venv/bin/python benchmark.py "$@"
}
if [[ ${1:-} == replay ]]; then
  run_stage "$@"
  exit
fi
if (( $# == 0 )); then
  set -- validate pilot reference absolute calibrate
  for w in 1 2 4 8 16; do
    set -- "$@" "frontier-$w-0" "frontier-$w-3"
  done
  set -- "$@" fitted-1-0 fitted-1-3 fitted-2-0 fitted-2-3 fitted-4-0
  set -- "$@" summarize plot
fi
for stage in "$@"; do
  run_stage "$stage"
done
