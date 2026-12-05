#!/bin/bash
set -eu -o pipefail
ulimit -c 0
ulimit -v 1580000
S=theory/large_t/scratch48
D=theory/large_t/review48_scratch
g++ -O3 -std=c++17 "$S/orbit_prefix.cpp" -o "$D/orbit_prefix"
gzip -dc theory/large_t/scratch30/selected.txt.gz | "$D/orbit_prefix" 6 6 10 "$D/selected" 21 > "$D/selected.csv"
gzip -dc theory/large_t/scratch30/refined.txt.gz | "$D/orbit_prefix" 12 6 10 "$D/refined" 7 > "$D/refined.csv"
