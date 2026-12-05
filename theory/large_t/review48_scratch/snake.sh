#!/bin/bash
set -eu
S=theory/large_t/scratch48
D=theory/large_t/review48_scratch
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -v 700000
python3 -B "$S/tt.py" --radius 21 --cap 12 --levels 18 --step .25 --degree 4 --filter --zip --output "$D/snake"
