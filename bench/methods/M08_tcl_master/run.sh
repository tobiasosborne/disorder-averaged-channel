#!/usr/bin/env bash
# Reproduce the benchmark in serial. Every Python process has its own wall limit.
set -euo pipefail
cd "$(dirname "$0")"

./compute.sh validate.py
./compute.sh dimer.py
./compute.sh certify_pt.py
./compute.sh theory_numbers.py

./compute.sh lattice.py --side 25 --substeps 16 --stop 4 --disorder 0 1 2 4 8 16
./compute.sh lattice.py --side 25 --substeps 32 --stop 4 --disorder 1 2 4 8 16
./compute.sh lattice.py --side 25 --substeps 64 --stop 2 --disorder 1 2 4 8 16
./compute.sh tcl_only.py --side 25 --stop 4 --rtol 1e-8 --disorder 1 2 4 8 16
./compute.sh tcl_only.py --side 25 --stop 4 --rtol 1e-10 --disorder 16
./compute.sh tcl_only.py --side 33 --stop 4 --rtol 1e-8 --disorder 16

./compute.sh local_reference.py --stop 4 --count 1500 --disorder 1 2 4 8 16
./compute.sh local_reference.py --stop 8 --count 1000 --disorder 1 2 4
./compute.sh tcl_only.py --side 33 --stop 8 --rtol 1e-8 --disorder 1 2 4
./compute.sh lattice.py --side 33 --substeps 8 --stop 8 --disorder 1 2 4
./compute.sh lattice.py --side 33 --substeps 16 --stop 8 --disorder 1 2 4
./compute.sh lattice.py --side 25 --substeps 16 --stop 8 --disorder 4
./compute.sh lattice.py --side 41 --substeps 8 --stop 8 --disorder 4

./compute.sh assemble.py > runs/summary.txt
./compute.sh plot.py
