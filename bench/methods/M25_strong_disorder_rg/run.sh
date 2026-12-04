#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
ulimit -v 1953125

run() {
    timeout -k 5s 565s nice -n 19 "$(realpath ../../.venv)/bin/python" -u "$@"
}

if [[ $# -gt 0 ]]; then
    run study.py "$@"
    exit
fi
run study.py validate
for w in 4 8 16; do
    run study.py jacobi "$w" 4 4096
    run study.py jacobi "$w" 8 96
    run study.py relabel "$w" 8 96
done
for w in 8 16; do
    for order in {2..22}; do
        samples=1024
        if ((order >= 9)); then samples=768; fi
        if ((order >= 13)); then samples=384; fi
        if ((order >= 17)); then samples=256; fi
        if ((order == 8)); then samples=8192; fi
        run study.py cluster "$w" "$order" "$samples"
    done
done
run study.py summarize
