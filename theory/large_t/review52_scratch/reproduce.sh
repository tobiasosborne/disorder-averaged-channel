#!/usr/bin/env bash
# Run from review52_scratch. Run sequentially under the referee's resource budget.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -v 2400000
nice -n 10 g++ -O3 -march=native -ffp-contract=off -fno-fast-math -shared -fPIC sweep.cpp -o libshell52.so
timed() { /usr/bin/time -v nice -n 10 python3 "$@"; }
timed sweep.py .1 4 --stride 8 --width 18 > rate01.csv 2> rate01.time
timed sweep.py .03 2 --stride 24 --width 18 > rate003.csv 2> rate003.time
timed ../scratch51/shells.py .1 1 --stride 8 > baseline01.csv 2> baseline01.time
timed ../scratch51/shells.py .03 1 --stride 24 > baseline003.csv 2> baseline003.time
nice -n 10 python3 ../scratch52/checks.py > checks.out
nice -n 10 python3 ../scratch52/summarize.py > author_aggregation.out
for name in cylinder diamond deep; do
    timed ../scratch52/diagnostics.py "$name" > "$name.csv" 2> "$name.time"
done
nice -n 10 python3 audit.py > audit.out
nice -n 10 python3 compare_tables.py > tables.out
