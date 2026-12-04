#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
for d in 2 4 6 8 10; do
 for s in 100 21 12; do
  nice -n 15 timeout 900 python3 strip.py --distance "$d" --sigma "$s" --seed "$((5001+d*200+s))"
 done
done
for d in 12 14 16 18; do
 nice -n 15 timeout 900 python3 strip.py --sigma 21 --distance "$d" --blocks 384 --seed "$((75394+d))"
done
for d in 4 8 12; do
 nice -n 15 timeout 900 python3 strip.py --sigma 21 --distance "$d" --width 5 --blocks 192 --seed "$((84040+d))"
done
nice -n 15 timeout 180 python3 diagnostics.py > diagnostics.out
nice -n 15 timeout 180 python3 bridge_check.py > bridge_check.out
nice -n 15 timeout 180 python3 direct.py > direct.out
nice -n 15 timeout 180 python3 figure.py
