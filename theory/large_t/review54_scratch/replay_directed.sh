#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cc -std=c11 -O2 -frounding-math -ffp-contract=off -fno-fast-math -fPIC -shared verify_step.c -lm -o verify_step.so
python3 fields_directed.py > directed.csv
