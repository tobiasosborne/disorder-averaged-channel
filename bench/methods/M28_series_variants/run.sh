#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1 BLIS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export NUMBA_CACHE_DIR="$PWD/.numba_cache"
python="$(cd ../.. && pwd)/.venv/bin/python"
ulimit -v 2097152
run() {
    timeout 595s nice -n 19 "$python" "$@"
}
if [[ $# -gt 0 ]]; then
    run "$@"
    exit
fi
run series_mc.py
run dressed.py
for w in 1 2 4 8 16; do
    run projection.py "$w"
done
for w in 1 2 4 8 16; do
    run two_time.py "$w"
done
run assemble.py
