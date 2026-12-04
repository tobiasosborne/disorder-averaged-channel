#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p raw
nice -n 10 g++ -O3 -march=native -ffast-math -std=c++17 -Wall -Wextra \
    -shared -fPIC window.cpp -o raw/window.tmp.so
mv raw/window.tmp.so raw/window.so
