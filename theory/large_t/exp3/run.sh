#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS="${EXP3_THREADS:-4}"
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$PWD/raw/matplotlib"
export XDG_CACHE_HOME="$PWD/raw/cache"
exp3_python="${EXP3_PYTHON:-$(realpath ../exp2/raw/.venv)/bin/python}"
if [[ "${1:-}" == build ]]; then
    exp3_blas="$(nice -n 10 "$exp3_python" -c 'import scipy,pathlib; print(next((pathlib.Path(scipy.__file__).resolve().parents[1] / "scipy.libs").glob("libscipy_openblas-*.so")))' )"
    nice -n 10 g++ -O3 -march=native -std=c++17 -Wall -Wextra -fopenmp -fPIC -shared \
        kernels.cpp "$exp3_blas" -o raw/kernels.so
else
    exec nice -n 10 "$exp3_python" "$@"
fi
