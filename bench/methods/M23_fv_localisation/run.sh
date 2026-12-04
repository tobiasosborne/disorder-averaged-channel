#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export NUMBA_CACHE_DIR="$PWD/numba_cache"
ulimit -v 2097152
python="$(cd ../.. && pwd)/.venv/bin/python"

compute() {
    timeout --kill-after=4s 590s nice -n 19 "$python" -u "$@"
}

cells() {
    local w=$1 tag=$2 step=$3 cell ordering start refine
    shift 3
    for cell in "$@"; do
        start=202623
        refine=0
        if [[ $tag == fine ]]; then
            start=202627
            refine=8
        fi
        if [[ ${M23_RESUME:-0} == 1 && -f runs/"${tag}_W${w}_L${cell%:*}.npz" ]]; then continue; fi
        ordering=STATIC
        if ((w == 16 && ${cell%:*} <= 32)); then ordering=NESTED; fi
        compute sweep.py "$w" "${cell%:*}" "${cell#*:}" --step "$step" --tag "$tag" \
                --seed "$start" --ordering "$ordering" --refine-to "$refine"
    done
}

case "${1:-all}" in
    all)
        bash ./run.sh validate
        bash ./run.sh strong
        bash ./run.sh weak
        bash ./run.sh compare
        bash ./run.sh fine
        bash ./run.sh large
        bash ./run.sh fine16
        bash ./run.sh report
        ;;
    validate)
        compute validate.py
        compute solver_timings.py
        ;;
    strong)
        cells 16 main .5 4:384 8:384 16:256 24:192 32:160 48:128
        cells 16 main 1 56:96 64:64 80:48
        cells 32 main .5 4:128 8:128 16:128 24:96 32:96
        cells 32 main 1 40:64 48:64 56:56 64:48 72:40 80:32
        cells 16 main 1 96:40 112:32 128:24
        ;;
    weak)
        cells 8 main .5 4:128 8:128 16:128 24:96 32:96
        cells 4 main .5 4:128 8:128 16:128 24:96 32:96
        cells 8 main 1 48:64 64:48 80:40
        cells 4 main 1 48:64 64:48
        ;;
    fine)
        cells 32 fine 1 52:64 56:96
        ;;
    large)
        compute sweep.py 16 144 24 --step 2 --refine-to 6 --ordering STATIC
        compute sweep.py 16 160 26 --step 2 --refine-to 6 --ordering STATIC
        ;;
    fine16)
        compute sweep.py 16 144 48 --step 1 --refine-to 4 --tag fine --seed 202627 --ordering STATIC
        ;;
    compare)
        compute compare_long.py
        ;;
    report)
        compute make_report.py
        ;;
    *)
        echo "Usage: $0 [all|validate|strong|weak|fine|large|fine16|compare|report]" >&2
        exit 2
        ;;
esac
