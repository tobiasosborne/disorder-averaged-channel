#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
original=../scratch53
(
    cd replay
    nice -n 10 bash build_counts.sh > recount.out 2>&1
    cmp counts.txt recount.txt
    sha256sum counts.txt recount.txt
    nice -n 10 python3 certify.py > certify.out
    nice -n 10 python3 check.py > check.out
    nice -n 10 python3 sample.py > sample.out
)
for file in counts.txt certify.out check.out grid.csv curve.csv beam_cells.csv sample.out; do
    cmp "replay/$file" "$original/$file"
done
nice -n 10 python3 independent.py --sample > independent.out
cat replay/check.out independent.out replay/sample.out
