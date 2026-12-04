#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python="$(cd ../.. && pwd)/.venv/bin/python"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
# Limit the worker address space as well as wall time. This shell just execs the run.
ulimit -v 1953125
exec /usr/bin/time -p nice -n 19 timeout --kill-after=5s 590s "$python" experiment.py "$@"
