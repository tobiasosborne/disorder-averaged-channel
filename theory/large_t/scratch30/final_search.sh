#!/usr/bin/env bash
# Optional candidate selection, never invoked by the rational replay.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
: "The optional selector needs SciPy, NumPy and Clarabel."
EXPORT_FIT=1 python3 socmix.py refined.out barrier_93_20_64_4.json 4.65 refined.weights > refine_envelope.log
for l in 109/40 11/4 111/40 14/5 561/200 113/40 23/8 119/40 25/8 29/8 33/8 37/8 41/8 49/8 57/8; do
    python3 jointfit.py "$l" 39 4 refined.out
done > finalfit.log
METRIC_REPLAY=1 python3 socmix.py refined.out barrier_93_20_64_4.json 4.65 refined.weights 4.25 4.44 4.5 4.6 4.62 4.64 4.65 4.66 4.67 4.68 4.69 4.7 4.75 4.8 4.85 4.9 5 5.5 6 6.5 7 8 9 > refined_scan.out
