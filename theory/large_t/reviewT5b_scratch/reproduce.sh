#!/usr/bin/env bash
# From the project root. The REPORT32 wrapper sets nice level 10 and one BLAS thread.
set -eu
p=theory/large_t/scratch32
r=theory/large_t/reviewT5b_scratch
run() { taskset -c 0 bash "$p/runenv.sh" "$@"; }
run theory/large_t/review32_scratch/exact.py > "$r/original-exact.txt"
run "$p/cutoff32.py" > "$r/cutoff.txt"
run "$r/production.py" --h 0.43308791684711995 --s 1.308637871050 --kappa .22611 --step .25 --radius 10 --lead 64 --tail 1e-10 --order 8 --fast --d 1000 --xi .8 > "$r/production.txt"
run "$p/boundary.py" --step .25 --radius 12 --depth 185 --lead 96 --dirichlet --delta .001 --hmax 0 --dist 1000 --xmax 13 --order 10 > "$r/static.txt"
run "$p/boundary.py" --step .125 --radius 12 --depth 185 --lead 104 --dirichlet --delta .001 --hmax 0 --dist 1000 --xmax 13 --order 12 > "$r/static-fine.txt"
run "$r/check.py" > "$r/check.txt"
