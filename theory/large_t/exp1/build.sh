#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ $# -ge 1 ]]; then
    blas="$(realpath "$1")"
    g++ -O3 -march=native -std=c++17 -Wall -Wextra -DSCIPY_BLAS spectrum.cpp         "$blas" -Wl,-rpath,"$(dirname "$blas")" -o spectrum
else
    g++ -O3 -march=native -std=c++17 -Wall -Wextra spectrum.cpp -llapack -lblas -o spectrum
fi
