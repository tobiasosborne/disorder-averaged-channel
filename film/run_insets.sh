#!/bin/bash
# The two inset runs of plate II, started beside run_all.sh when cores were free. SAMPLED data.
cd "$(dirname "$0")"
export UV_CACHE_DIR=../.uv-cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY="nice -n 10 uv run --quiet --with numpy --with scipy --with numba python sim.py"
W=${W:-5}
run() { name=$1; shift; if [ -f data/$name/meta.json ]; then echo "skip $name"; else echo "== $name"; $PY "$@" --workers $W --out data/$name > logs/$name.log 2>&1; tail -1 logs/$name.log; fi; }
run d2_s6000   --dim 2 --R 48  --sigma 6.0   --tmax 1000 --kappa 7 --frames 320 --samples 1500
run d2_s1000   --dim 2 --R 192 --sigma 1.0   --tmax 1000 --kappa 7 --frames 320 --samples 120
echo INSETS DONE
