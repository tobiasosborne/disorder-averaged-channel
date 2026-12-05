#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# Set PACKET55_PYTHON to a Python with numpy, scipy, matplotlib installed.
# Override CPU affinity if 0-2 are unavailable, keeping no more than 3 CPUs.
if ! [[ -v PACKET55_PYTHON ]]; then PACKET55_PYTHON=python3; fi
if ! [[ -v PACKET55_CPUS ]]; then PACKET55_CPUS=0-2; fi
export OPENBLAS_NUM_THREADS=3 OMP_NUM_THREADS=3
run() { nice -n 10 taskset -c "$PACKET55_CPUS" "$PACKET55_PYTHON" "$@"; }

PACKET55_FAST_FROM=48 run benchmark.py 41 48
PACKET55_FAST_FROM=7 run benchmark.py 55 32
PACKET55_FAST_FROM=9 run benchmark.py 69 24
PACKET55_BANDFAST=0 run bands.py 12 6
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 run continuum.py 32 12
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 run energy.py patch 12
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 run energy.py sweep 8
run analyze.py --benchmark 48 32 24 --band 12 --band81 6 --continuum 32 --energy 12 --sweep 8 > tables.md
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 run checks.py --precision > checks.out
