#!/bin/bash
set -eu
S="$(dirname "$(realpath "$0")")"
ulimit -v 1800000
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
verify_row() {
  local name="$1"
  shift
  nice -n 10 python3 -B "$S/cert.py" "$@" > "$S/$name.txt"
}
verify_row seven 11850 546400 11 7 4096 2.693851 mean 100 both
verify_row seven_b 11900 548300 11 7 4096 2.693851 mean 100 both
verify_row seven_c 12000 552200 11 7 4096 2.693851 mean 100 both
verify_row thirteen_a 11250 333664 11 13 1024 2.683139 mean 100 lower
verify_row thirteen_b 11250 333664 11 13 32768 2.683139 mean 25 upper
verify_row twelve_a 11110 354854 11 12 1024 2.6586513 mean 100 lower
verify_row twelve_b 11110 354854 11 12 32768 2.6586513 mean 25 upper
verify_row published_a 11135 355084 11 12 1024 2.662343 mean 100 lower
verify_row published_b 11135 355084 11 12 16384 2.662343 mean 100 upper
nice -n 10 python3 -B "$S/endpoint.py" > "$S/endpoint.log"
