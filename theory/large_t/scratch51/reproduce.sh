#!/usr/bin/env bash
# Run from scratch51. Sequential replay uses one low-priority numerical core.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
free -g
run() { nice -n 10 python3 "$@"; }
run check.py > check.out
run shells.py 1 32 --stride 1 > rate1.csv
run shells.py .3 12 --stride 4 > rate03.csv
run shells.py .1 4 --stride 8 > rate01.csv
run shells.py .03 2 --stride 24 > rate003.csv
run shells.py 1 4 --square 32 > fixed1.csv
run shells.py .3 2 --square 81 > fixed03.csv
run shells.py .1 1 --square 210 > fixed01.csv
for spec in '1 32' '.3 12' '.1 4' '.03 2';do
 read -r rate count <<< "$spec"
 run shells.py "$rate" "$count" --square 11 > "patch11-$rate.csv"
done
run matrix_disc.py > matrix.csv
run tilt.py > tilt.csv
for scale in 1 03 01;do
 run round_samples.py "rate$scale.csv" > "rounded$scale.csv"
done
run round_samples.py rate003.csv 510000 > rounded003a.csv
run round_samples.py rate003.csv 510001 > rounded003b.csv
cat rounded003a.csv > rounded003.csv
tail -n +2 rounded003b.csv >> rounded003.csv
run compare.py > compare.out
run summarize.py > summary.out
run reset.py > reset.csv
run plot.py
