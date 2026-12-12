#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -v 6000000
for f in finer.py branch.py overflow.py constants.py
do
  nice -n 10 python3 "$f"
done
