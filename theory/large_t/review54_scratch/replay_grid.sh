#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_THREAD_LIMIT=2 OMP_STACKSIZE=2M MALLOC_ARENA_MAX=1 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
ulimit -v 2670000
gzip -dc ../scratch30/refined.txt.gz | /usr/bin/time -v ./prefix /dev/stdin 8 12 17 ../scratch30/refined.weights > through_17.out
python3 ../scratch54/finite.py through_17.out > fresh_grid.csv 2> fresh_budget.txt
cmp fresh_grid.csv ../scratch54/finite.csv
