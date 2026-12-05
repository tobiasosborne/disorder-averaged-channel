#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -v 1650000
run() { nice -n 10 python3 "$@"; }
run shells.py 1 4 --square 32 > fixed1.csv
run shells.py .3 2 --square 81 > fixed03.csv
run shells.py .1 1 --square 210 > fixed01.csv
run round_samples.py rate003.csv 510000 > rounded003a.csv
run round_samples.py rate003.csv 510001 > rounded003b.csv
