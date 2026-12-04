#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

./run.sh validate
for W in 1 2 4 8 16; do
  case "$W" in
    8) parts=4 ;;
    16) parts=6 ;;
    *) parts=2 ;;
  esac
  for ((part=0; part<parts; part++)); do
    ./run.sh core --W "$W" --stage final --parts "$parts" --part "$part"
  done
done
for label in 701 702 703 704; do
  ./run.sh extended --W 4 --N 128 --label "$label" --times 32 64 128
done
for label in 711 712 713 714; do
  ./run.sh extended --W 16 --L 40 --step 4 --N 64 --label "$label"
done
./run.sh summarize "$@"
./run.sh analyze
