#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -v 730000
run() { nice -n 10 python3 "$@"; }
nice -n 10 gcc -shared -fPIC -O2 -frounding-math -ffp-contract=off -fno-associative-math -o libdirected.so directed.c -lm
xargs nice -n 10 python3 directed.py --tail 3e-8 < directed_cases.txt > directed_all.csv
run directed.py \
  510000:diamond:14:1 \
  510000:diamond:66:.1 510001:diamond:66:.1 510002:diamond:66:.1 510003:diamond:74:.1 \
  510000:square:11:.1 510001:square:11:.1 510002:square:11:.1 510003:square:11:.1 > directed.csv
run schur.py 510000:1:0:36 510000:1:0:37 510001:.3:0:47 510001:.3:0:48 \
  510002:.1:0:66 510002:.1:0:67 510000:.1:2.5:66 > schur.out
run exact.py > exact.out
run reset_bounds.py > reset_bounds.out
run audit_data.py > audit_data.out
