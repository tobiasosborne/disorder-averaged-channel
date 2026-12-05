#!/bin/bash
set -eu
S=$PWD/theory/large_t/scratch48
D=$PWD/theory/large_t/review48_scratch/plot_replay
mkdir -p "$D"
cp "$S/plots.py" "$D/"
for f in "$S"/*.csv "$S"/*.jsonl; do
 case "${f##*/}" in curve.csv|comparison.csv|radial_profile.csv) continue ;; esac
 ln -sf "$f" "$D/"
done
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR="$D/mpl"
ulimit -v 680000
bench/.venv/bin/python -B "$D/plots.py"
for t in comparison radial_profile curve; do cmp "$D/$t.csv" "$S/$t.csv"; done
