#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python="$(cd ../.. && pwd)/.venv/bin/python"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$PWD/.mplconfig"
ulimit -v 1953125

run() {
    nice -n 19 timeout --kill-after=5s 570s "$python" -u "$@"
}
if [[ ! -e kernels.so || kernels.c -nt kernels.so ]]; then
    nice -n 19 timeout 60s cc -O3 -march=native -fPIC -shared kernels.c -o kernels.so -lm
fi
generate_ed() {
    local disorder="$1" jobs half start endpoint
    jobs="$(run experiment.py jobs "$disorder")"
    while read -r half start endpoint; do
        run experiment.py ed "$disorder" "$half" "$start" "${endpoint:-0}"
    done <<< "$jobs"
}
case "${1:-all}" in
    all|calibrate)
        run experiment.py validate
        for disorder in 16 12 10 8 4; do
            if [[ ! -e "data/transfer_${disorder}.npz" ]]; then
                run experiment.py transfer "$disorder"
            fi
        done
        for disorder in 16 12 10; do
            generate_ed "$disorder"
        done
        run experiment.py predict
        if [[ "${1:-all}" == calibrate ]]; then exit; fi
        ;;
esac
case "${1:-all}" in
    all|validate-targets)
        test -f data/scaling_locked.json
        for disorder in 8 4; do
            generate_ed "$disorder"
        done
        for disorder in 16 8 4; do
            jobs="$(run experiment.py dynamic-jobs "$disorder")"
            while read -r start; do
                run experiment.py propagate "$disorder" "$start"
            done <<< "$jobs"
        done
        run report.py
        ;;
    *)
        run "$@"
        ;;
esac
