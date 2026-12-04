#!/bin/bash
# Production runs for the film. SAMPLED data. About two hours on 5 cores.
cd "$(dirname "$0")"
export UV_CACHE_DIR=../.uv-cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY="nice -n 10 uv run --quiet --with numpy --with scipy --with numba python sim.py"
W=${W:-6}
run() { name=$1; shift; if [ -f data/$name/meta.json ]; then echo "skip $name"; else echo "== $name"; $PY "$@" --workers $W --out data/$name > logs/$name.log 2>&1; tail -1 logs/$name.log; fi; }
run d1_s0500   --dim 1 --R 700 --sigma 0.5   --tmax 1000 --kappa 7 --frames 320 --samples 3000
run d1_s1000   --dim 1 --R 400 --sigma 1.0   --tmax 1000 --kappa 7 --frames 320 --samples 6000
run d1_s2309   --dim 1 --R 200 --sigma 2.309 --tmax 1000 --kappa 7 --frames 320 --samples 12000
run d2_s2309   --dim 2 --R 128 --sigma 2.309 --tmax 1000 --kappa 7 --frames 320 --samples 480 --keep-first --snap-time 64
run d3_s2309   --dim 3 --R 50  --sigma 2.309 --tmax 150  --kappa 5 --frames 200 --samples 96 --single
run d3_s8000   --dim 3 --R 32  --sigma 8.0   --tmax 150  --kappa 5 --frames 200 --samples 144 --single
run d2_s6000   --dim 2 --R 48  --sigma 6.0   --tmax 1000 --kappa 7 --frames 320 --samples 1500
run d2_s1000   --dim 2 --R 192 --sigma 1.0   --tmax 1000 --kappa 7 --frames 320 --samples 120
echo ALL DONE
