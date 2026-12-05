#!/usr/bin/env bash
# Run from project root, with nice -n 10. Run one BLAS thread per process.
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
root=$PWD
work=$root/theory/large_t/review50_scratch
src=$root/theory/large_t/scratch50
py=$root/.uv-cache/archive-v0/Se08ijYyGIs467LC/bin/python
export PYTHONPATH=$work/replay MPLCONFIGDIR=$work/replay/mpl
cd "$work/replay"
ulimit -v 1550000
case "${1:-}" in
 matched) shift; "$py" "$work/matched.py" "$@";;
 finish) "$py" -c 'from analyze import paired; paired()'
   "$py" late_check.py > late.log
   "$py" weighted_count.py
   "$py" plots.py;;
 reduced)
   for s in 25 33 41; do ln -sfn "$src/raw$s" "raw$s"; done
   "$py" analyze.py --main --check > analyze.log
   "$py" late_check.py > late.log
   "$py" weighted_count.py
   "$py" plots.py
   ;;
 small)
   "$py" checks.py > checks.log
   "$py" residual.py > residual.log
   ;;
esac
