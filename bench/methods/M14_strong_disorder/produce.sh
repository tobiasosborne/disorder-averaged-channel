#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

for width in 8 16 32 64; do
    ./run.sh base "$width" 8192
    ./run.sh clusters "$width" 65536
done

for entry in "5 3072" "6 1536" "7 768" "8 512" "9 384"; do
    read -r radius count <<< "$entry"
    for width in 8 16 32 64; do
        ./run.sh shell "$width" "$radius" "$count"
    done
done

./run.sh shell 8 10 384
./run.sh shell 8 11 256
./run.sh shell 8 12 192
./run.sh shell 8 13 128
./run.sh shell 8 14 112
./run.sh shell 16 10 256
./run.sh shell 16 11 192
./run.sh shell 16 12 160
./run.sh shell 32 10 192
./run.sh shell 64 10 192

./run.sh reference 8 256 8
./run.sh reference 16 256 8
./run.sh reference 32 256 4
./run.sh reference 64 256 2
./run.sh assemble
