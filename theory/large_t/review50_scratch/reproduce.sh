#!/usr/bin/env bash
# From the project root: nice -n 10 bash theory/large_t/review50_scratch/reproduce.sh
set -eu
root=$PWD
work=$root/theory/large_t/review50_scratch
src=$root/theory/large_t/scratch50
py=$root/.uv-cache/archive-v0/Se08ijYyGIs467LC/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$work/replay MPLCONFIGDIR=$work/replay/mpl
ulimit -v 1550000
mkdir -p "$work/replay" "$work/seed_check"
for script in sample analyze checks residual weighted_count plots late_check; do
    cp "$src/$script.py" "$work/replay/"
done
cp "$src/sample.py" "$work/seed_check/"
"$py" "$work/seed_check/sample.py" --design 25:0:1:1:0,1,2,3,4,5,6,7,8 33:0:1:1:0,1,2,3,4,5,6,7,8 41:0:1:1:8 --workers 1 > "$work/seed_check/run.log"
bash "$work/replay.sh" reduced
bash "$work/replay.sh" small
for batch in 0 1 2 3; do bash "$work/replay.sh" matched "$batch"; done
bash "$work/replay.sh" matched > "$work/matched.log"
"$py" "$work/exact.py" > "$work/exact.log"
"$py" "$work/audit.py" > "$work/audit.log"
"$py" "$work/compare.py" > "$work/compare.log"
