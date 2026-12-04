#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export NUMBA_CACHE_DIR="$PWD/.numba_cache"
export MPLCONFIGDIR="$PWD/.matplotlib" XDG_CACHE_HOME="$PWD/.cache"
ulimit -v 2097152
run() {
    timeout 595 nice -n 19 "$(realpath ../../.venv)/bin/python" "$@"
}
if (($#)); then
    run "$@"
    exit
fi
run train.py --check
run train.py --count 1 0
for w in 1 2 4 8 16; do
    for batch in 0 1; do
        if ((w <= 2)); then
            run train.py --count 16384 --batch "$batch" "$w"
        elif [[ ! -s "train_W${w}_b${batch}.npz" ]]; then
            shards=3
            if ((w == 4)); then
                shards=2
            fi
            for ((shard=0; shard<shards; shard++)); do
                run train.py --count 4096 --batch "$batch" --shard "$shard" "$w"
            done
            run train.py --batch "$batch" --combine "$shards" "$w"
            for ((shard=0; shard<shards; shard++)); do
                rm "train_W${w}_b${batch}_s${shard}.npz"
            done
        fi
    done
    run forecast.py "$w"
done
run forecast.py 0
run series.py
run plateau.py
run report.py
