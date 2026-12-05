#!/bin/bash
set -eu -o pipefail
ulimit -c 0
ulimit -v 1580000
D=theory/large_t/review48_scratch
python3 -B "$D/compact.py"
g++ -O3 -std=c++17 "$D/compact.cpp" -o "$D/compact"
gzip -dc theory/large_t/scratch30/refined.txt.gz | "$D/compact" 12 6 10 "$D/compact_refined" 7 > "$D/compact_refined.csv"
