#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR="$PWD/.numba_cache"
ulimit -v 1953125
python="$PWD/../../.venv/bin/python"
format='elapsed=%e cpu_user=%U cpu_sys=%S max_RSS_kB=%M'
if [[ $# -eq 2 && $1 == benchmark.py && ($2 == 3 || $2 == 4) ]]; then
    for sampler in mc sobol shifted_lattice; do
        nice -n 19 timeout -k 5s 590s /usr/bin/time -f "$format" "$python" "$@" --phase qmc --sampler "$sampler"
    done
    exec nice -n 19 timeout -k 5s 590s /usr/bin/time -f "$format" "$python" "$@" --phase remaining
fi
exec nice -n 19 timeout -k 5s 590s /usr/bin/time -f "$format" "$python" "$@"
