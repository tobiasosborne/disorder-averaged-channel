#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
# Compile the original arithmetic kernel with contraction disabled. Put the
# unchanged sampler beside this library so it loads our rebuild.
cp ../scratch54/sample.py sample.py
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared ../scratch54/time.cpp -o time.so
run() {
  python3 sample.py "$1" "$2" "$3" > "rate$4.csv"
  cmp "rate$4.csv" "../scratch54/rate$4.csv"
}
(run 1 800 54100 1 && run .3 800 54030 03 && run .1 600 54010 01) &
fast=$!
run .03 360 54004 003
wait "$fast"
