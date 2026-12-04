#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export UV_CACHE_DIR="$PWD/.uv-cache" TMPDIR="$PWD/.runs"
export UV_CONCURRENT_DOWNLOADS=1 UV_CONCURRENT_BUILDS=1 UV_CONCURRENT_INSTALLS=1
mkdir -p .runs
ulimit -v 1953125

if [[ ! -x .venv/bin/python ]]; then
    nice -n 19 timeout 540 uv venv --python /usr/bin/python3.12 .venv
fi
if ! nice -n 19 timeout 30 .venv/bin/python -c 'import clarabel, flint, numpy, scipy'; then
    nice -n 19 timeout 540 uv pip install --python .venv/bin/python -r requirements.txt
fi
run() { nice -n 19 timeout 540 .venv/bin/python "$@"; }

if [[ ${1:-} != --summarize-only && ${1:-} != --large-only ]]; then
    for n in 4 8 12 13; do
        run experiment.py --size "$n" --name "grid_n$n"
    done
    run experiment.py --size 13 --name refine_n13 --refine --times .25 .5 1 2 4 8
    run experiment.py --size 18 --degree-cap 2 --methods occupation --name hybrid_n18 --refine
    run experiment.py --size 21 --degree-cap 2 --methods occupation --name hybrid_n21 --refine \
        --disorder 1 2 --times 1 2 4 8 16
    run experiment.py --size 22 --degree-cap 3 --depth 15 --methods occupation --name hybrid_n22p3 \
        --refine --disorder 1 2 --times 1 2 4 8 16
    run experiment.py --size 22 --degree-cap 4 --depth 13 --methods occupation --name hybrid_n22p4 \
        --refine --disorder 1 2 --times 1 2 4 8
    run compare_truncation.py --degree-cap 2 --depth 17
    run compare_truncation.py --degree-cap 3 --depth 15
fi
if [[ ${1:-} != --summarize-only ]]; then
    run experiment.py --size 13 --name clean --refine --disorder 0 --times .25 .5 1 2 4
    run experiment.py --size 14 --graph-limit 1200000 --name refine_n14 --refine --times .5 1 2 4 8
    run experiment.py --size 15 --graph-limit 1200000 --name over_cap --probe > .runs/probe_n15.txt
fi
if [[ ${1:-} != --compute-only ]]; then
    run summarize.py
fi
