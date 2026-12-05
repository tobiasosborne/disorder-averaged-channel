#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
ulimit -v 730000
run() { nice -n 10 python3 "$@"; }
case "$1" in
fast)
run shells.py 1 32 --stride 1 > rate1.csv
run shells.py .3 12 --stride 4 > rate03.csv
run round_samples.py rate1.csv > rounded1.csv
run round_samples.py rate03.csv > rounded03.csv
for spec in '1 32' '.3 12' '.1 4' '.03 2'; do
 read -r rate count <<< "$spec"
 run shells.py "$rate" "$count" --square 11 > "patch11-$rate.csv"
done
run matrix_disc.py > matrix.csv
run tilt.py > tilt.csv
run reset.py > reset.csv
;;
mid)
run shells.py .1 4 --stride 8 > rate01.csv
run round_samples.py rate01.csv > rounded01.csv
;;
slow)
run shells.py .03 2 --stride 24 > rate003.csv
;;
esac
