#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
free -g
nice -n 10 bash build_counts.sh
nice -n 10 python3 certify.py > certify.out
nice -n 10 python3 check.py > check.out
nice -n 10 python3 sample.py > sample.out
