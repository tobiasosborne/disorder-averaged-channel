#!/usr/bin/env bash
set -u
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
out="$PWD"
mkdir -p author
[[ -e scratch4 ]] || ln -sfn ../scratch4 scratch4
[[ -e REPORT14.md ]] || ln -sfn ../REPORT14.md REPORT14.md
[[ -e author/walk14.cpp ]] || cp ../scratch14/* author/
cd author
run() {
  local label="$1"
  shift
  /usr/bin/time -f 'elapsed=%e exit=%x' -o "$out/$label.time" nice -n 10 "$@" > "$out/$label.fresh" 2>&1
}
case "$1" in
walk)
  run compile g++ -O3 -std=c++17 walk14.cpp -o walk14 && run walk14 ./walk14
  ;;
pivot)
  run pivot14 python3 pivot14.py 11250 333664 11 13 16384 2.683147 mean
  ;;
bands)
  run bands14 python3 bands14.py
  run boole14 python3 boole14.py
  run matrix14 python3 matrix14.py --check
  for w in 2309 4 6 8 10; do
    d=1
    [[ "$w" == 2309 ]] && d=1000
    run "return_$w" python3 return14.py "$w" "$d" --check
  done
  ;;
other)
  for s in threshold14 obstruction14 rank14 floor14 dos14 front14 checks14 window14 far14 audit14; do
    run "$s" python3 "$s.py"
  done
  for w in 2.309 4 6 8 10; do
    run "current_$w" python3 corrector14.py "$w" check
  done
  for t in 4 4.2 4.3 4.4 4.5 5 5.5 6 4.25 4.44 4.245 4.24 4.35 4.45; do
    n=80
    case "$t" in 4.25|4.44|4.245|4.24) n=100;; esac
    run "barrier_$t" python3 barrier14.py "$t" "$n" 4 check
  done
  ;;
esac
