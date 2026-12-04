#!/usr/bin/env bash
# Each numerical invocation is one single-threaded, low-priority, time- and memory-limited job.
set -euo pipefail
cd "$(dirname "$0")"
source env.sh
export RECOMPUTE=1
job() { timeout 575 nice -n 19 "$@"; }
job gcc -O3 -march=native -shared -fPIC propagate.c -o propagate.so
job g++ -O3 -march=native -shared -fPIC resolvent.cpp -o pair.so
job g++ -O3 -march=native -shared -fPIC fourth.cpp -o fourth_kernel.so
job g++ -O3 -march=native paths.cpp -o paths
nice -n 19 bash endpoint.sh
for w in 1 2 4 8 16; do
    job "$PY" diffusion.py leading "$w"
    job "$PY" diffusion.py pair "$w"
    for t in 0.25 0.5 1 2 4 64; do job "$PY" refine.py "$w" "$t"; done
    job "$PY" shared_reference.py "$w"
done
for w in 4 8 16; do
    for level in 0 1 2; do job "$PY" lattice.py "$w" "$level"; done
    for mesh in 0 1; do job "$PY" fourth.py "$w" 64 "$mesh"; done
done
for mesh in 0 1; do job "$PY" fourth.py 4 4 "$mesh"; done
for t in 0.25 0.5 1 2; do job ./paths "$t" 1000000 > "data/path_$t.csv"; done
for w in 2 4 8; do
    job "$PY" bridge.py "$w"
    for t in 0.5 1 2; do job "$PY" bridge_grid.py "$w" "$t"; done
done
job "$PY" bridge_grid.py 4 4
for w in 1 2 4 8 16; do for t in 0.25 0.5; do job "$PY" exact_center.py "$w" "$t"; done; done
for w in 1 2 4; do job "$PY" exact_center.py "$w" 1; done
for script in smallcheck check_insertion confidence certificates aggregate figure report validate; do
    job "$PY" "$script.py"
done
