#!/usr/bin/env bash
# From this directory. One low-priority numerical thread per run.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
free -g
nice -n 10 g++ -O3 -march=native -ffp-contract=off -fno-fast-math -shared -fPIC sweep.cpp -o libshell52.so
run() { nice -n 10 python3 "$@"; }
run sweep.py .1 1 --first 66 --stride 8 --cap 66 > pilot.csv
run sweep.py .1 4 --stride 8 --width 18 > rate01.csv
run sweep.py .03 2 --stride 24 --width 18 > rate003.csv
/usr/bin/time -v nice -n 10 python3 sweep.py .01 1 --first 178 --stride 24 --cap 274 --width 18 > rate001.csv 2> rate001.time
run diagnostics.py cylinder > cylinder.csv
/usr/bin/time -v nice -n 10 python3 diagnostics.py diamond > diamond.csv 2> diamond.time
/usr/bin/time -v nice -n 10 python3 diagnostics.py deep > deep.csv 2> deep.time
/usr/bin/time -v nice -n 10 python3 ../scratch51/shells.py .1 1 --stride 8 > rerun_dense01.csv 2> rerun_dense01.time
/usr/bin/time -v nice -n 10 python3 ../scratch51/shells.py .03 1 --stride 24 > rerun_dense003.csv 2> rerun_dense003.time
run checks.py > checks.out
run summarize.py > summary.out
