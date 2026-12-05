#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
scratch="$PWD/theory/large_t/scratch50"
export MPLCONFIGDIR="$scratch/mpl"
python_bin="${PYTHON_BIN:-.uv-cache/archive-v0/Se08ijYyGIs467LC/bin/python}"
free -g
nice -n 10 "$python_bin" "$scratch/sample.py" --design 25:0:20:100:0,1,2,3,4,5,6,7,8 33:0:4:50:0,1,2,3,4,5,6,7,8 --workers 4
nice -n 10 "$python_bin" "$scratch/sample.py" --design 41:0:2:20:8 --workers 2
nice -n 10 "$python_bin" "$scratch/analyze.py" --main --check
nice -n 10 "$python_bin" "$scratch/late_check.py"
nice -n 10 "$python_bin" "$scratch/residual.py"
nice -n 10 "$python_bin" "$scratch/weighted_count.py"
nice -n 10 "$python_bin" "$scratch/plots.py"
nice -n 10 "$python_bin" "$scratch/checks.py"
