#!/bin/bash
set -eu
cd "$(dirname "$0")"
source env.sh
for dist in uniform gaussian; do
  widths="4 8 16"
  if [[ $dist == gaussian ]]; then widths="1 2 4 8 16"; fi
  for w in $widths; do
    for level in 0 1 2; do
      if [[ $dist == gaussian ]]; then batches=4; elif [[ $level == 0 ]]; then batches=16; else batches=8; fi
      for ((batch=0;batch<batches;batch++)); do
        if [[ ${RECOMPUTE:-0} == 1 || ! -f data/end_${dist}_${w}_${level}_${batch}.npz ]]; then
          timeout 580 nice -n 19 "$PY" endpoint.py "$dist" "$w" "$level" "$batch"
        fi
      done
    done
  done
done
