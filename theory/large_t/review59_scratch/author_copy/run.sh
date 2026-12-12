#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
ulimit -v 4500000
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for f in finer.py branch.py overflow.py constants.py
do
  nice -n 10 python3 "$f"
done
nice -n 10 python3 cert.py 11250 333664 11 13 1024 2.683139 mean 100 lower
nice -n 10 python3 cert.py 11250 333664 11 13 32768 2.683139 mean 25 upper
nice -n 10 python3 packet.py
nice -n 10 python3 audit.py
