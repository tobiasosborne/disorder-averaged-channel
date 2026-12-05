#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_THREAD_LIMIT=2 OMP_STACKSIZE=2M MALLOC_ARENA_MAX=1
ulimit -v 2670000
g++ -std=c++17 -O3 -fopenmp -ftrapv -I../scratch30 ../scratch54/prefix.cpp -o prefix
gzip -dc ../scratch30/refined.txt.gz | /usr/bin/time -v ./prefix /dev/stdin 8 12 8 ../scratch30/refined.weights > through_one.out
