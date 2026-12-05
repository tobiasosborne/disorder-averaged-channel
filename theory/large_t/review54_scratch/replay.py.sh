#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
src=../scratch54
python3 "$src/constants.py" > constants.out
python3 "$src/fields.py" 1 > fields1.csv
python3 "$src/finite.py" "$src/prefix.out" > finite.csv 2> budget.txt
cmp finite.csv "$src/finite.csv"
python3 "$src/verify.py" > verify.out
python3 "$src/stats.py" "$src/rate1.csv" "$src/rate03.csv" "$src/rate01.csv" "$src/rate003.csv" > stats.out
python3 "$src/strong.py" > strong.out
